
import unittest
from app import app

class TestDevOpsApplication(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"DevOps Mini Project", response.data)

    def test_health_check(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    def test_invalid_page(self):
        response = self.client.get("/invalid")
        self.assertEqual(response.status_code, 404)

if __name__ == "__main__":
    unittest.main()