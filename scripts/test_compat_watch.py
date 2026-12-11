import unittest
from compat_watch import ayu_apk_post, changes, checked_sha


class WatchTests(unittest.TestCase):
    def test_latest_apk_not_latest_text(self):
        page = ('data-post="AyuGramReleases/55" > release.apk'
                'data-post="AyuGramReleases/56" > announcement'
                'data-post="ayugramreleases/57" > app-full.apk'
                'data-post="AyuGramReleases/58" > news')
        self.assertEqual(ayu_apk_post(page), "57")

    def test_unknown_feed(self):
        with self.assertRaises(ValueError):
            ayu_apk_post("blocked")

    def test_changes(self):
        self.assertEqual(changes({"a": 1, "b": 2}, {"a": 1, "b": 3, "c": 4}), ["b", "c"])

    def test_sha(self):
        self.assertEqual(checked_sha("a" * 40), "a" * 40)
        with self.assertRaises(ValueError):
            checked_sha("bad")


if __name__ == "__main__":
    unittest.main()
