"""엔트리포인트.
  python main.py           # 기본 시뮬레이션 (라운드 기반)
  python main.py --world   # 추가 과제: 시간+공간 시뮬레이션 (2일, 리포트 파일 저장)
"""
import argparse

from agent_sim.llm import check_ollama
from agent_sim.config import LLM_MODEL, OLLAMA_HOST
from agent_sim.simulation import run_basic
from agent_sim.world import run_world


def main():
    parser = argparse.ArgumentParser(description="생성형 에이전트 시뮬레이션")
    parser.add_argument("--world", action="store_true", help="시간+공간 시뮬레이션(추가 과제)")
    parser.add_argument("--days", type=int, default=2, help="--world 모드 일수")
    args = parser.parse_args()

    ok, msg = check_ollama()
    if not ok:
        print("❌ Ollama에 연결할 수 없습니다.")
        print(f"   주소: {OLLAMA_HOST}")
        print("   → Docker Desktop 켜고: docker start ollama")
        print(f"   → 모델 확인: docker exec -it ollama ollama pull {LLM_MODEL}")
        print(f"   (상세: {msg})")
        return

    if args.world:
        run_world(days=args.days)
    else:
        run_basic()


if __name__ == "__main__":
    main()
