import unittest
import server as starter


class TestLocalAIStarter(unittest.TestCase):
    def test_detect_backend_returns_none_when_empty(self):
        backends = [{"name": "Test", "type": "openai", "url": "http://127.0.0.1:9", "models_path": "/v1/models"}]
        self.assertIsNone(starter.detect_backend(backends=backends, timeout=0.1))


if __name__ == "__main__":
    unittest.main()
