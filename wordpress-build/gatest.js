const {chromium}=require('playwright');const B='https://healthy-mediumaquamarine-elk-60.hostingersite.com';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const hits=[];let gtagLoaded=0;
await p.route(/google-analytics\.com\/g\/collect|analytics\.google\.com\/g\/collect/,r=>{const u=new URL(r.request().url());const body=r.request().postData()||'';
  const evs=[u.searchParams.get('en'),...body.split('\n').map(l=>new URLSearchParams(l).get('en'))].filter(Boolean);hits.push(...evs.map(e=>e+' @'+new URL(u.searchParams.get('dl')||'http://x').pathname));r.abort();});
p.on('request',r=>{if(r.url().includes('googletagmanager.com/gtag/js'))gtagLoaded++});
// 1) normal staging visit: nothing should load
await p.goto(B+'/campaigns/daily/',{waitUntil:'networkidle'});await p.waitForTimeout(2500);
console.log('normal staging visit -> gtag loaded:',gtagLoaded,'hits:',hits.length);
// 2) test mode
await p.goto(B+'/campaigns/daily/?ga_test=1',{waitUntil:'networkidle'});await p.waitForTimeout(3500);
await p.evaluate(()=>{document.querySelectorAll('a[href^="tel:"],a[href^="sms:"],a[href^="mailto:"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()))});
for(const sel of ['a[href^="tel:"]','a[href^="mailto:"]']){await p.locator(sel).filter({visible:true}).first().click();await p.waitForTimeout(300)}
await p.setViewportSize({width:390,height:844});await p.waitForTimeout(500);
await p.evaluate(()=>document.querySelectorAll('a[href^="sms:"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault())));
await p.locator('a[href^="sms:"]').filter({visible:true}).first().click();await p.waitForTimeout(300);
await p.goto(B+'/thank-you/?ga_test=1',{waitUntil:'networkidle'});await p.waitForTimeout(3500);
await p.goto(B+'/about/?ga_test=1',{waitUntil:'networkidle'});await p.waitForTimeout(3000);
console.log('test mode -> gtag loaded:',gtagLoaded,'\nevents captured (all blocked from Google):\n '+[...new Set(hits)].join('\n '));
await b.close()})();
