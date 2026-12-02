import re
import unittest
from pathlib import Path


class MarqueeStyleTest(unittest.TestCase):
    def test_announcement_text_is_at_least_24px(self):
        html = (Path(__file__).parents[1] / "MAIN WEB.html").read_text(
            encoding="utf-8"
        )
        rule = re.search(r"\.announcement-bar\s+a\s*\{([^}]*)\}", html)
        self.assertIsNotNone(rule, "Announcement link style rule is missing")

        font_size = re.search(r"font-size\s*:\s*(\d+(?:\.\d+)?)px\s*;", rule.group(1))
        self.assertIsNotNone(font_size, "Announcement text font size is missing")
        self.assertGreaterEqual(float(font_size.group(1)), 24)


if __name__ == "__main__":
    unittest.main()
