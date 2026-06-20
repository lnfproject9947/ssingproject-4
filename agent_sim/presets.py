"""시뮬레이션에 등장할 에이전트 프리셋."""
from .agent import Agent


def build_agents():
    return [
        Agent("민준", 24, "대학생", "활발하고 호기심이 많음",
              initial_memories=[{"about": "민준", "fact": "농구를 좋아한다"}]),
        Agent("서연", 26, "카페 사장", "차분하고 친절함",
              initial_memories=[{"about": "서연", "fact": "직접 디저트를 만든다"}]),
        Agent("지호", 23, "대학생", "내성적이고 신중함",
              initial_memories=[{"about": "지호", "fact": "책 읽기를 좋아한다"}]),
        Agent("하은", 28, "교사", "활동적이고 리더십이 있음",
              initial_memories=[{"about": "하은", "fact": "주말마다 등산을 간다"}]),
    ]
