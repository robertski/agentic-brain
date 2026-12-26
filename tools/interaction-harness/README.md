# Human interaction harness

Run a synthetic save-and-question conversation in Chromium. Playwright types into the composer, clicks Send, observes replies and save status, and clicks Stop only in the cancellation case. The in-memory transport records committed entries independently of what the chat displays. Each scenario gets an isolated browser context and disposable note.

## Run

For offline tests, use Node 20.3 or newer in this directory. Run `node --test test-fixture.cjs` without installing packages. It runs the fixture script against simulated page elements and storage. It checks duplicate submissions, bad acknowledgements and a manual restart after cancellation. It cannot test browser rendering or a provider's actual save process.

For the separate Chromium suite, run these commands in this directory.

```sh
npm install
npx playwright install chromium
npm test
npm test -- readback-stall
```

Each line of stdout is a JSON result. A failure exits nonzero and includes elapsed time, the operation sequence and visible page text. The default interaction deadline is four seconds; the fixture uses accelerated 700 ms request timeouts. Override with DEADLINE_MS or point CHROMIUM_PATH at an installed Chromium executable.

| Scenario | Human action and expected result |
| --- | --- |
| normal | Send one message. See the independent answer and confirmed save. |
| before-commit | First write is lost. Verify absence, retry, commit once. |
| after-commit | Write commits but its acknowledgement never arrives. Verify presence and avoid a second write. |
| readback-stall | Send once and wait silently. See the answer and an unconfirmed-save status by the deadline despite a stalled read. |
| continue-during-stall | Ask a second question during verification. See its answer and the unresolved save status. |
| cancel | Press Stop during a pending write. See cancellation and no further requests during the observation window. The write already committed. |

**Negative control.** Run `SILENT_FIXTURE=1 node run.cjs readback-stall`. A deliberately broken fixture stays on Saving and never answers. Expect a failed result and exit code 1. This verifies that silence alone can fail the harness without a follow-up prompt.

## Testing an implementation

The bundled fixture is a reference client with scripted replies. Passing it validates the harness, not a hosted provider. For an instrumented disposable staging client, set HARNESS_URL to its chat page. It must expose a textbox named Message, buttons named Send and Stop, a status region and a region named Replies. The current assertions expect exact arithmetic replies and the fixture's English status labels; adapt locators and assertions to the actual UI. The staging adapter must route synthetic note writes and reads through same-origin /__harness/note (POST plain note text, GET a JSON array). The harness intercepts that route in the browser. Server-side Drive calls require a staging backend adapter for equivalent fault injection. Use only disposable staging data. No provider account or live Drive document is needed for fixture mode.

Cancellation is observed for 1.6 seconds after Stop in fixture mode. Adjust this window for a staging client's retry policy. Timing in this suite is a test budget, not a measured production timeout.
