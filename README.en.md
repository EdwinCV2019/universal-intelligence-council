# UIC 1.1.0-rc.1 · Evaluation candidate

[Benchmark](benchmark/README.md) · [Stable release](https://github.com/EdwinCV2019/universal-intelligence-council/tree/36618379773f60f9124bd1c441c63bad101cdcef)

Download the ZIP from this branch. Use a clean project without another active copy. Quality and token savings remain unmeasured.

## Claude Code · experimental

Copy the full consejo folder into the project at `.claude/skills/consejo/`. Check for SKILL.md there and invoke `/consejo ayuda in English`. Manual invocation is configured in frontmatter for Claude Code and agents/openai.yaml for Codex. Client testing is pending.

# Universal Intelligence Council 

[Español](README.md) · [MIT](LICENSE) · [Checks](tests.md)

UIC compares alternatives, leads with a recommendation and closes with assumptions that could reverse it. It combines five perspectives in one response by default. A critic, a first-principles thinker, an expansionist, an outsider and an executor examine the decision. Specialist perspectives are added when relevant. These are simulated viewpoints, not independent votes.

## Install in Codex

1. Select **Code → Download ZIP** on GitHub and extract the archive.
2. Copy the entire `consejo` folder into `%USERPROFILE%\.agents\skills\` on Windows or `~/.agents/skills/` on macOS and Linux. Create missing directories. For project use only, choose `.agents/skills/` in the project root.
3. Check for `skills/consejo/SKILL.md` and its sibling directories. Open a Codex session and enter `$consejo ayuda in English`.

Back up local edits before replacing the folder. Remove only the installed consejo folder to uninstall.

## Try it

> $consejo comparar Should I pay 120 annually or 12 monthly for 6 to 11 months of use? Answer in English.

Monthly payments cost less for up to nine months. At ten months the plans tie. Check cancellation terms before choosing.

Use automatic mode by default. Add `eco` for brevity, `profundo` or `exhaustivo` for deeper review, `auditar` or `segunda-opinion` for audits, `riesgos` or `supuestos` for sensitivity, and `actualizar` or `ampliar` for follow-ups.

No extra API key, scripts or built-in telemetry. Host limits, permissions and data policies apply. Token savings are unmeasured. Keep secrets out of prompts and seek qualified review for high-impact decisions. Claude Code installation remains unverified.
