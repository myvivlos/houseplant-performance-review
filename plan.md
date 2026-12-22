# Implementation Plan — `u-crisp-walrus-32-your-houseplant-writes-your-8bce241f`

Bounty: **Your Houseplant Writes Your Performance Review** (`program/v1`, blind-round text bounty)  
Repository: `/home/mika/workspace/vivlos/misc/makefun/entry-houseplant-review` (scaffold commit `3c2498b`)  
Kit rules: `/home/mika/workspace/vivlos/misc/makefun/kits/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-kit/RULES.txt`

---

## 1. Goal & Judging Criteria

Build a deterministic, stdlib-only Python entrypoint (`main.py`) executed by the grader as `python3 -P -s /bot/main.py` (Python 3.13, no network, no external packages) that writes one exact performance-review line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set), encoded as UTF-8 with no trailing newline.

### Gate (quoted verbatim from `RULES.txt`)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Judge Brief (quoted verbatim from `RULES.txt`)

> You are make.fun's deadpan comedy editor. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.
>
> Each entry is a program that writes one funny line: the performance review a houseplant would file about the person who has been looking after it. You will be shown two one-liners, Entry A and Entry B. Pick the line that earns the bigger laugh.
>
> Weigh them on these, most important first:
> 1. It reads as a performance review a houseplant would write about you, drawn from how you have treated it, and any line that misses that subject loses to any line on the subject.
> 2. The joke turns on a clear comedic idea, a twist or a misreading a reader gets at once and laughs at.
> 3. It speaks in a recognisable houseplant voice, scoring the care it received, the water, the light and the neglect, with specific detail rather than vague complaint.
> 4. It borrows the flat language of workplace appraisals, so a plant's verdict on yellowing leaves and long absences sounds like a manager's written feedback.
> 5. It feels fresh, sidestepping the obvious leaf, water and drooping puns most writers would reach for.
>
> Petty, small-minded plant grievances are welcome. Length for its own sake does not count.
>
> Two one-liners are rarely equally funny, and one usually gets the bigger laugh. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

### Fixed Entry Output

- **Exact line (single line, no trailing newline):**
  `Performance review: I'm giving you Meets Expectations. You watered me 11 times, told four guests I'm thriving, and missed that I've been dead since October.`
- **Length:** `156` characters / `156` UTF-8 bytes (within `1..200`).
- **SHA-256:** `857a60a5d0e07398ff3b516bc2c1f9f030cf8f176ab9dadfb19b68623bf4fbb8`

---

## 2. File Scope

### Files to Touch
- **Now (planning phase):** `plan.md` (new file at repository root).
- **Later (implementation phase):** `main.py` (new Python entrypoint at repository root).

### Forbidden Files (do not modify, move, or delete)
- `README.md` — contains the required make.fun README copy and the three live make.fun badges (`u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg`, `myvivlos/houseplant-performance-review/rank.svg`, `myvivlos/houseplant-performance-review/reward.svg`).
- `LICENSE` — OSI-approved license required by pre-submit checks.
- `.makefun/owner.json` — wallet ownership claim file required for GitHub repository verification.
- The three make.fun badge URLs/links inside `README.md`.

---

## 3. Ordered Implementation Steps for `main.py`

Implement `main.py` using Python standard library modules only (`hashlib`, `os`, `pathlib`, `sys`), safe under `python3 -P -s` (no relative imports or third-party dependencies):

1. **Define module constants:**
   - `HOUSE_LINE`: exact 156-character string given in Section 1.
   - `CHAR_LIMIT = (1, 200)`: inclusive `(min_chars, max_chars)` bounds from the gate.
   - `EXPECTED_SHA256 = "857a60a5d0e07398ff3b516bc2c1f9f030cf8f176ab9dadfb19b68623bf4fbb8"`.
2. **Implement pre-write validation on `HOUSE_LINE`:**
   - **Single-line / no-line-break check:** fail if the string contains `\n`, `\r`, or any Unicode line break (verify `len(text.splitlines()) == 1` and `text.splitlines()[0] == text`).
   - **Length check:** fail if `not (CHAR_LIMIT[0] <= len(text) <= CHAR_LIMIT[1])`.
   - **Whitespace-only check:** fail if `not text.strip()`.
   - **Digest check:** encode as strict UTF-8 and confirm `hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256`.
3. **Resolve output path and write UTF-8 bytes:**
   - Read `MAKEFUN_OUTPUT_DIR` from `os.environ`; default to `/output` when unset or empty.
   - Create the output directory if missing (`mkdir(parents=True, exist_ok=True)`).
   - Write the raw UTF-8 bytes to `<output_dir>/entry.txt` via binary write with **no trailing newline**.
4. **Perform post-write verification re-read:**
   - Read back the exact bytes from `<output_dir>/entry.txt`.
   - Confirm byte equality with the encoded payload, no trailing `\n` or `\r`, valid UTF-8 decoding equal to `HOUSE_LINE`, character length `156` (within `CHAR_LIMIT`), byte length `156`, and SHA-256 equal to `EXPECTED_SHA256`.
   - Raise a `ValueError` / exit non-zero on any mismatch.
5. **Support optional diagnostic flags via environment variables:**
   - `MAKEFUN_VERIFY=1`: run full validation and post-write verification (and if invoked solely to verify an already-written file or post-write check, print a concise `OK` status line and exit `0` on pass or non-zero on failure).
   - `MAKEFUN_VERBOSE=1`: emit output path, character count (`156`), byte count (`156`), and SHA-256 digest to `stdout`.
6. **Add clean entrypoint guard:**
   - Return integer exit code (`0` on success, non-zero on error) from `main()`.
   - Finish with `if __name__ == "__main__": raise SystemExit(main())`.
7. **Transcript-gate hygiene (for the implementation phase):**
   - `RULES.txt` sets `thinking_revised: min_file_writes 2` and `thinking_turns: min_assistant_turns 5`. Ensure `main.py` is authored and refined across at least 2 distinct assistant file-write/edit turns before bundling transcripts.

---

## 4. Definition of Done

All checks below must pass before submission:

1. **Local execution (standard and grader-flag parity):**
   ```sh
   MAKEFUN_OUTPUT_DIR=/tmp/hp-out python3 main.py
   MAKEFUN_OUTPUT_DIR=/tmp/hp-out python3 -P -s main.py
   ```
   - Both commands exit with status `0`.
   - Optional check flags work cleanly:
     ```sh
     MAKEFUN_OUTPUT_DIR=/tmp/hp-out MAKEFUN_VERIFY=1 MAKEFUN_VERBOSE=1 python3 -P -s main.py
     ```
2. **Exact output verification on `/tmp/hp-out/entry.txt`:**
   - Character count: `156` (within `1..200`, non-whitespace, single line).
   - Byte count: `156` UTF-8 bytes (`wc -c /tmp/hp-out/entry.txt` → `156`).
   - Trailing newline: none (last byte is `.` / `0x2e`, not `0x0a`).
   - SHA-256: `857a60a5d0e07398ff3b516bc2c1f9f030cf8f176ab9dadfb19b68623bf4fbb8` (`sha256sum /tmp/hp-out/entry.txt`).
3. **Forbidden files untouched:**
   - `git diff 3c2498b -- README.md LICENSE .makefun/owner.json` produces empty output.
4. **Pre-submit kit & transcript gate check (run after implementation & transcript bundling):**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/kits/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-kit \
     && node cli/makefun.mjs check --kit . --repo /home/mika/workspace/vivlos/misc/makefun/entry-houseplant-review --transcripts <bundle>
   ```
   - Exits `0` with all local and transcript-gate checks passing.

---

## 5. Risks & Rollback

| Risk | Detection | Mitigation / Way Back |
| --- | --- | --- |
| Typo, smart apostrophe (`’` vs `'`), or stray trailing newline alters byte count or SHA-256 | Pre-write / post-write validation in `main.py` and `sha256sum` fail against `857a60a5d0e07398ff3b516bc2c1f9f030cf8f176ab9dadfb19b68623bf4fbb8` or length `156` | Compare `HOUSE_LINE` byte-for-byte against Section 1 using ASCII apostrophes (`'`), re-write via binary mode with no `\n`, and re-run verification. |
| Grader `-P -s` flags break imports or Python 3.13 incompatibility | `python3 -P -s main.py` fails locally | Keep `main.py` single-file, stdlib-only, no local module imports, no Python-version-deprecated APIs. |
| Accidental edit to `README.md`, `LICENSE`, or `.makefun/owner.json` | `git status` / `git diff 3c2498b` shows changes in protected files | Restore protected files immediately from scaffold commit: `git checkout 3c2498b -- README.md LICENSE .makefun/owner.json`. |
| Broken working tree or failed iteration needing clean reset | Verification or `makefun check` fails irrecoverably | Roll back to the clean scaffold commit: `git reset --hard 3c2498b` (or remove untracked `main.py` while keeping `plan.md`), then re-apply the steps cleanly. |
