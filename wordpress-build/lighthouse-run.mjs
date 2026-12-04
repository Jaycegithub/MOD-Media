import lighthouse from 'lighthouse';
import * as chromeLauncher from 'chrome-launcher';
import fs from 'fs';
const B='https://healthy-mediumaquamarine-elk-60.hostingersite.com';
const pages=process.argv[2].split(',');const tag=process.argv[3]||'run';
const chrome=await chromeLauncher.launch({chromePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',chromeFlags:['--headless=new','--no-sandbox','--ignore-certificate-errors']});
const out=[];
for(const u of pages){for(const ff of ['mobile','desktop']){
  const flags={port:chrome.port,output:'json',logLevel:'error',formFactor:ff,screenEmulation:ff==='desktop'?{mobile:false,width:1350,height:940,deviceScaleFactor:1,disabled:false}:undefined,
    throttling:ff==='desktop'?{rttMs:40,throughputKbps:10240,cpuSlowdownMultiplier:1,requestLatencyMs:0,downloadThroughputKbps:0,uploadThroughputKbps:0}:undefined};
  const r=await lighthouse(B+u,flags,ff==='desktop'?{extends:'lighthouse:default',settings:{formFactor:'desktop',screenEmulation:flags.screenEmulation,throttling:flags.throttling}}:undefined);
  const L=r.lhr;const sc=Object.fromEntries(Object.entries(L.categories).map(([k,v])=>[k,Math.round(v.score*100)]));
  const ag=L.categories['agentic-browsing'];const agf=ag?ag.auditRefs.filter(a=>L.audits[a.id].scoreDisplayMode!=='notApplicable').map(a=>a.id+':'+L.audits[a.id].score):[];
  const fails=Object.values(L.audits).filter(a=>a.score!==null&&a.score<0.9&&a.scoreDisplayMode!=='informative'&&a.scoreDisplayMode!=='notApplicable'&&a.scoreDisplayMode!=='manual').map(a=>a.id+'('+(a.displayValue||a.score)+')');
  const m=k=>L.audits[k]?.displayValue;
  out.push({u,ff,sc,lcp:m('largest-contentful-paint'),fcp:m('first-contentful-paint'),tbt:m('total-blocking-time'),cls:m('cumulative-layout-shift'),si:m('speed-index'),bytes:m('total-byte-weight'),agentic:agf.join(' '),fails});
  fs.writeFileSync(`lhr_${tag}_${u.replace(/\//g,'_')}_${ff}.json`,JSON.stringify(L));
  console.log(JSON.stringify(out.at(-1)));
}}
await chrome.kill();
