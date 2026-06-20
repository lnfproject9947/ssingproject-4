"""특정 에이전트 시점의 리포트 생성."""


def build_report(agent, all_agents):
    lines = []
    lines.append("=" * 60)
    lines.append(f"📋 '{agent.name}' 시점 리포트")
    lines.append("=" * 60)
    for o in all_agents:
        if o is agent:
            continue
        lines.append(f"\n▶ {o.name} ({o.occupation})")
        facts = agent.facts_about(o.name)
        if facts:
            lines.append("  [알고 있는 사실]")
            for f in facts:
                lines.append(f"   • {f}")
        else:
            lines.append("  [알고 있는 사실] (아직 없음)")
        rel = agent.relations.get(o.name, "(아직 인상 없음)")
        lines.append(f"  [관계/인상] {rel}")
    lines.append("\n" + "=" * 60)
    return "\n".join(lines)
