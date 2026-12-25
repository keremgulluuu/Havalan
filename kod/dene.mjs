import fs from 'node:fs';
let s=fs.readFileSync('yakala.mjs','utf8');
s=s.replace("const s=await cd('Page.captureScreenshot'","if(process.env.CIFT){await cd('Page.captureScreenshot',{format:'jpeg',quality:10});}const s=await cd('Page.captureScreenshot'");
fs.writeFileSync('yakala2.mjs',s);
