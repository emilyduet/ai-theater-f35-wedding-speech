import os, unittest
from theater.brain import get_brain, MockBrain
from agents.speech_drafter import agent as sd

B = MockBrain()


class T(unittest.TestCase):
    def test_default_brain_is_mock(self):
        os.environ.pop("AI_BRAIN", None)
        self.assertEqual(get_brain().name, "mock")

    def test_missing_key_errors(self):
        os.environ.pop("ANTHROPIC_API_KEY", None)
        with self.assertRaises(RuntimeError):
            get_brain("claude")




    def test_speech_learns_rules(self):
        out = sd.run(B)
        self.assertEqual(len(out["versions"]), 5)
        self.assertEqual(out["versions"][-1]["feedback"], "可以")
        self.assertEqual(len(out["rules_learned"]), 4)

    def test_web_api(self):
        import json, threading, urllib.request
        from http.server import ThreadingHTTPServer
        import web
        srv = ThreadingHTTPServer(("127.0.0.1", 0), web.H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        u = f"http://127.0.0.1:{srv.server_port}"
        d = json.load(urllib.request.urlopen(u + "/api/run/speech_drafter"))
        self.assertNotIn("error", d)
        self.assertIn("AI 劇場", urllib.request.urlopen(u + "/").read().decode("utf-8"))
        srv.shutdown()


if __name__ == "__main__":
    unittest.main()
