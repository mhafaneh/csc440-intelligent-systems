# Architecture and debugging audit · code preview

Use Python 3.12 or later from the repository root. The optional preview is an offline mock with six named replays. Start with the control case, reproduce each failure separately, and keep its result.

```sh
python3 midterm/audit_preview.py valid
python3 midterm/audit_preview.py context-limit
python3 midterm/audit_preview.py timeout
python3 midterm/audit_preview.py malformed
python3 midterm/audit_preview.py invalid-tool
python3 midterm/audit_preview.py out-of-bounds
```

The supplied preview intentionally crashes or accepts unsuitable proposals on some fixtures. Trace the input, runtime, parser, and proposed command. Nothing is connected to a live model, rover, shell, or network. The mock context budget counts characters so replays are repeatable. The timeout is simulated without a real wait.

For the audit, use the Canvas instructions for the individual submission and technical defense. Keep the valid control working, document before and after behavior, and add tests for the failure modes. Explain what the mock can establish and where a live integration would need separate evidence.
