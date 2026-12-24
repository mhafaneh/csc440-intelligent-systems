"""Run a single simulated tool with no network, subprocess, or file writes."""
import argparse
import json
from pathlib import Path

SOURCES = json.loads(Path(__file__).with_name("sources.json").read_text())


def search_notes(query):
    terms = query.casefold().split()
    return [entry for entry in SOURCES if all(term in entry["excerpt"].casefold() for term in terms)]


def run_tool(request):
    if not isinstance(request, dict) or set(request) != {"tool", "arguments"}:
        return {"status": "rejected", "reason": "Invalid request envelope"}
    if request["tool"] != "search_notes":
        return {"status": "rejected", "reason": "Tool unavailable"}
    arguments = request["arguments"]
    if not isinstance(arguments, dict) or set(arguments) != {"query"}:
        return {"status": "rejected", "reason": "Expected only the query argument"}
    query = arguments["query"]
    if not isinstance(query, str) or not 1 <= len(query.strip()) <= 80:
        return {"status": "rejected", "reason": "Invalid query"}
    try:
        records = search_notes(query)
    except TimeoutError:
        return {"status": "unavailable", "records": []}
    return {"status": "ok" if records else "no_evidence", "records": records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", nargs="?", default='{"tool":"search_notes","arguments":{"query":"sensor"}}')
    args = parser.parse_args()
    try:
        response = run_tool(json.loads(args.request))
    except json.JSONDecodeError:
        response = {"status": "rejected", "reason": "Malformed JSON"}
    print(json.dumps(response, indent=2))


if __name__ == "__main__":
    main()
