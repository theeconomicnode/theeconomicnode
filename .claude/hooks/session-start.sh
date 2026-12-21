#!/bin/bash
# Session start for The Economic Node (founder, Dec 17, 2026: "session-start hook that installs tools and pulls both repos").
# Same script in theeconomicnode/theeconomicnode and theeconomicnode/research. Safe to run again at any time:
#   bash <either checkout>/.claude/hooks/session-start.sh
# Standing tasks run it as their first step, because a project thread starts in the folder that holds the
# clones, where a repository's own hook does not fire.
#  1. Installs the Python packages the tools and CI use, only when a requirements file changed.
#  2. On a fresh start, fetches main in every sibling clone and fast-forwards a clone that has no work of its own.
#  3. Links the research repository's skills (.claude/skills/*) into ~/.claude/skills so every session finds them.
#  4. Installs the research repository's data guard (.claude/hooks/data-guard.py) as a PreToolUse hook in
#     ~/.claude/settings.json, so no session reads data/scan2 or data/sealed outside frozen code (Dec 19, 2026).
set -uo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ] && [ -z "${TEN_SESSION_START:-}" ]; then
  exit 0
fi

source_kind="startup"
if [ ! -t 0 ]; then
  input="$(timeout 2 cat 2>/dev/null || true)"
  case "$input" in
    *'"source":"resume"'*|*'"source": "resume"'*|*'"source":"compact"'*|*'"source": "compact"'*|*'"source":"clear"'*|*'"source": "clear"'*) source_kind="later" ;;
  esac
fi

here="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
parent="$(dirname "$here")"
log() { echo "session-start: $*" >&2; }

# 1. Python packages (system Python; hash file kept in its package directory)
purelib="$(python3 -I -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
hashes="$purelib/.ten-session-start.sha256"
reqs=()
for d in "$parent"/*/; do
  for f in tools/distribute/requirements.txt; do
    [ -f "$d$f" ] && reqs+=("$d$f")
  done
done
if [ ${#reqs[@]} -gt 0 ] && ! sha256sum --check --status "$hashes" 2>/dev/null; then
  rm -f "$hashes" 2>/dev/null
  if python3 -m pip install --quiet --disable-pip-version-check "${reqs[@]/#/-r}" \
       opentimestamps-client==0.8.0 2>/tmp/ten-pip.log; then
    sha256sum "$here/.claude/hooks/session-start.sh" "${reqs[@]}" > "$hashes" 2>/dev/null || rm -f "$hashes"
    log "python packages installed"
  else
    log "pip install failed (see /tmp/ten-pip.log); tools that need publish packages may not run"
  fi
fi

# 2. Fresh clones: fetch main; fast-forward only a clean clone whose branch has no commits of its own
if [ "$source_kind" = "startup" ]; then
  for d in "$parent"/*/; do
    [ -d "$d.git" ] || continue
    git -C "$d" fetch --quiet origin main 2>/dev/null || { log "fetch failed in $(basename "$d")"; continue; }
    if [ -z "$(git -C "$d" status --porcelain 2>/dev/null)" ] \
       && git -C "$d" merge-base --is-ancestor HEAD FETCH_HEAD 2>/dev/null; then
      git -C "$d" merge --quiet --ff-only FETCH_HEAD 2>/dev/null && log "$(basename "$d") is at origin/main"
    fi
  done
fi

# 3. Skills from the research repository, available in every working folder
for d in "$parent"/*/; do
  [ -d "$d.claude/skills" ] || continue
  mkdir -p "$HOME/.claude/skills" 2>/dev/null || break
  for s in "$d".claude/skills/*/; do
    [ -f "${s}SKILL.md" ] || continue
    ln -sfn "${s%/}" "$HOME/.claude/skills/$(basename "$s")" 2>/dev/null
  done
done

# 4. Data guard for confirmation and sealed data, in every working folder (founder decision, Dec 19, 2026)
guard="$parent/research/.claude/hooks/data-guard.py"
if [ -f "$guard" ]; then
  python3 -I - "$HOME/.claude/settings.json" "$guard" <<'PY' 2>/dev/null || log "data guard not installed"
import json, os, sys
path, guard = sys.argv[1:3]
cfg = json.load(open(path)) if os.path.isfile(path) else {}
cmd = f'python3 -I "{guard}"'
pre = cfg.setdefault('hooks', {}).setdefault('PreToolUse', [])
if not any(h.get('command', '').endswith('data-guard.py"') for e in pre for h in e.get('hooks', [])):
    pre.append({'matcher': 'Read|Grep|Edit|Write|MultiEdit|NotebookEdit|Bash', 'hooks': [{'type': 'command', 'command': cmd}]})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(cfg, open(path, 'w'), indent=2)
    print('session-start: data guard installed', file=sys.stderr)
PY
fi
exit 0
