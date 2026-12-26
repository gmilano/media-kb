#!/bin/bash
# raw is CASE-SENSITIVE (48-L3), so case variants are separate probes, not duplicates.
slug="$1"; out="$2"; safe="${slug//\//__}"
for L in LICENSE LICENSE.md LICENSE.txt LICENSE.rst LICENCE LICENCE.md LICENCE.txt \
         COPYING COPYING.txt COPYING.md COPYING.LESSER \
         LICENSE-MIT LICENSE-MIT.txt LICENSE-APACHE LICENSE-APACHE.txt LICENSE-APACHE-2.0 \
         license license.md license.txt licence License License.md License.txt Licence NOTICE; do
  code=$(curl -s -o "$out/$safe::$L" -w '%{http_code}' --max-time 25 \
    "https://raw.githubusercontent.com/$slug/HEAD/$L")
  [ "$code" != "200" ] && rm -f "$out/$safe::$L"
done
