After compaction, re-read: /home/nejc/.claude/skills/agent-orchestration/SKILL.md, /home/nejc/.claude/skills/agent-orchestration/references/staged.md, /home/nejc/.claude/skills/model-dispatch/SKILL.md

# Verification audit of redplot

2026-12-31, commit `43b455c`. Measured against Ben Holmes' article [It's time to fix your agent's verification loop](https://x.com/BHolmesDev/status/2138010573598032078): keep tests lean, make checks fast, make verification robust.

## Outcome

All five recommendations are merged ([PR #18](https://github.com/nejcm/redplot/pull/18)) and released as v1.0.1. The weekly `seeds.yml` run was removed afterwards, by choice.

The longer seed search then found three library bugs, present at `43b455c`, all fixed in `core/`. The probes below stopped at seed 2007 and missed them.

- A custom target sized above every bubble gave an infinite tooltip ring.
- A target or box with a huge coordinate stayed selectable and produced infinite shapes.
- On a picture about a billion pixels wide, a heatmap cell could reach outside it.

Differences from the plan: the weekly run is its own workflow (`seeds.yml`) with 1,000 seeds, about 5 minutes here, and `.html()` adds about 11 s to the random test.

Added before the merge: a warning for targets left out as too far away, and one-sided box tests for the gap the review found.

## Verdict

The repo already does most of what the article asks. Tests and checks need no cleanup or speed work. The gaps are in verification: the page script's browser behaviour, live pictures in pull requests, and the release script.

The sections below are the audit as first written.

| Article's point | redplot today | Action |
| --- | --- | --- |
| Lean: remove weak tests | 364 tests, named by behaviour, no mocked third parties | None |
| Fast: speed up lint, tests, CI | Typecheck 3 s, tests 17 s, CI 95 s | None |
| Property and fuzz tests | `random_tests.blood`, 320 charts per run | Extend (3, 5) |
| Independent checks of behaviour | `check-maths.py`, `check-live.mjs`, gallery snapshots | None |
| QA agent that clicks the app and shows pictures | No browser test; live pictures are checked by hand | Add (1, 2) |
| Model checking (TLA+) | None | Not worth it |
| Proofs (Bend, Rattle) | None | Not applicable |

## Measurements

Local, 16 cores, Blood 0.0.27:

| Command | Time |
| --- | --- |
| `blood check` | 3.3 s |
| `blood test`, all 364, no verdict cache | 17 s |
| `blood test core/src/pie.blood` | 1.9 s |
| `blood test core/src/scene.blood` (291 tests) | 10 s |
| `snapshots.sh` | 15 s |
| `check-maths.py` | 4.4 s |

CI (run 52922007550): `checks` 95 s, of which tests 32 s and snapshots 24 s. `install-check` 84 s, in parallel.

## Probes

Run once in a scratch copy or against `gallery/`. None is committed.

| Probe | Result |
| --- | --- |
| The random-chart test over 2,000 more seeds (80,000 charts, 44 s, release) | Pass |
| 400 random charts through `.html()`; XML parse of the markup without its JSON | All parse |
| `redplot.js` against the library on 396 of those (183,744 answers) | No difference |
| 600 random live charts with pointer, key and resize input | Pass |
| Headless Chromium on the 70 gallery charts with tooltips: move, leave, click, outside press, arrows, Escape, reattach | Pass. A deliberately broken key handler was caught |
| Real text boxes in Chromium with Liberation Sans, DejaVu Sans and monospace | Nothing outside the picture, no overlaps |

## Recommendations, most valuable first

### 1. Test the page script in a real browser

`check-live.mjs` says it does not compare `start()`, about 65 lines in `core/src/html.blood` that handle pointer, keys, focus, screen-reader text and undoing hover changes. Only its `connectedCallback` is stubbed and checked.

- Change: a `scripts/check-dom.py` of about 60 lines, Python standard library plus headless Chromium, as in the probe.
- Cost: about 16 s locally. Chromium becomes a tool that contributors need. I have not checked that the CI runner image has it.

### 2. Show live picture changes on pull requests

`install-check.yml` runs `look.sh` and throws the pictures away. Without `--against` it compares nothing, so a changed live picture passes CI unless a unit test notices.

- Change: on pull requests, run `look.sh --against` the base commit, do not fail on a difference, and upload `build/look`.
- Cost: `look.sh` takes 37 s in CI and would roughly double. Needs a workflow change and a pinned upload action.

### 3. Cover `.html()` in the random-chart test

`wrong_with` checks the scene, hovering and SVG, but never calls `.html()`, which writes caller text into markup and JSON. One hand-written test covers hostile names.

- Change: call `.html()` on every tenth chart and add `</script><!--` to the random names.
- Cost: about 7 s more (estimated). On every chart it takes 63 s instead of 1 s.

### 4. Test the file edits of a release

`release.py test` covers versions and notes, not `edit()`, which rewrites five files by pattern. It first runs during a real release, so a reworded README line fails there, after the merge.

- Change: have `test` run `edit()` on a temporary copy of those files. About 10 lines, no workflow change.

### 5. Search new seeds every week

CI draws the same 8 seeds every time.

- Change: in a weekly run, `blood test core/src/random_tests.blood --release --seeds <new start>:2000`. To debug a failure, rerun its seed without `--release`.
- Cost: under a minute a week. Needs a workflow change.

## Not recommended

- **Pruning tests.** Exact pixels and SVG text are this library's documented output, not incidental details. The suite costs 17 s. I sampled test names and bodies rather than reading all 364.
- **Speed work, sharding, Oxlint or Biome.** Nothing is slow, and there is no JavaScript lint step to speed up.
- **A computer-use QA agent.** There is no app, account or staging server. Recommendations 1 and 2 cover the same need with repeatable checks.
- **TLA+.** No concurrent or distributed state. From reading `publish()`, resuming a half-done release looks sound; I did not model it.
- **Bend, Rattle, or Blood's `verify` package.** The first two are other languages. `verify` would be a new dependency, and built-in seeds are enough until a failure needs shrinking.

## Also noticed on this machine

- The clone had Blood 0.0.25, so every check failed. I ran `scripts/install-blood.sh` and `scripts/blood pkg fetch`.
- Clang 23.1.5 makes Blood warn of a known miscompile in optimized builds, which `snapshots.sh`, `check-maths.py` and `bench.sh` use. Its advice is Clang 23.1.8 or newer. No check showed a wrong result.

## Not checked

Touch input, Tab focus, the docs site in a browser, and random charts with adaptive dark mode or over 2,000 values in the script comparison.
