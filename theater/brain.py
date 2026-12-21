"""共用「大腦」介面 / Shared brain interface.

選擇方式 / Select with env AI_BRAIN (or --brain):
  mock   - 離線、免金鑰、結果固定（預設）/ offline, deterministic (default)
  claude - Anthropic Messages API, needs ANTHROPIC_API_KEY
  openai - OpenAI Chat Completions API, needs OPENAI_API_KEY
  codex  - 呼叫本機 Codex CLI (`codex exec`) / local Codex CLI
金鑰只從環境變數讀。Keys are read from environment variables only.
"""
from __future__ import annotations
import json, os, shutil, subprocess, urllib.request


class Brain:
    name = "base"

    def think(self, task: str, system: str, prompt: str) -> str:  # pragma: no cover
        raise NotImplementedError


class MockBrain(Brain):
    """Returns canned answers keyed by task, so demos and tests run offline."""
    name = "mock"
    CANNED = {
        "receipt_reply": "好的，已記下。衣服會照備註處理，取件時間到了會傳訊息提醒您。",
        "hotline_summary": "多數來電為停電與淹水通報，已依規則自動派案；有一通判斷不了，已轉給值班人員。",
        "subscription_ask": "這一項要取消嗎？請您親口說「取消」或「保留」。",
        "speech_draft": "各位親友，我不太會講話。我只會修車。她小時候坐在我的工具箱上，看我修了一整個下午。今天，我把她交給你。車子要常常保養，人也是。",
    }

    def think(self, task, system, prompt):
        return self.CANNED.get(task, "（mock）" + prompt[:60])


class ClaudeBrain(Brain):
    name = "claude"

    def __init__(self):
        self.key = os.environ.get("ANTHROPIC_API_KEY")
        if not self.key:
            raise RuntimeError("ANTHROPIC_API_KEY 未設定 / not set")
        self.model = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")

    def think(self, task, system, prompt):
        body = {"model": self.model, "max_tokens": 800, "system": system,
                "messages": [{"role": "user", "content": prompt}]}
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
            headers={"x-api-key": self.key, "anthropic-version": "2023-06-01",
                     "content-type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.load(r)
        return "".join(b.get("text", "") for b in data["content"]).strip()


class OpenAIBrain(Brain):
    name = "openai"

    def __init__(self):
        self.key = os.environ.get("OPENAI_API_KEY")
        if not self.key:
            raise RuntimeError("OPENAI_API_KEY 未設定 / not set")
        self.model = os.environ.get("OPENAI_MODEL", "gpt-5-mini")
        self.base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")

    def think(self, task, system, prompt):
        body = {"model": self.model, "messages": [
            {"role": "system", "content": system}, {"role": "user", "content": prompt}]}
        req = urllib.request.Request(
            self.base + "/chat/completions", data=json.dumps(body).encode(),
            headers={"Authorization": "Bearer " + self.key, "content-type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.load(r)
        return data["choices"][0]["message"]["content"].strip()


class CodexBrain(Brain):
    name = "codex"

    def __init__(self):
        self.exe = shutil.which("codex")
        if not self.exe:
            raise RuntimeError("找不到 codex CLI / codex CLI not found on PATH")

    def think(self, task, system, prompt):
        out = subprocess.run([self.exe, "exec", system + "\n\n" + prompt],
                             capture_output=True, text=True, encoding="utf-8", timeout=300)
        return out.stdout.strip()


BRAINS = {"mock": MockBrain, "claude": ClaudeBrain, "openai": OpenAIBrain, "codex": CodexBrain}


def get_brain(name: str | None = None) -> Brain:
    name = (name or os.environ.get("AI_BRAIN") or "mock").lower()
    if name not in BRAINS:
        raise ValueError(f"unknown brain {name!r}; choose from {sorted(BRAINS)}")
    return BRAINS[name]()
