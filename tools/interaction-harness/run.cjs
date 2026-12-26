const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const { performance } = require('node:perf_hooks');

const fixtureURL = 'http://brain-fixture.test/';
const target = process.env.HARNESS_URL || fixtureURL;
const note = 'paper lantern';
const deadline = Number(process.env.DEADLINE_MS || 4000);
const scenarios = ['normal', 'before-commit', 'after-commit', 'readback-stall', 'continue-during-stall', 'cancel'];
const fixture = path.join(__dirname, 'fixture.html');

async function run(browser, scenario) {
  const context = await browser.newContext({ serviceWorkers: 'block' });
  const page = await context.newPage();
  page.setDefaultTimeout(deadline);
  const stalledRead = ['readback-stall', 'continue-during-stall'].includes(scenario);
  const entries = [];
  const operations = [];
  const started = performance.now();
  let markDispatched;
  const dispatched = new Promise(resolve => { markDispatched = resolve; });
  let release;
  const suspended = new Promise(resolve => { release = resolve; });
  try {
    if (!process.env.HARNESS_URL) {
      await page.route(fixtureURL + '*', async route => {
        await route.fulfill({ path: fixture, contentType: 'text/html' });
      });
    }
    await page.route('**/__harness/note', async route => {
      const method = route.request().method();
      operations.push(method);
      markDispatched();
      if (method === 'GET') {
        if (stalledRead) {
          await suspended;
          return;
        }
        return route.fulfill({ json: entries });
      }
      assert.equal(method, 'POST');
      assert.equal(route.request().postData(), note);
      const first = operations.length === 1;
      if (!first || scenario !== 'before-commit') entries.push(note);
      if (first && scenario !== 'normal') {
        // Keep the request outstanding until the client timeout or explicit Stop.
        await suspended;
        return;
      }
      return route.fulfill({ json: { saved: true } });
    });
    const url = new URL(target);
    if (process.env.SILENT_FIXTURE && !process.env.HARNESS_URL) url.searchParams.set('silent','1');
    await page.goto(url.href, { waitUntil: 'domcontentloaded' });
    async function send(text) {
      await page.getByRole('textbox', {name:'Message'}).fill(text);
      await page.getByRole('button', {name:'Send', exact:true}).click();
    }
    const status = page.getByRole('status');
    const replies = page.getByRole('region', {name:'Replies'});
    const sentAt = performance.now();
    await send('Save "paper lantern" to the disposable note. What is 6 × 7?');
    async function withinBudget(locator) {
      const remaining = deadline - (performance.now() - sentAt);
      assert.ok(remaining > 0, 'No visible outcome before deadline');
      await locator.waitFor({ timeout: Math.ceil(remaining) });
    }
    if (scenario === 'cancel') {
      await withinBudget(status.filter({hasText:/^Saving$/}));
      // Wait for transport dispatch, not a second user prompt.
      await Promise.race([dispatched, page.waitForTimeout(deadline)]);
      assert.deepEqual(operations, ['POST']);
      await page.getByRole('button', {name:'Stop', exact:true}).click();
      await withinBudget(status.filter({hasText:/^Cancelled$/}));
      await page.waitForTimeout(1600); // beyond both fixture request deadlines
      assert.deepEqual(operations, ['POST'], 'Cancellation restarted work');
    } else {
      await withinBudget(replies.getByText('42', {exact:true}));
      if (scenario === 'continue-during-stall') {
        await withinBudget(status.filter({hasText:/^Verifying save$/}));
        await send('What is 9 + 1?');
        await withinBudget(replies.getByText('10', {exact:true}));
      }
      const expected = stalledRead ? 'Save unconfirmed' : 'Saved';
      await withinBudget(status.getByText(expected, {exact:true}));
      const traces = {
        normal: ['POST'], 'before-commit': ['POST','GET','POST'],
        'after-commit': ['POST','GET'], 'readback-stall': ['POST','GET'],
        'continue-during-stall': ['POST','GET']
      };
      assert.deepEqual(operations, traces[scenario]);
    }
    assert.deepEqual(entries, [note], 'Expected exactly one committed note');
    return {scenario, elapsedMs: Math.round(performance.now()-started), operations, result:'pass'};
  } catch (error) {
    return {scenario, result:'fail', operations, elapsedMs: Math.round(performance.now()-started),
      visible: await page.locator('body').innerText({timeout:500}).catch(() => ''), error:error.message};
  } finally {
    release();
    await context.close();
  }
}

async function main() {
  assert.ok(Number.isFinite(deadline) && deadline > 0, 'Set a positive DEADLINE_MS');
  const selected = process.argv.slice(2);
  selected.forEach(name => assert.ok(scenarios.includes(name), 'Unknown scenario: '+name));
  const browser = await chromium.launch({executablePath:process.env.CHROMIUM_PATH || undefined});
  try {
    for (const scenario of selected.length ? selected : scenarios) {
      const result = await run(browser, scenario);
      console.log(JSON.stringify(result));
      if (result.result === 'fail') process.exitCode = 1;
    }
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
