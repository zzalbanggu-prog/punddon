#!/usr/bin/env bash
# IndexNow 제출 (네이버·빙 등). 인자 없으면 public/sitemap.xml 전체, 인자로 주소를 주면 그 주소만.
# 예) tools/indexnow.sh                       → 사이트맵 전체
#     tools/indexnow.sh https://punddon.com/schd https://punddon.com/tesla
set -euo pipefail
KEY=a27411cacb5f58cf42a5c46d81e052c6
HOST=punddon.com
cd "$(dirname "$0")/.."
if [ "$#" -gt 0 ]; then URLS=("$@"); else
  mapfile -t URLS < <(grep -o '<loc>[^<]*</loc>' public/sitemap.xml | sed 's/<\/\?loc>//g'); fi
LIST=$(printf '"%s",' "${URLS[@]}"); LIST="[${LIST%,}]"
BODY="{\"host\":\"$HOST\",\"key\":\"$KEY\",\"keyLocation\":\"https://$HOST/$KEY.txt\",\"urlList\":$LIST}"
for EP in https://api.indexnow.org/indexnow https://searchadvisor.naver.com/indexnow; do
  CODE=$(curl -s -o /dev/null -w '%{http_code}' -X POST "$EP" -H 'Content-Type: application/json; charset=utf-8' --data "$BODY")
  echo "$EP -> $CODE (${#URLS[@]}개, 200·202면 성공)"
done
