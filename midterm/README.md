# Architecture and debugging audit · code preview

```sh
python3 midterm/audit_preview.py valid
python3 midterm/audit_preview.py malformed
python3 midterm/audit_preview.py out-of-bounds
```

Use the fixtures to trace the input, parsing, and proposed command. The preview intentionally crashes or accepts unsuitable commands on some inputs. It has no connection to a model, rover, shell, or network. Record reproducible failures, choose an order for your fixes, and use the Canvas instructions for the individual submission and technical defense.
