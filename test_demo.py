import unittest
from demo import route

class RoutingTests(unittest.TestCase):
    def test_explicit_role(self):
        self.assertEqual(route("Application for WEB ADMIN"), "Web Administrator")
    def test_unknown(self):
        self.assertEqual(route("General application"), "Manual routing")
    def test_ambiguous(self):
        self.assertEqual(route("Frontend Developer or Web Administrator"), "Manual routing")
    def test_boundary(self):
        self.assertEqual(route("web administratorish"), "Manual routing")

if __name__ == "__main__":
    unittest.main()
