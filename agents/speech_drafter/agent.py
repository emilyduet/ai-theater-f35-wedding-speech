"""F35《第四十七版》— 婚禮致詞改稿代理：每一版都記下「不行」的理由，下一版照改，直到本人說可以。
Iterative speech drafter: keeps every rejected version and the reason, revises until the speaker approves."""

SAMPLE_FEEDBACK = ["太長", "太文了，我不會這樣講", "不要說我很驕傲", "要講修車", None]  # None = 可以


def run(brain, facts="修機車的爸爸，女兒要結婚，他不會講話", feedback=SAMPLE_FEEDBACK):
    history, rules = [], []
    for v, fb in enumerate(feedback, 1):
        prompt = (f"背景：{facts}\n請寫一段 60 字內婚禮致詞，口語、短句。\n"
                  + ("必須遵守：" + "；".join(rules) if rules else ""))
        draft = brain.think("speech_draft", "你是婚禮致詞寫作助理，用說話者自己的口吻。", prompt)
        history.append({"version": v, "draft": draft, "feedback": fb or "可以"})
        if fb is None:
            break
        rules.append(fb)
    return {"versions": history, "rules_learned": rules, "final": history[-1]["draft"]}


def show(out):
    for h in out["versions"]:
        print(f"第 {h['version']} 版 → {h['feedback']}")
    print("學到的規則：" + "、".join(out["rules_learned"]))
    print("定稿：" + out["final"])
