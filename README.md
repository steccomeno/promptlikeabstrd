# promptlikeabstrd

**Think naturally. Prompt precisely.**

An English-first, open-source Agent Skill that transforms raw human intent into clear, domain-aware AI prompts. It rewrites your request; it does not execute it.

## Install in Claude Code

```sh
git clone https://github.com/steccomeno/promptlikeabstrd.git
cd promptlikeabstrd
mkdir -p "$HOME/.claude/skills"
# Review any existing destination before replacing it.
cp -R skills/promptlikeabstrd "$HOME/.claude/skills/"
```

Start Claude Code and try:

```text
/promptlikeabstrd expert Find clients for our fintech and check Salesforce first. Draft emails, don't send them.
```

Modes: `quick`, `expert` (default), `deep`, `audit`.

## Claude web / desktop

Where custom Skills are enabled, ZIP the `skills/promptlikeabstrd/` folder with its SKILL.md and LICENSE, then upload it as a custom skill. Availability and administrator settings vary. Alternatively, copy the contents of SKILL.md into a conversation as instructions and supply a prompt to refine.

## Design

Preserve intent and explicit constraints; use meaningful domain vocabulary; add only useful structure; re-evaluate fidelity before returning a result. No runtime scripts, API keys, local models, network calls or external integrations are required by the skill. Your host AI processes the prompt and its normal usage limits and privacy policies apply. The skill is instructional, not an enforceable security sandbox.

English is the primary design language; other input languages are supported by instruction but not yet empirically evaluated.

## Evaluation

`tests/cases.json` contains English behavioral fixtures. `tests/validate.py` checks package structure and fixture integrity using Python's standard library (optional development tool only). See `tests/evaluation.md` for a reproducible manual model evaluation. Structural checks are not evidence of model performance. No external model benchmark has been run yet.

## References

- https://agentskills.io/specification — format
- https://code.claude.com/docs/en/skills — host installation and invocation
- https://poteto.fyi/en/pstack/ — conceptual inspiration for semantic reframing and sharpening; no third-party skill code bundled

MIT license. See LICENSE. Version 0.1.0 (initial candidate).
