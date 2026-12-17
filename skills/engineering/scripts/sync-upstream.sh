#!/usr/bin/env bash
set -euo pipefail

skills="${SKILLS_DIR:-$HOME/.agents/skills}"
status=0

for copy in "$skills"/engineering-*/; do
  snapshot="$copy/UPSTREAM.md"
  [[ -f "$snapshot" ]] || continue
  leaf="$(basename "$copy")"
  upstream="$skills/principle-${leaf#engineering-}/SKILL.md"

  if [[ ! -f "$upstream" ]]; then
    echo "deleted upstream  $leaf  (your copy is kept)"
  elif diff -q "$snapshot" "$upstream" >/dev/null; then
    echo "in sync           $leaf"
  else
    echo "changed upstream  $leaf"
    diff -u "$snapshot" "$upstream" | sed 's/^/    /' || true
    status=1
  fi
done

if [[ "${1:-}" == "--accept" ]]; then
  for copy in "$skills"/engineering-*/; do
    leaf="$(basename "$copy")"
    upstream="$skills/principle-${leaf#engineering-}/SKILL.md"
    [[ -f "$copy/UPSTREAM.md" && -f "$upstream" ]] && cp "$upstream" "$copy/UPSTREAM.md"
  done
  echo "snapshots moved to current upstream; merge any changes into your SKILL.md copies"
  exit 0
fi

exit "$status"
