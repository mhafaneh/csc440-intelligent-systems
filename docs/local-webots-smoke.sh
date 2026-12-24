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
        export DISPLAY=:99 LIBGL_ALWAYS_SOFTWARE=1
        Xvfb "$DISPLAY" -screen 0 1280x1024x24 -nolisten tcp -ac >&2 &
        display_pid=$!
        trap "kill $display_pid 2>/dev/null || true" EXIT
        for attempt in $(seq 1 50); do
            [ -S /tmp/.X11-unix/X99 ] && break
            sleep .1
        done
        if [ ! -S /tmp/.X11-unix/X99 ]; then
            printf "The virtual display did not start.\n" >&2
            exit 1
        fi
        status=0
        python3 rover/harness/run_rover.py --smoke --output /tmp/evidence.jsonl >&2 || status=$?
        if [ -s /tmp/evidence.jsonl ]; then
            cat /tmp/evidence.jsonl
        fi
        exit "$status"
    ' > "$output"
printf 'Evidence: %s\n' "$output"
