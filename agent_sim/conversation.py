"""한 라운드의 대화를 진행한다 (스피커 순환)."""


def run_round(participants, topic=None, turns=4):
    history = []  # [(이름, 대사)]
    for t in range(turns):
        speaker = participants[t % len(participants)]
        others = [p for p in participants if p is not speaker]
        line = speaker.speak(others, history, topic)
        history.append((speaker.name, line))
    return history
