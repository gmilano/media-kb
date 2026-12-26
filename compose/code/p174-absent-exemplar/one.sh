#!/usr/bin/env bash
IFS=$'\t' read -r slug br path <<< "$1"
c=$(curl -s -m 12 -o /tmp/claude-0/b_$$ -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$path" 2>/dev/null)
[ "$c" = "200" ] && [ -s /tmp/claude-0/b_$$ ] && echo -e "FOUND\t$slug\t$br\t$path\t$(wc -c < /tmp/claude-0/b_$$)"
rm -f /tmp/claude-0/b_$$
