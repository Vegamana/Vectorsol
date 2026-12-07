#!/usr/bin/env bash
# Captures real screenshots locally (needs Node). One-time:  npx playwright install chromium
set -e; mkdir -p assets/screens
cat > /tmp/cap.mjs <<'JS'
import { chromium } from 'playwright';
const sites={'boring-foods':'https://boringfoodscompany.com/','startree-fractions':'https://startreefractions.com/','dispazio':'https://dispazio.in/'};
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
for(const [k,u] of Object.entries(sites)){await p.goto(u,{waitUntil:'networkidle'});await p.waitForTimeout(2500);await p.screenshot({path:`assets/screens/${k}.jpg`,type:'jpeg',quality:78});}
await b.close();
JS
npm i --no-save playwright >/dev/null 2>&1 || true
node /tmp/cap.mjs
