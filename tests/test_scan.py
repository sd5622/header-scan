import unittest

import header_scan as hs


class TestEvaluate(unittest.TestCase):
    def test_all_present(self):
        entry = {"headers": {"strict-transport-security": "max-age=31536000",
                             "content-security-policy": "default-src 'self'",
                             "x-content-type-options": "nosniff",
                             "x-frame-options": "DENY"}}
        marks = hs.evaluate(entry)
        self.assertEqual(marks.count("HSTS=✓"), 1)
        self.assertEqual(marks.count("CSP=✓"), 1)
        self.assertEqual(marks.count("XFO=✗"), 0)

    def test_missing(self):
        marks = hs.evaluate({"headers": {}})
        self.assertEqual(sum(m.endswith("✗") for m in marks), 6)


if __name__ == "__main__":
    unittest.main()
