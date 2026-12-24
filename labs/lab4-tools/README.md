# Lab 4 · Constrained tool calling

```sh
python3 labs/lab4-tools/tool_lab.py
python3 labs/lab4-tools/tool_lab.py '{"tool":"unlisted","arguments":{}}'
python3 labs/lab4-tools/tool_lab.py '{"tool":"search_notes","arguments":{"query":"charging speed"}}'
```

The sources are fictional course fixtures. The starter runs one local lookup. Extend the tool interface with a second simulated tool and a distinct permission rule. Test malformed input, invented tools, loss of permission, and a simulated timeout. Assert that rejected input does not reach the tool implementation.

Check whether each source excerpt supports the full claim. For example, check a claim about the reported battery charge and a separate claim about how quickly the battery charges. Keep source IDs and expected outcomes in your tests. The tests and results serve as your lab evidence.
