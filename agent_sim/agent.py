"""Agent 클래스 = 이름/나이/직업/성격 + 기억(Memory) + 관계맵(Reflection)을 가진 가상 인물."""
from .models import Memory
from . import llm


class Agent:
    def __init__(self, name, age, occupation, personality, initial_memories=None):
        self.name = name
        self.age = age
        self.occupation = occupation
        self.personality = personality
        self.memory = []        # List[Memory] : 사실 기반 기억
        self.relations = {}     # {상대이름: 관계요약(Reflection 문자열)}
        if initial_memories:
            for m in initial_memories:
                self.memory.append(Memory(about=m.get("about", self.name), fact=m["fact"]))

    # ----- 조회 -----
    def knows(self, other_name):
        return other_name in self.relations or any(m.about == other_name for m in self.memory)

    def facts_about(self, other_name):
        return [m.fact for m in self.memory if m.about == other_name]

    def self_facts(self):
        return [m.fact for m in self.memory if m.about == self.name]

    def persona(self):
        return f"이름:{self.name}, 나이:{self.age}, 직업:{self.occupation}, 성격:{self.personality}"

    # ----- 대화 -----
    def speak(self, others, history, topic=None):
        first_meeting = all(not self.knows(o.name) for o in others)

        known_lines = []
        for o in others:
            facts = self.facts_about(o.name)
            rel = self.relations.get(o.name)
            if facts or rel:
                known_lines.append(f"- {o.name}: 아는사실={facts}, 인상={rel}")
        known = "\n".join(known_lines) or "(상대에 대해 아는 정보 없음)"

        guide = ("상대를 처음 만났으니 가벼운 인사와 자기소개부터 해라. 억지로 주제를 꺼내지 마라."
                 if first_meeting else
                 "아는 사이이니 기억을 바탕으로 자연스럽게 대화를 이어가라.")

        system = (f"너는 '{self.name}'(이)라는 사람이다. 그 사람으로서 자연스럽게 대화한다.\n"
                  f"프로필: {self.persona()}\n"
                  f"{guide}\n"
                  "반드시 한국어로만 말해라. 중국어나 영어는 절대 쓰지 마라. "
                  "1~2문장으로 짧게, 따옴표나 설명 없이 대사만 출력해라.")

        convo = "\n".join(f"{s}: {t}" for s, t in history) or "(아직 대화 없음)"
        user = (f"같이 있는 사람: {', '.join(o.name for o in others)}\n"
                f"내 관심사/기억: {self.self_facts()}\n"
                f"상대에 대해 내가 아는 것:\n{known}\n"
                f"대화 주제: {topic or '없음(자유롭게, 내 기억에서 꺼내도 됨)'}\n"
                f"지금까지 대화:\n{convo}\n\n"
                f"이제 '{self.name}'(으)로서 다음 한 마디:")
        text = llm.chat(system, user).strip()
        # 모델이 가끔 "이름:" 을 앞에 붙이는 것 제거
        for p in (f"{self.name}:", f"{self.name} :"):
            if text.startswith(p):
                text = text[len(p):].strip()
        # 양끝 따옴표 제거
        text = text.strip('"').strip("'").strip()
        return text
