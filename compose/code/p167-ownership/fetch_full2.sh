#!/bin/bash
# $1 = "slug<TAB>path"
s="${1%%	*}"; L="${1##*	}"; out="$2"; safe="${s//\//__}"
code=$(curl -s -o "$out/${safe}::${L//\//_}" -w '%{http_code}' --max-time 25 "https://raw.githubusercontent.com/$s/HEAD/$L")
[ "$code" != "200" ] && rm -f "$out/${safe}::${L//\//_}"
