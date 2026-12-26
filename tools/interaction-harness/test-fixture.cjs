// Exercise the fixture's real handlers with synthetic DOM events and in-memory storage.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const vm = require('node:vm');
const { setTimeout: delay } = require('node:timers/promises');
const html = readFileSync(join(__dirname, 'fixture.html'), 'utf8');
const script = html.match(/<script>([\s\S]+?)<\/script>/)[1];
const note = 'paper lantern';

function fixture(sequence) {
  const replies = [], operations = [], entries = [];
  const form = {}, input = {}, stop = {disabled: true}, status = {};
  const section = {append: element => replies.push(element.textContent)};
  const elements = {form, input, '#stop': stop, '[role=status]': status, section};
  const document = {querySelector: key => elements[key], createElement: () => ({})};
  async function fetch(url, {method, body, signal}) {
    operations.push(method);
    const outcome = sequence.shift();
    if (method === 'POST' && ['ok', 'lost-ack'].includes(outcome)) entries.push(body);
    if (['lost-ack', 'stall'].includes(outcome)) {
      return new Promise((_, reject) => signal.addEventListener('abort', () => reject(signal.reason)));
    }
    return {ok: true, json: async () => outcome === 'duplicate' ? [note, note] : outcome === 'invalid' ? {} :
      method === 'GET' ? entries.slice() : {saved: true}};
  }
  vm.runInNewContext(script, {document, fetch, AbortController, AbortSignal,
    URLSearchParams, location: {search: ''}});
  function send(prompt = note) {
    input.value = prompt;
    form.onsubmit({preventDefault() {}});
  }
  async function waitFor(text) {
    const end = Date.now() + 3500;
    while (status.textContent !== text && Date.now() < end) await delay(10);
    assert.equal(status.textContent, text);
  }
  return {entries, operations, replies, stop, send, waitFor};
}

for (const [name, outcomes, expected, trace] of [
  ['normal', ['ok'], 'Saved', ['POST']],
  ['lost before commit', ['stall', 'ok', 'ok'], 'Saved', ['POST','GET','POST']],
  ['lost acknowledgement', ['lost-ack', 'ok'], 'Saved', ['POST','GET']],
  ['read stalled', ['lost-ack', 'stall'], 'Save unconfirmed', ['POST','GET']],
  ['invalid read', ['lost-ack', 'invalid'], 'Save unconfirmed', ['POST','GET']],
  ['duplicate read', ['lost-ack', 'duplicate'], 'Save unconfirmed', ['POST','GET']],
  ['invalid acknowledgement', ['invalid','ok','ok'], 'Saved', ['POST','GET','POST']]
]) {
  test(name, async () => {
    const f = fixture(outcomes);
    f.send();
    assert.deepEqual(f.replies, ['42']);
    await f.waitFor(expected);
    assert.deepEqual(f.operations, trace);
    assert.deepEqual(f.entries, [note]);
    assert.equal(f.stop.disabled, true);
  });
}

test('second question and duplicate save while verifying', async () => {
  const f = fixture(['lost-ack', 'stall', 'ok']);
  f.send();
  await f.waitFor('Verifying save');
  f.send('9 + 1');
  assert.deepEqual(f.replies, ['42','10']);
  f.send();
  await f.waitFor('Save unconfirmed');
  assert.deepEqual(f.operations, ['POST','GET']);
  f.send();
  await f.waitFor('Saved');
  assert.deepEqual(f.operations, ['POST','GET','GET']);
  assert.deepEqual(f.entries, [note]);
});

test('stop after commit, then manually resume', async () => {
  const f = fixture(['lost-ack', 'ok']);
  f.send();
  f.stop.onclick();
  await f.waitFor('Cancelled');
  await delay(800);
  assert.deepEqual(f.operations, ['POST']);
  f.send();
  await f.waitFor('Saved');
  assert.deepEqual(f.operations, ['POST','GET']);
  assert.deepEqual(f.entries, [note]);
});
