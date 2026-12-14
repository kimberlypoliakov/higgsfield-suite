#!/bin/bash
# Usage: fetch_list.sh OUTDIR URLPREFIX slug1 slug2 ...   (sleep 1s between requests)
out=$1; pre=$2; shift 2; mkdir -p "$out"
for s in "$@"; do f="$out/$(echo "$s"|tr '/' '_').html"; [ -s "$f" ] && continue
  curl -sL -A "Mozilla/5.0" "$pre$s" -o "$f" -w "$s %{http_code} %{size_download}\n"; sleep 1; done
