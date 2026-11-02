# Task W130 — The bundle parse blocks other requests while it runs

**Touches:** `core/app/preparing.py`, `core/app/capture_view.py`

## Measured

On 1.22, the first `/capture?version=1.22&handler=ActorEvents_713._customEvent_InsideCavernStuff`
answered in **7.16 s** during a cold crawl; with the bundle loaded the same
page answers in **0.1 s**. `capture_view.loaded` parses the 25,160,946-byte
bundle in a background thread (24.1 s measured in-process), and the request
thread waits behind it for the interpreter: `preparing.ready` itself answers
"Preparing" after 0.5 s, but the response is not written until the parse
yields.

## What to build

The bundle parse does not hold the interpreter against requests: parsed in a
child process, or yielding often enough that a request during it answers in
under 2 s. Measured by the cold crawl over the real archive.
