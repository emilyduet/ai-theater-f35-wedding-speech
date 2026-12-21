"""用法 / Usage: python run.py  [--brain mock|claude|openai|codex]"""
import argparse, importlib, sys
from theater.brain import get_brain

AGENTS = {"speech_drafter": "F35 第四十七版"}


def main(argv=None):
    p = argparse.ArgumentParser(description="AI Theater Agents")
    p.add_argument("agent", nargs="?", default="all", choices=[*AGENTS, "all"])
    p.add_argument("--brain", default=None)
    a = p.parse_args(argv)
    brain = get_brain(a.brain)
    for name in (AGENTS if a.agent == "all" else [a.agent]):
        m = importlib.import_module(f"agents.{name}.agent")
        print(f"\n=== {name}  《AI 劇場 {AGENTS[name]}》 brain={brain.name} ===")
        m.show(m.run(brain))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
