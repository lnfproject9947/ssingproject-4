"""추가 과제: 시간 + 공간 시뮬레이션.
각 에이전트가 하루 시간대별 장소를 계획(Planning)하고,
같은 시간/같은 장소에 있는 에이전트끼리 자동으로 대화한다. 가상 2일 후 리포트를 파일로 저장."""
import os

from .presets import build_agents
from .conversation import run_round
from .processing import extract_and_store, update_reflections
from .report import build_report
from . import llm
from .config import LLM_MODEL

PLACES = ["집", "학교", "카페", "레스토랑"]
TIME_SLOTS = ["08:00", "12:00", "16:00", "20:00"]
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")


def plan_day(agent, day):
    """에이전트가 하루 시간대별 장소를 계획."""
    system = ("하루 시간대별로 어디 있을지 계획한다. "
              f"가능한 장소: {PLACES} ('집'은 자기 집). "
              "사람들과 어울리도록 가끔 학교/카페/레스토랑에도 간다. "
              'JSON으로만 출력. 예: {"08:00":"집","12:00":"학교","16:00":"카페","20:00":"집"}')
    user = (f"나는 {agent.name} ({agent.occupation}, {agent.personality}). "
            f"{day}일차 하루 계획을 시간대 {TIME_SLOTS} 각각에 대해 짜라.")
    data = llm.chat_json(system, user, default={})
    plan = {}
    for slot in TIME_SLOTS:
        place = data.get(slot) if isinstance(data, dict) else None
        plan[slot] = place if place in PLACES else "집"
    return plan


def run_world(days=2):
    agents = build_agents()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"엔진: Ollama ({LLM_MODEL}) | 시간+공간 시뮬레이션 시작 ({days}일)...\n")

    for day in range(1, days + 1):
        print(f"==== {day}일차 ====")
        plans = {a.name: plan_day(a, day) for a in agents}

        for slot in TIME_SLOTS:
            location = {}
            for a in agents:
                place = plans[a.name][slot]
                location.setdefault(place, []).append(a)

            for place, group in location.items():
                if place == "집":
                    continue  # 집은 각자 따로 (대화 없음)
                if len(group) >= 2:
                    names = ", ".join(a.name for a in group)
                    print(f"[{day}일 {slot}] {place}: {names} 만남")
                    history = run_round(group, topic=None, turns=3)
                    for s, t in history:
                        print(f"      {s}: {t}")
                    extract_and_store(group, history, round_label=f"D{day}-{slot}")
                    update_reflections(group, history)
        print()

    target = agents[0]
    report = build_report(target, agents)
    print(report)

    path = os.path.join(OUTPUT_DIR, f"report_{target.name}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"\n📄 리포트 저장됨: {path}")
