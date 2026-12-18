const {chromium}=require('playwright');const jobs=require('/tmp/claude-0/sc/jobs.json');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [h,o] of jobs){await p.goto('file://'+h);await p.waitForSelector('body[data-ready]');await p.waitForTimeout(100);await p.screenshot({path:o});}
await b.close();})();
