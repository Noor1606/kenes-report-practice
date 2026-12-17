import unittest

from report_lib import count_names, render_html

class TestCountNames(unittest.TestCase):
    def test_same_name_with_extra_space(self):
        """A name with a trailing space counts as the same person."""
        rows = [
            {"name": "אלון ברק"},
            {"name": "אלון ברק "},
            {"name": "דנה כהן"},
        ]
        counts = count_names(rows)
        self.assertEqual(counts["אלון ברק"], 2)