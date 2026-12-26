#!/bin/bash
r="$1"
if timeout 25 git ls-remote "https://github.com/$r" HEAD >/dev/null 2>&1; then echo "ALIVE $r"; else echo "GONE  $r"; fi
