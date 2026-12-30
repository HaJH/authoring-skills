# Authoring Skills

문서와 스킬 작성, 작업에서 얻은 판단의 재사용 및 스킬 의존성 검사.

## Skills

| Skill | Use when |
|---|---|
| `/authoring:marp-presentation` | Use when creating slide presentations, pitch decks, or talk materials. Guides the full process from audience analysis through content structuring, visual enhancement, theming, and iterative polish. Use /authoring:marp-presentation to start or continue a presentation. |
| `/authoring:designing-skills` | Use when creating a new skill or redesigning an existing one. Guides intent discovery, skill type selection, reference sourcing, and structure design through conversation before any writing begins. Invoke with /authoring:designing-skills. |
| [`/authoring:distilling-skills`](skills/distilling-skills/SKILL.md) | 작업에서 재사용할 판단을 선별하고 스킬에 기여한다. 소비 리포의 서브모듈 고정 버전을 오프라인에서 검사한다. |

## Install

Clone into your skills directory and the plugin loads on the next session:

```
git clone https://github.com/HaJH/authoring-skills.git ~/.claude/skills/authoring
```

To try it without installing: `claude --plugin-dir ./authoring-skills`.

## Licence

MIT. See [LICENSE](LICENSE).
