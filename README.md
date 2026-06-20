# 생성형 에이전트 시뮬레이션 (Generative Agent Simulation)

가상 인물(에이전트)들이 서로 **대화**하고, 대화에서 **사실(Fact)**을 추출해 서로의 **기억(Memory)**에 저장하며,
상대에 대한 **관계/인상(Reflection)**을 누적하는 시뮬레이션입니다. 스탠퍼드 *Smallville* 연구의 미니 버전이며,
LLM은 OpenAI 대신 **로컬 Ollama**로 동작합니다.

## 핵심 개념
- **에이전트**: 이름·나이·직업·성격 + Memory(사실 기억) + Relation Map(관계 요약)
- **대화 라운드**: 2명 이상이 한 라운드에서 대화. 주제는 선택(없으면 기억에서 꺼냄). 처음 만나면 인사·자기소개부터.
- **Fact 추출**: 라운드 후 LLM이 각 인물에 대한 사실을 뽑아, **본인을 제외한 나머지 참가자의 기억**에 저장
- **Reflection**: 라운드 후 참여한 모든 (나↔상대) 쌍의 관계 인상을 갱신
- **리포트**: 특정 에이전트 시점에서, 상대별로 [아는 사실] → [관계/인상] 순으로 출력

## 추가 과제 (시간 + 공간)
`--world` 모드:
- 활동 시간(08:00~20:00) + 공간(집/학교/카페/레스토랑) 설정
- 각 에이전트가 하루 시작 전 **시간대별 장소를 계획(Planning)**
- **같은 시간·같은 장소**에 있는 에이전트끼리 자동으로 대화
- 가상 2일 후, 한 에이전트 시점 리포트를 `agent_sim/output/`에 **파일로 저장**

## 실행 방법

### 1) 로컬 Ollama 준비 (Docker)
```bash
docker start ollama
docker exec -it ollama ollama pull qwen2.5:3b
```

### 2) 파이썬 환경
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3) 실행
```bash
python main.py            # 기본 시뮬레이션 (라운드 기반)
python main.py --world    # 추가 과제: 시간+공간 시뮬레이션 (2일, 리포트 파일 저장)
python main.py --world --days 3   # 일수 지정
```

## 폴더 구조
```
.
├── main.py                  # 시작점 (기본 / --world)
└── agent_sim/
    ├── config.py            # .env 로딩
    ├── llm.py               # Ollama 호출 헬퍼
    ├── models.py            # Memory 데이터 구조
    ├── agent.py             # Agent 클래스 (대화/기억/관계)
    ├── presets.py           # 등장 에이전트 정의
    ├── conversation.py      # 라운드 대화 진행
    ├── processing.py        # Fact 추출 + Reflection 갱신
    ├── report.py            # 리포트 생성
    ├── simulation.py        # 기본 시뮬레이션
    └── world.py             # 추가: 시간+공간 시뮬레이션
```

## 기술 스택
- Python
- Ollama (로컬 LLM, 기본 모델 `qwen2.5:3b`)
