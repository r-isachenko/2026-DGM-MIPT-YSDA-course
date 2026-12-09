// Rasterise assets/diagrams/*.svg to PNG at 2x with headless Chrome (offline).
const fs=require('fs'),path=require('path');
const {createRequire}=require('module');
const req=createRequire('/Users/matvey/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/package.json');
const dir=path.resolve(__dirname,'../assets/diagrams');
(async()=>{
 const {chromium}=req('playwright');
 const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
 const page=await browser.newPage({deviceScaleFactor:1});
 await page.route('**/*',r=>r.request().url().startsWith('file:')||r.request().url().startsWith('data:')?r.continue():r.abort());
 for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.svg'))){
  const svg=fs.readFileSync(path.join(dir,f),'utf8');
  const [w,h]=svg.match(/viewBox="0 0 (\d+) (\d+)"/).slice(1).map(Number);
  // 2x by enlarging the SVG itself: deviceScaleFactor 2 tiles wide pages in headless Chrome.
  const big=svg.replace(/width="\d+" height="\d+"/,`width="${2*w}" height="${2*h}"`);
  await page.setViewportSize({width:2*w,height:2*h});
  await page.setContent(`<html><body style="margin:0;background:white;overflow:hidden">${big}</body></html>`);
  await page.locator('svg').screenshot({path:path.join(dir,f.replace('.svg','.png'))});
  console.log('png',f,w,h);
 }
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
