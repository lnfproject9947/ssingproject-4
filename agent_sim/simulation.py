"""기본 시뮬레이션: 미리 정해진 라운드대로 대화 -> 사실/관계 갱신 -> 리포트."""
from .presets import build_agents
from .conversation import run_round
from .processing import extract_and_store, update_reflections
from .report import build_report
from .config import LLM_MODEL


def run_basic():
    agents = build_agents()
    by_name = {a.name: a for a in agents}

    rounds = [
        {"participants": ["민준", "서연", "지호"], "topic": "주말 계획", "turns": 4},
        {"participants": ["서연", "하은"], "topic": None, "turns": 4},
        {"participants": ["민준", "하은", "지호"], "topic": "요즘 관심사", "turns": 4},
    ]

    print(f"엔진: Ollama ({LLM_MODEL}) | 기본 시뮬레이션 시작...\n")
    for i, r in enumerate(rounds, 1):
        parts = [by_name[n] for n in r["participants"]]
        print(f"── 라운드 {i}: {', '.join(r['participants'])} (주제: {r['topic'] or '자유'}) ──")
        history = run_round(parts, r["topic"], r["turns"])
        for s, t in history:
            print(f"   {s}: {t}")
        extract_and_store(parts, history, round_label=f"R{i}")
        update_reflections(parts, history)
        print()

    print(build_report(by_name["민준"], agents))
