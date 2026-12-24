#!/usr/bin/env bash
set -euo pipefail

repo="$(cd "$(dirname "$0")/.." && pwd)"
output="${1:-csc440-smoke.jsonl}"
port="${CSC440_HOST_OLLAMA_PORT:-11434}"
tag="csc440-webots:r2025a"
if [[ -e "$output" ]]; then
    printf 'Choose a new evidence file. %s already exists.\n' "$output" >&2
    exit 2
fi

if ! docker image inspect "$tag" >/dev/null 2>&1; then
    docker build --platform linux/amd64 -t "$tag" -f "$repo/docs/local-webots.Dockerfile" "$repo/docs"
fi

# The runtime needs neither an administrator account nor access to host files
# beyond this checkout. Evidence returns on stdout and is written by the caller.
docker run --rm --platform linux/amd64 --cap-drop ALL \
    --security-opt no-new-privileges --user student \
    --mount "type=bind,source=$repo,target=/starter,readonly" \
    -e "OLLAMA_HOST=http://host.docker.internal:$port" \
    "$tag" bash -c '
        set -eu
        mkdir -p course
        cp -R /starter/labs /starter/rover course/
        cd course
        printf "Webots test account: %s (uid %s)\n" "$(id -un)" "$(id -u)" >&2
        test "$(id -u)" -ne 0
        status=0
        LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a python3 rover/harness/run_rover.py --smoke --output /tmp/evidence.jsonl >&2 || status=$?
        if [ -s /tmp/evidence.jsonl ]; then
            cat /tmp/evidence.jsonl
        fi
        exit "$status"
    ' > "$output"
printf 'Evidence: %s\n' "$output"
