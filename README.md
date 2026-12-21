# 婚禮致詞改稿助理｜AI 劇場 F35《第四十七版》

> 先有雞還是先有蛋？我們先拍了這部短片，再把片裡的 AI 寫成可以跑的程式。
> Chicken or egg? We made the short film first — then built the AI in it.

📺 頻道 EmilyDuet：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ ｜ 🔔 訂閱：https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ?sub_confirmation=1

| | |
|---|---|
| 🎬 劇場正片 / Film | AI 劇場 F35《第四十七版》 https://youtu.be/CnkGVJiAF7Q |
| 📱 介紹 Short / Demo Short | （公開後補上） |
| 🗂 全系列 / All agents | https://github.com/emilyduet/ai-theater-agents |
| ▶️ 劇場播放清單 / Playlist | https://www.youtube.com/playlist?list=PLHfrjDVEc8Ts |

## 它做什麼
婚禮致詞改稿：每一次「不行」都記下理由，下一版照改，直到說話的人說「可以」。

**What it does:** Wedding-speech drafter: remembers why every version was rejected and revises until the speaker says yes.

規則（要不要交給人）是寫死的程式，模型只負責寫字；換模型不會改變「哪些事要交給人」。
Hand-off rules are plain code; the model only writes text.

## 安裝與執行
需要 Python 3.9 以上，不用裝任何套件。/ Python 3.9+, standard library only.
```bash
git clone https://github.com/emilyduet/ai-theater-f35-wedding-speech.git
cd ai-theater-f35-wedding-speech
python web.py              # 網頁介面 / web UI → http://127.0.0.1:8765
python run.py              # 終端機 / terminal (mock, offline)
python -m unittest -v      # 測試 / tests
```
接真的模型（會產生 API 費用 / paid API）：
```bash
export ANTHROPIC_API_KEY=...  ; python web.py --brain claude
export OPENAI_API_KEY=...     ; python web.py --brain openai
python web.py --brain codex          # 已登入的 Codex CLI / logged-in Codex CLI
```
金鑰只從環境變數讀，見 `.env.example`。Keys come from environment variables only.

範例資料都是虛構的。Sample data is fictional.　MIT License © 2026 EmilyDuet
