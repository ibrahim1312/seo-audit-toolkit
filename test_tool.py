import unittest
from tool import audit

class AuditTests(unittest.TestCase):
    def test_title(self):
        self.assertEqual(audit("<title>A &amp; B</title>")["title"],"A & B")
    def test_images(self):
        self.assertEqual(audit('<img src="a"><img alt="">')["images_missing_alt"],1)
