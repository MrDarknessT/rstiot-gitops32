import os
import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import response_for


class ResponseTests(unittest.TestCase):
    def test_live(self):
        status, payload = response_for("/health/live", 0)
        self.assertEqual(status, 200)
        self.assertEqual(payload["status"], "alive")

    def test_ready_after_warmup(self):
        self.assertEqual(response_for("/health/ready", 0)[0], 503)
        self.assertEqual(response_for("/health/ready", 2)[0], 200)

    def test_root_contains_version(self):
        os.environ["APP_VERSION"] = "test-sha"
        try:
            status, payload = response_for("/", 2)
        finally:
            del os.environ["APP_VERSION"]
        self.assertEqual(status, 200)
        self.assertEqual(payload["service"], "alerts")
        self.assertEqual(payload["version"], "test-sha")
        self.assertEqual(payload["message"], "alerts are monitored")

    def test_unknown_path(self):
        status, payload = response_for("/missing", 2)
        self.assertEqual(status, 404)
        self.assertEqual(payload["error"], "not_found")


if __name__ == "__main__":
    unittest.main()
