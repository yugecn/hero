#!/bin/bash
# 备份 A股英雄台 到私有仓库 yugecn/hero。用法: bash push_hero.sh DATE
set -e; P=/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8; R=/workspace/work/hero; D=${1:-$(TZ=Asia/Shanghai date +%F)}
G="git -c http.sslCAInfo=$SSL_CERT_FILE"
if [ ! -d $R/.git ]; then rm -rf $R; $G clone https://github.com/yugecn/hero.git $R; else $G -C $R pull -q origin main || true; fi
mkdir -p $R/data $R/src $R/ref $R/site $R/history
cp $P/data/*.py $P/data/embed.json $P/data/snapshot.json $P/data/index.json $P/data/sw.json $R/data/
cp -r $P/src/. $R/src/; cp -r $P/ref/. $R/ref/; cp $P/work/push_hero.sh $R/
cp /workspace/built/sites/79392266-0704-4e55-8c50-6601b7524a41/index.html $R/site/index.html
cp $P/data/embed.json $R/history/$D.json; cp $P/data/embed.json $R/latest.json
printf 'kline*.json\n*.bak\nspot.json\nnode_modules/\n' > $R/.gitignore
[ -f $R/README.md ] || printf '# A股英雄台\n\n私有备份：脚本(data/)、页面源(src/)、已发布页面(site/index.html)、每日收盘快照(history/日期.json)。\n\n更新流程：data/update_snap.py（拉新浪全A、腾讯66日K与指数，生成快照并换进页面）。kline.json 体积大、可重拉，不入库。\n\n仅研究自用，非投资建议。\n' > $R/README.md
cd $R; git add -A
if git diff --cached --quiet; then echo NO_CHANGE; exit 0; fi
git -c user.name=yugecn -c user.email=9625098+yugecn@users.noreply.github.com commit -qm "快照备份 $D"
git branch -M main; $G push -q origin main && echo PUSHED $(git rev-parse --short HEAD)
