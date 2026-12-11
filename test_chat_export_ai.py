import importlib.machinery,importlib.util,sys,types,tempfile,os,json,zipfile,unittest,threading,datetime as dt
from pathlib import Path
# Pure Python test harness; no Android runtime or Telegram account is required.
for name,attrs in {'base_plugin':{'BasePlugin':object,'MenuItemData':object,'MenuItemType':object},'ui':{},'ui.settings':{k:object for k in ('Header','Switch','Selector','Input','Divider')},'client_utils':{k:lambda *a,**kw:None for k in ('send_request','get_last_fragment','get_messages_controller')},'android_utils':{'run_on_ui_thread':lambda f:f(),'log':print}}.items():
    m=types.ModuleType(name); m.__dict__.update(attrs); sys.modules[name]=m
path=Path(__file__).with_name('chat_export_ai.plugin'); loader=importlib.machinery.SourceFileLoader('plugin',str(path)); spec=importlib.util.spec_from_loader('plugin',loader); p=importlib.util.module_from_spec(spec); loader.exec_module(p)
S=types.SimpleNamespace

def msg(i,**kw):
    d=dict(id=i,date=1700000000+i,message='message '+str(i),from_id=S(user_id=10),out=False); d.update(kw); return S(**d)

def options(**kw):
    o=dict(limit=0,start=0,end=0,min_id=0,max_id=0,query='',sender='',direction=0,kind=0,service=True,media=0,media_types=list(p.TYPES),max_mb=100,media_wait=5,delay_ms=0,retry_media=False,keep_checkpoint=True,ai_time=True,ai_service=False,full_date_scan=False); o.update(kw); return o

class Fake(p.ChatExportAIPlugin):
    def __init__(self,root,pages):
        self.root=root; self.pages=pages; self.calls=[]; self._active=True; self._stop=threading.Event(); self._status=''; self.fail=False; self.published=[]; self.pause_at=None; self._lock=threading.Lock()
    def _peer(self,ctx): return object()
    def _root(self): return self.root
    def _history(self,ctx,peer,tid,offset,o):
        self.calls.append(offset)
        if self.pause_at==offset: raise p.Paused()
        return S(users=[S(id=10,first_name='Test')],chats=[]),list(self.pages.get(offset,[]))
    def _publish(self,path,mime,db):
        if self.fail: raise IOError('mock publish failure')
        self.published.append(path); return 'uri'
    def _finish(self,*args,**kwargs): self.finished=args

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.ctx=dict(account=0,me=10,dialog=20,name='Test <&>',forum=False,current=0); self.f=Fake(self.tmp.name,{0:[msg(6),msg(5)],5:[msg(4),msg(3)],3:[msg(2),msg(1)],1:[]})
    def tearDown(self): self.tmp.cleanup()
    def db(self,o,mode=2): return p.open_db(os.path.join(self.f._folder(self.ctx,[],mode,o),'checkpoint.sqlite'))
    def test_short_pages_and_zip(self):
        o=options(); self.f._work(self.ctx,[],[],2,o)
        self.assertEqual(self.f.calls,[0,5,3,1]); self.assertEqual(self.f.finished[0],6)
        with zipfile.ZipFile(self.f.published[0]) as z:
            self.assertIsNone(z.testzip()); data=json.loads(z.read('result.json')); self.assertEqual([x['id'] for x in data['messages']],[1,2,3,4,5,6]); self.assertIn(b'Test &lt;&amp;&gt;',z.read('messages.html')); self.assertIn('manifest.json',z.namelist())
    def test_publish_failure_resume_no_requests(self):
        o=options(); self.f.fail=True
        with self.assertRaises(IOError): self.f._work(self.ctx,[],[],2,o)
        with self.db(o) as db: self.assertEqual(p.state(db,'history_done'),'1'); self.assertEqual(p.state(db,'published'),'')
        calls=self.f.calls[:]; self.f.fail=False; self.f._work(self.ctx,[],[],2,o); self.assertEqual(calls,self.f.calls)
    def test_pause_resume(self):
        o=options(); self.f.pause_at=5
        with self.assertRaises(p.Paused): self.f._work(self.ctx,[],[],2,o)
        with self.db(o) as db: self.assertEqual(p.state(db,'task_0_offset'),'5')
        self.f.pause_at=None; self.f._work(self.ctx,[],[],2,o); self.assertEqual(self.f.finished[0],6)
    def test_limit_after_filters(self):
        o=options(limit=2,query='yes'); self.f.pages={0:[msg(7),msg(6,message='yes')],6:[msg(5,noforwards=True,message='yes'),msg(4,message='yes')],4:[msg(3,message='yes')]}
        self.f._work(self.ctx,[],[],2,o); self.assertEqual(self.f.finished[0],2); self.assertEqual(self.f.calls,[0,6])
    def test_bounds_and_empty(self):
        self.f._work(self.ctx,[],[],2,options(min_id=3,max_id=5)); self.assertEqual(self.f.finished[0],3)
    def test_formats(self):
        for mode in (0,3,4,5):
            self.f._work(self.ctx,[],[],mode,options()); self.assertTrue(os.path.getsize(self.f.published[-1])>0)
    def test_duplicate_offset(self):
        self.f.pages={0:[msg(4),msg(3)],3:[msg(3),msg(4)]}
        with self.assertRaises(RuntimeError): self.f._work(self.ctx,[],[],2,options())
    def test_date(self):
        self.assertEqual(p.day_boundary('2026-12-11',True)-p.day_boundary('2026-12-11'),86400)
        with self.assertRaises(ValueError): p.day_boundary('2026-02-30')
    def test_media_classification(self):
        A=type('TL_documentAttributeAnimated',(),{}); V=type('TL_documentAttributeVideo',(),{}); D=S(id=3,mime_type='video/mp4',size=100,attributes=[A(),V()]); m=msg(1,media=S(document=D)); self.assertEqual(p.media_meta(m)['type'],'animation')
        self.assertIsNone(p.parse_message(msg(1,media=S(ttl_seconds=10)),10,20)); self.assertIsNone(p.parse_message(msg(1,noforwards=True),10,20))
    def test_topic(self):
        self.assertEqual(p.topic_of(msg(9,reply_to=S(forum_topic=True,reply_to_top_id=4,reply_to_msg_id=7)),{4}),4)
        self.assertEqual(p.topic_of(msg(9,reply_to=S(forum_topic=False,reply_to_msg_id=4)),{4}),1)
    def test_copy_atomic(self):
        a=os.path.join(self.tmp.name,'a'); b=os.path.join(self.tmp.name,'b'); Path(a).write_bytes(b'abc'); stop=threading.Event()
        with self.assertRaises(IOError): p.copy_atomic(a,b,stop,4)
        self.assertFalse(os.path.exists(b)); self.assertFalse(os.path.exists(b+'.part')); self.assertEqual(p.copy_atomic(a,b,stop,3),3)
    def test_media_zip(self):
        folder=os.path.join(self.tmp.name,'mediazip'); os.makedirs(os.path.join(folder,'media')); Path(folder,'media','1_test.bin').write_bytes(b'abcd'); db=p.open_db(os.path.join(folder,'checkpoint.sqlite'))
        r={'id':1,'date':1700000000,'from':'u10','text':'x','media':{'type':'file','file':'media/1_test.bin','export_file_status':'saved'}}; db.execute('INSERT INTO messages VALUES (?,?,?,?,?)',(1,r['date'],'u10','x',p.compact(r))); db.commit(); path,_=self.f._render(db,folder,self.ctx,[],2,options()); db.close()
        with zipfile.ZipFile(path) as z: self.assertEqual(z.read('media/1_test.bin'),b'abcd'); self.assertIsNone(z.testzip())

    def test_pending_boxed_and_fallback(self):
        class Values:
            def __init__(self, fail=False): self.fail=fail; self.calls=[]
            def put(self,key,value):
                if self.fail and not isinstance(value,str): raise TypeError('ambiguous')
                self.calls.append((key,value))
        for n in (0,1):
            values=Values(); p.put_pending_value(values,'is_pending',n,lambda x:('Integer',x))
            self.assertEqual(values.calls,[('is_pending',('Integer',n))])
            values=Values(True); p.put_pending_value(values,'is_pending',n,lambda x:('Integer',x))
            self.assertEqual(values.calls,[('is_pending',str(n))])
    def test_zip_detects_changed_media_size(self):
        folder=self.tmp.name
        Path(folder,'file.bin').write_bytes(b'abc')
        with zipfile.ZipFile(Path(folder,'test.zip'),'w') as z:
            with self.assertRaises(IOError):
                self.f._zip_entry(z,folder,'file.bin',True,4)
            self.f._zip_entry(z,folder,'file.bin',True,3)
    def test_media_loader_missing(self):
        r={'id':1,'media':{'type':'file'}}
        self.assertEqual(p.save_media(0,msg(1),r,options(media=2),self.tmp.name,threading.Event()),'download_error')
    def test_archive_rejects_path_outside_workspace(self):
        folder=Path(self.tmp.name,'nested'); folder.mkdir()
        Path(self.tmp.name,'outside.bin').write_bytes(b'x')
        with zipfile.ZipFile(folder/'test.zip','w') as z:
            with self.assertRaises(IOError):
                self.f._zip_entry(z,str(folder),'../outside.bin',True)

if __name__=='__main__': unittest.main(verbosity=2)
