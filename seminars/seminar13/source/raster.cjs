const fs=require('fs'),path=require('path'),{createRequire}=require('module');
const modules=process.env.NODE_MODULES_ROOT||'/Users/matvey/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const req=createRequire(modules+'/package.json'),{chromium}=req('playwright');
const root=path.resolve(__dirname,'..');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
 const page=await browser.newPage({deviceScaleFactor:2});
 for(const name of fs.readdirSync(root+'/assets').filter(n=>n.endsWith('.svg'))){
  const svg=fs.readFileSync(root+'/assets/'+name,'utf8');const vb=svg.match(/viewBox="([^"]+)"/);if(!vb)throw Error('Missing viewBox '+name);
  const [, ,w,h]=vb[1].split(/\s+/).map(Number);const width=900,height=Math.ceil(width*h/w);
  await page.setViewportSize({width,height});
  await page.setContent(`<html><body style="margin:0;background:white"><img style="display:block;width:100%;height:auto" src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}"></body></html>`);
  await page.locator('img').evaluate(im=>im.decode());await page.screenshot({path:root+'/assets/'+name.replace('.svg','.png')});
 }
 await browser.close();console.log('Rasterized SVG companions for notebook attachments');
})();
