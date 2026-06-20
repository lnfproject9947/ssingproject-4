"""라운드 후처리: 대화에서 사실(Fact)을 뽑아 기억에 저장하고, 관계(Reflection)를 갱신한다."""
from .models import Memory
from . import llm


def extract_and_store(participants, history, round_label=""):
    """각 참가자에 대한 사실을 뽑아, 그 사람을 '제외한' 나머지 참가자 기억에 저장."""
    convo = "\n".join(f"{s}: {t}" for s, t in history)
    for subject in participants:
        system = ('대화에서 특정 인물에 대해 새로 드러난 사실만 뽑는다. '
                  '사실은 반드시 한국어로 쓴다. 중국어나 영어는 절대 쓰지 마라. '
                  'JSON으로만 출력: {"facts": ["사실1", "사실2"]}. 없으면 빈 배열.')
        user = f"대화:\n{convo}\n\n'{subject.name}'에 대해 이 대화에서 알 수 있는 사실들을 뽑아라."
        data = llm.chat_json(system, user, default={"facts": []})
        facts = data.get("facts", []) if isinstance(data, dict) else []
        for fact in facts:
            if not fact:
                continue
            for other in participants:
                if other is subject:
                    continue  # 본인 빼고 나머지가 기억함
                other.memory.append(Memory(about=subject.name, fact=str(fact), round_label=round_label))


def update_reflections(participants, history):
    """참여한 모든 (나, 상대) 쌍에 대해 관계 요약을 갱신."""
    convo = "\n".join(f"{s}: {t}" for s, t in history)
    for a in participants:
        for b in participants:
            if a is b:
                continue
            facts = a.facts_about(b.name)
            prev = a.relations.get(b.name, "(아직 인상 없음)")
            system = "한 사람이 다른 사람을 어떻게 생각하는지 반드시 한국어 한 문장으로만 요약한다. 중국어나 영어는 절대 쓰지 마라."
            user = (f"나는 '{a.name}'. 상대는 '{b.name}'.\n"
                    f"내가 {b.name}에 대해 아는 사실: {facts}\n"
                    f"이전 인상: {prev}\n"
                    f"최근 대화:\n{convo}\n\n"
                    f"{b.name}에 대한 나의 현재 인상을 한 문장으로:")
            a.relations[b.name] = llm.chat(system, user)
