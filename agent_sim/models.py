from dataclasses import dataclass


@dataclass
class Memory:
    """에이전트가 가진 기억 한 조각 = '누구에 대한' '무슨 사실'인지"""
    about: str          # 이 사실이 누구에 대한 것인지 (자기 자신이면 자기 이름)
    fact: str           # 사실 내용
    round_label: str = ""   # 언제 알게 됐는지 (라운드/시간 표시)
