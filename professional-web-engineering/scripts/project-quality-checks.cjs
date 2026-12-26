#!/usr/bin/env node
// Initial Chromium checks on a trusted, synthetic local development page.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const { createRequire } = require('node:module');
const local = createRequire(path.resolve('package.json'));
const views = [[320,640],[390,844],[768,1024],[1440,900],[390,844,'reduce']];
function inspect(document) {
  const root = document.documentElement;
  return {
    overflowPx:Math.max(0,root.scrollWidth-root.clientWidth),
    missingLanguage:!root.lang.trim(), missingTitle:!document.title.trim(),
    missingAlt:document.querySelectorAll('img:not([alt])').length,
    brokenImages:[...document.images].filter(i=>i.complete && !i.naturalWidth).length,
    fontsPending:document.fonts.status!=='loaded',
  };
}
function findings(checks) { return Object.keys(checks).filter(k=>Boolean(checks[k])); }
function selfTest() {
  const assert = require('node:assert/strict');
  const page={documentElement:{lang:'bn',scrollWidth:320,clientWidth:320}, title:'Schedule',
    querySelectorAll:()=>[], images:[], fonts:{status:'loaded'}};
  assert.deepEqual(findings(inspect(page)),[]);
  page.documentElement.scrollWidth=400;
  page.querySelectorAll=()=>[{}];
  page.images=[{complete:true,naturalWidth:0},{complete:false,naturalWidth:0}];
  assert.equal(inspect(page).brokenImages,1);
  assert.equal(inspect(page).overflowPx,80);
  assert.deepEqual(findings(inspect(page)),['overflowPx','missingAlt','brokenImages']);
  assert.deepEqual(findings({errors:1,badResponses:0,blocked:1}),['errors','blocked']);
  console.log('PASS synthetic DOM and reporting cases');
}
async function main() {
  if (process.argv.length===3 && process.argv[2]==='--self-test') return selfTest();
  const [input, out] = process.argv.slice(2);
  if (!out || !input || process.argv.length !== 4)
    throw Error('Expected loopback URL and new report directory');
  const url = new URL(input);
  if (!['127.0.0.1','localhost','[::1]'].includes(url.hostname) ||
      !['http:','https:'].includes(url.protocol) || url.username || url.password)
    throw Error('Use trusted loopback HTTP(S) without credentials');
  let pw;
  for (const dep of ['playwright','@playwright/test']) {
    try { pw = local(dep); break; } catch (e) { if (e.code !== 'MODULE_NOT_FOUND') throw e; }
  }
  if (!pw) throw Error('Playwright unavailable in project');
  fs.mkdirSync(out, {recursive:false, mode:0o700});
  const browser = await pw.chromium.launch({executablePath: process.env.PWE_CHROMIUM || undefined});
  console.log('Chromium',browser.version(),'default path',pw.chromium.executablePath(),
    process.env.PWE_CHROMIUM ? 'override active' : 'bundled');
  const results = [];
  try {
    for (const [width,height,reducedMotion='no-preference'] of views) {
      const context = await browser.newContext({viewport:{width,height}, reducedMotion,
        locale:'en-US',timezoneId:'UTC',serviceWorkers:'block',acceptDownloads:false});
      try {
        const page = await context.newPage();
        const counts = {blocked:0, errors:0, badResponses:0, failedRequests:0,
          consoleErrors:0, sockets:0};
        const failures = [];
        const failed = new WeakSet();
        function record(kind, type, status) {
          counts[kind]++;
          // Avoid URLs, console strings and exception text in saved diagnostics.
          if (failures.length < 30) failures.push({kind,type,status});
        }
        function failedRequest(req) {
          if (failed.has(req)) return;
          failed.add(req);
          record('failedRequests',req.resourceType());
        }
        await context.routeWebSocket(/.*/, socket => {
          record('sockets','websocket');
          return socket.close();
        });
        let next;
        // Never pass an HTTP redirect to Chromium. Inspect each Location before fetching.
        await context.route('**/*', async route => {
          const req = route.request(), type = req.resourceType();
          let target = new URL(req.url());
          try {
            for (let hop=0; hop<=10; hop++) {
              if (target.origin !== url.origin || target.username || target.password ||
                  !['GET','HEAD'].includes(req.method())) break;
              if (hop && req.isNavigationRequest() && req.frame()===page.mainFrame()) {
                next = target;
                return await route.fulfill({status:200,contentType:'text/html',body:'<!doctype html>'});
              }
              const res = await route.fetch({url:target.href,maxRedirects:0,timeout:10000});
              try {
                if (![301,302,303,307,308].includes(res.status()))
                  return await route.fulfill({response:res});
                const location = res.headers().location;
                if (!location) break;
                target = new URL(location,target);
              } finally { await res.dispose(); }
            }
            record('blocked',type);
          } catch {
            failedRequest(req);
          }
          await route.abort().catch(()=>{});
        });
        page.on('pageerror',()=>record('errors','exception'));
        page.on('console',m=>{ if (m.type()==='error') record('consoleErrors','console'); });
        page.on('requestfailed',failedRequest);
        page.on('response',r=>{
          if (r.status()>=400) record('badResponses',r.request().resourceType(),r.status());
        });
        page.setDefaultTimeout(15000);
        next = url;
        for (let hop=0; next; hop++) {
          if (hop>10) throw Error('Too many redirects');
          const dest=next;
          next=null;
          const response = await page.goto(dest.href,{waitUntil:'load'});
          if (!response || new URL(page.url()).origin !== url.origin) throw Error('Unexpected navigation');
        }
        const fontsReady = await page.evaluate(()=>Promise.race([document.fonts.ready.then(()=>true),
          new Promise(resolve=>setTimeout(()=>resolve(false),3000))]));
        const screenshot = width+'-'+reducedMotion+'.png';
        await page.screenshot({path:path.join(out,screenshot),fullPage:true,animations:'disabled',timeout:15000});
        const stats = await page.evaluate(inspect, await page.evaluateHandle(()=>document));
        const checks={...stats,...counts,fontsTimedOut:!fontsReady};
        results.push({width,height,reducedMotion,screenshot,checks,failures:failures.slice(),
          findings:findings(checks)});
      } finally { await context.close(); }
    }
  } finally { await browser.close(); }
  fs.writeFileSync(path.join(out,'report.json'),JSON.stringify(results,null,2)+'\n',{flag:'wx'});
  for (const r of results) console.log(r.screenshot,r.findings.join(', ')||'sample clear');
  if (results.some(r=>r.checks.fontsTimedOut)) process.exitCode=2;
  else if (results.some(r=>r.findings.length)) process.exitCode=1;
}
main().catch(e=>{console.error('NOT COMPLETE:',e.message.split('\n')[0].replace(/https?:\/\/\S+/g,'[URL]'));process.exitCode=2;});
