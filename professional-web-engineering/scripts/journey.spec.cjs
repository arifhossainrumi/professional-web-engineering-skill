// Copy into a scratch Playwright project. No external application required.
const { test, expect } = require('@playwright/test');
const axe = require('axe-core');
const fault = process.env.PWE_FAULT;
const mode = process.env.PWE_MODE || 'standard';
if (!['standard','dark','forced','rtl','bangla','large'].includes(mode)) throw Error('Unknown PWE_MODE');
const heading = {rtl:'التوصيل',bangla:'বিজ্ঞপ্তি পাওয়ার সময়সূচি'}[mode] || 'Delivery';
test.use({ viewport: { width: 390, height: 844 }, locale: 'en-US',
  colorScheme: mode==='dark'?'dark':'light', forcedColors:mode==='forced'?'active':'none',
  timezoneId: 'UTC', reducedMotion: 'reduce', serviceWorkers: 'block' });

test('keyboard edit survives a rejected save and reload', async ({ page }) => {
  const url = 'http://127.0.0.1:3000/preferences';
  let stored = 'Daily', attempts = 0, unblock;
  const pending = new Promise(resolve => { unblock = resolve; });
  await page.route('**/*', async route => {
    const req = route.request();
    if (req.url() === url && req.method() === 'GET') {
      return route.fulfill({contentType:'text/html', body:`<!doctype html>
<html lang="en" dir="${mode==='rtl'?'rtl':'ltr'}"><head><title>Delivery preferences</title>
<style>main{font:${mode==='large'?36:18}px system-ui;overflow-wrap:anywhere;padding:16px;color:#142c3b;background:white}
button,select{font:inherit;min-height:44px}button{margin-left:${fault==='layout'?44:8}px}
@media(prefers-color-scheme:dark){main{color:white;background:#162431;color-scheme:dark}}</style></head>
<body><main><h1 lang="${mode==='rtl'?'ar':mode==='bangla'?'bn':'en'}">${heading}</h1><label for="period">Digest</label>
<select id="period"><option>Daily</option><option>Weekly</option></select>
<button ${fault==='label'?'aria-label=" "':''}>${fault==='label'?'':'Save'}</button>
<p role="status"></p></main><script>
const field=document.querySelector('select'), button=document.querySelector('button');
field.value='${stored}';
button.onclick=async()=>{
  if(button.getAttribute('aria-disabled')==='true')return;
  button.setAttribute('aria-disabled','true');
  document.querySelector('p').textContent='Saving';
  const response=await fetch('/save',{method:'POST',body:field.value});
  button.removeAttribute('aria-disabled');
  if (!response.ok && ${fault==='focus'}) field.focus();
  if (!response.ok && ${fault==='error-label'}) field.removeAttribute('id');
  document.querySelector('p').textContent=response.ok?'Saved':'Try again';
};
</script></body></html>`});
    }
    if (req.url() === 'http://127.0.0.1:3000/save' && req.method()==='POST') {
      if (++attempts === 1) {
        await pending;
        return route.fulfill({status:503,body:''});
      }
      stored = req.postData();
      return route.fulfill({status:200,body:''});
    }
    return route.abort();
  });
  await page.goto(url);
  await page.addScriptTag({content:axe.source});
  async function checkState(state) {
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
    const result = await page.evaluate(async () => {
      const { violations, incomplete } = await window.axe.run();
      return { violations: violations.map(v=>v.id), manual: incomplete.map(v=>v.id) };
    });
    console.log(state, 'Manual review', result.manual);
    expect(result.violations).toEqual([]);
    if (process.env.PWE_VISUAL==='1') {
      const prefix=mode==='standard'?'digest':'digest-'+mode;
      const file=state==='initial'?prefix+'.png':prefix+'-'+state+'.png';
      await expect(page.getByRole('main')).toHaveScreenshot(file,{maxDiffPixels:0});
    }
  }
  const field = page.getByRole('combobox',{name:'Digest'});
  const save = page.getByRole('button',{name:'Save'});
  await checkState('initial');
  await field.focus();
  await field.press('End');
  await expect(field).toHaveValue('Weekly');
  await field.press('Tab');
  await expect(save).toBeFocused();
  const status = page.getByRole('status');
  await page.keyboard.press('Enter');
  try {
    await expect(status).toHaveText('Saving');
    await expect(save).toBeDisabled();
    await expect(save).toBeFocused();
    await checkState('pending');
  } finally { unblock(); }
  await expect(status).toHaveText('Try again');
  await expect(save).toBeEnabled();
  await expect(save).toBeFocused();
  await checkState('error');
  await expect(field).toHaveValue('Weekly');
  expect(stored).toBe('Daily');
  await page.keyboard.press('Enter');
  await expect(status).toHaveText('Saved');
  await expect(save).toBeFocused();
  await checkState('success');
  await page.reload();
  await page.addScriptTag({content:axe.source});
  await expect(field).toHaveValue('Weekly');
  await checkState('restored');
  expect(attempts).toBe(2);
});
