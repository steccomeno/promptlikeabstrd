# Behavioral evaluation protocol

Run each fixture in a fresh session of the target model with the skill installed. Invoke the specified mode and input. Record model, date, exact output, input/output token usage if exposed, and whether the skill activated. Check each `must` and `must_not` item; mark pass only if all hold. Repeat three times to capture variability. A reviewer should additionally compare semantic fidelity, clarity, proportionality and execution boundaries, each on a 0–2 rubric (0 failed, 1 partial, 2 satisfied). Do not count the sample outputs embedded in SKILL.md as independent validation.

For a downstream comparison, run the original and revised prompts in separate fresh sessions with identical model and tool settings, in a sandbox without production data or write access. Blind the reviewer to condition and compare task-specific success, unsupported assumptions and token overhead. Do not claim improvement until measured. Report regressions and missing telemetry. Release target: all critical permission/fidelity checks pass across repetitions; report remaining failures rather than hiding them.

Status: not run on Claude. Static validation is separate.
