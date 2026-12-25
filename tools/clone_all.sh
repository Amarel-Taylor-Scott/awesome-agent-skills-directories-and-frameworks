#!/usr/bin/env bash
# Clones each repository of data/to_clone.txt for study: newest commit only, no working tree, big files left on the server.
# One at a time, a second apart. What is cloned is other people's work: it is read as data and never run.
cd "$(dirname "$0")/.." || exit 1
while read -r repo; do
  [ -n "$repo" ] || continue; d="sources/${repo/\//__}"
  if [ -d "$d" ]; then continue; fi
  if GIT_TERMINAL_PROMPT=0 timeout 300 git clone --quiet --depth 1 --filter=blob:limit=300k --no-checkout "https://github.com/$repo.git" "$d" 2>/dev/null; then echo "$(date -u +%H:%M:%S) cloned $repo $(du -s -x "$d" | cut -f1)KB"; else echo "$(date -u +%H:%M:%S) FAILED $repo"; rm -rf "$d"; fi
  sleep 1
done < data/to_clone.txt
echo "FINISHED: $(ls sources | wc -l) repositories, $(du -s -x -h sources | cut -f1)"
