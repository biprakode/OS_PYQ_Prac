# PYQ Revision Playbook (subject-agnostic)

A deterministic, resumable method for turning a pile of previous-year question papers (PYQs) into a complete set of exam-grade reference answers, chapter by chapter, with nothing missed. It was developed on an Operating Systems course (244 question parts, 7 papers, four chapter waves plus one single-paper exam script) and is written so it can be re-used unchanged for Computer Networks, Computer Graphics, DBMS, Compilers, or any course that has (a) past papers, (b) a prescribed textbook, and (c) lecture slides.

There are two modes (section 0b). Mode A builds a cited study bank from many old papers. Mode B turns one newly arrived paper into a single exam-voice answer file. Both share the same intake, tracker, numerics and figure rules.

How to use this file: give it to Claude at the start of a new course and say "follow PYQ_REVISION_PLAYBOOK.md for {COURSE}". Fill the five variables in section 0, then run the phases in order. Everything is saved to disk at every step so a long session can be compacted or resumed without losing state.

---

## 0. Variables to fill in once per course

| Variable | Meaning | Example (the OS run) |
|---|---|---|
| `{COURSE}` | Course name and code | Operating Systems, CSE/T/313A |
| `{BOOK}` | The prescribed textbook, as a text file in the project | Silberschatz, Operating System Concepts, 10th ed. (`book.txt`) |
| `{PAPERS}` | Years of papers available, with the PDFs | 2019, 2021, 2022, 2023, 2024, 2025 |
| `{DECKS}` | Chapter slide decks (PDF) | `ch2-sys_calls.pdf` ... `ch12-file_system.pdf` |
| `{ROOT}` | Workspace folder and the user's device folder it mirrors | `/home/claude/{course}_revision` and `<device folder>/{COURSE}_PYQ_Recap` |

Also record in `WORKFLOW.md` (section 3) the user's own standing rules, in their own words. Those override anything in this playbook.

---

## 0b. Two modes

| | Mode A: study bank (waves) | Mode B: new paper (exam script) |
|---|---|---|
| Input | Several old papers, solved chapter by chapter | One paper that just arrived |
| Output | One answer file per chapter per wave | One file `answers/<year>.md`, paper order, no chapter split |
| Voice | Reference answers that name book sections and slides | Exactly what the student would write in the exam, with no mention of book, chapter, section or slide |
| Clusters | Decide which wave a question belongs to | Used only for the tracker and for planning; never visible in the answers |
| Parallelism | Subagents per chapter when the user authorises it | Written in one voice by one writer, no fan-out |

Mode B rules are in section 7b and the style rules in section 8.9.

---

## 1. Principles (why the method looks the way it does)

1. **Disk is the memory.** Chat context is lost on compaction. Every rule, list, status and result lives in a file. The first action of any resumed session is to read `WORKFLOW.md` and `progress.md`.
2. **Nothing may be missed.** The question list is a table with unique IDs. A generated tracker counts what is solved against what exists. Chapters are filled from that table, never from memory of what "seems left".
3. **Atomic questions.** A printed question with parts (a), (b), (i), (ii) is split into one ID per part so each part gets a complete answer and a tick.
4. **Every ID gets a complete exam-grade answer.** The question is written in full, then the full answer. Repeated questions are answered in full again (section 8.5). Never write "already answered" or "see Q...".
5. **Answer what the papers ask, not the whole syllabus.** If no paper has ever asked a topic, do not spend effort on it. The papers are the specification.
6. **Numbers are computed, not reasoned.** Any calculation is written as code, run, and its output saved. The answer quotes the code's result.
7. **Theory comes from the book, not from memory.** Look it up in `{BOOK}`, cite section and figure numbers, and say plainly when something is not in the book.
8. **Pictures only when they teach.** Embed a slide figure only when the figure itself is the explanation. Never embed text slides.
9. **Flag, do not silently fix.** Printed typos and inconsistent data are shown with the primary reading and the alternative reading.
10. **Waves.** Work in waves of related chapters. After each wave: tracker updated, files pushed to the user's device, progress drawn in chat.
11. **Exam voice wins for anything the student will revise from.** Fluent academic prose, no meta commentary, no references to where the material came from. Study aids (citations, slide pointers, flags) belong in separate notes, never inside an answer.
12. **A new paper is the same as an old one.** It joins the same ID table and the same tracker, so totals always cover every paper seen so far.

---

## 2. Folder layout (deterministic)

```
{ROOT}/
  WORKFLOW.md            standing rules + wave log (read first when resuming)
  README.md              what each folder is
  progress.md            GENERATED tracker (never edit by hand)
  pdfs/                  original exam PDFs
  pages/                 each exam page rasterised to JPEG   (<year>-<n>.jpg)
  ocr/                   raw OCR outputs (model transcriptions + tesseract baseline)
  text/                  PDF text layers where a paper has one (<year>.textlayer.txt)
  pyqs/                  FINAL verbatim papers (<year>.md) + MANIFEST.sha256
  pyqs_all.md            all papers concatenated
  book.txt               the textbook as text (grep source)
  slides/                chapter decks used for figures
  images/                cropped figures, named <deck>_pNN.png
  answers/               wave<N>_ch<X>_<name>.md (Mode A) and <year>.md (Mode B)   (the deliverables)
  excalidraw/            .excalidraw sources (src/) and the render tool for hand-drawn diagrams
  CHAPTER_MAP.md         book chapter, slide deck, PYQ tag, answer file; slides_index.md lists slide titles
  scripts/               build_progress.py, status.txt, verification code, table fillers
  *_output.txt           saved output of each verification script
```

A mirror copy under the outputs folder is used to push to the user's device; the device folder has the same layout.

---

## 3. Phase 0: set up and save the rules first

1. Create `{ROOT}` and the folders above.
2. Write `WORKFLOW.md` before anything else. Sections: where things live; chapter/slide numbering map; standing answer rules (the user's words in quotes); per-wave procedure; wave log; tool and environment gotchas.
3. Update it whenever the user gives a new rule ("sort newest first", "only graphical images", "do not study X"). A new rule is saved to disk immediately and applied from then on.
4. Confirm where the user wants the files (a device folder). Request folder access once, up front.

---

## 4. Phase 1: capture every paper verbatim (OCR with parallel subagents)

Goal: `pyqs/<year>.md` for each paper, exactly as printed, trustworthy enough to answer from.

1. Save the PDFs in `pdfs/`. Rasterise every page to `pages/<year>-<n>.jpg` (e.g. `pdftoppm -jpeg -r 130`).
2. Check for a text layer (`pdftotext -layout`). If the PDF has one (typed papers), use it as the primary source and save it in `text/`. Scanned papers have none.
3. For scanned papers, run two independent transcriptions:
   - A **tesseract** baseline (`ocr/<year>.tesseract.txt`), cheap and literal.
   - **Parallel Haiku subagents**, one per paper (or one per few pages), told to transcribe the page images verbatim, keep question numbering and marks, mark illegible words as `[illegible]`, and write to `ocr/<year>.haiku.md`. Spawn them in a single message so they run concurrently. (Only spawn subagents when the user has asked for it; the user did ask for this step.)
4. **Reconcile**: for each paper compare the two transcriptions, then open the page images and correct against what is actually printed. Fix numbers (page-reference strings, matrices, sizes, probabilities) with the most care: one wrong digit changes the answer. The final text goes to `pyqs/<year>.md`, with `===== PAGE n =====` separators.
5. Write `pyqs/MANIFEST.sha256` (checksums of the source PDFs) and concatenate everything into `pyqs_all.md`.
6. Note in `README.md` which papers came from a text layer and which from corrected OCR.

Checks before moving on: every paper's first and last question number is present; marks totals match the paper header; each multi-part question has all its parts.

---

## 5. Phase 2: build the deterministic question table and cluster by chapter

1. Read all papers and split into atomic parts. ID format: `<year>-Q<number><part>` (e.g. `2024-Q5B`, `2023-Q1C-ii`). Keep the paper's own labels so the user can find a question by sight. Record a short description and the marks printed.
2. Map each question to exactly one chapter using the textbook's chapter numbering. The slide decks usually use another edition's numbering, so write the map in `WORKFLOW.md` once (e.g. deck `ch6-scheduling` = book Ch 5). Questions that span chapters go to the chapter that decides the main content. Questions that fit no chapter go to an "Other / case study" tag.
3. Put the table in `scripts/build_progress.py` as a Python list `Q = [(id, description, marks, chapter), ...]`. Statuses live in `scripts/status.txt` as lines `ID answers/<file>.md`. The script writes `progress.md` and **asserts**:
   - IDs are unique;
   - every status line refers to an existing ID;
   - per-chapter counts and totals are printed so they can be checked against the papers.
4. Count check: the number of IDs per paper must equal the number of parts you counted by eye on the printed paper. Fix the table until they agree. This is the "do not miss any" guarantee.

Template for the generator (trim or extend as needed):

```python
#!/usr/bin/env python3
import collections, pathlib
CH_NAME = {"C1": "Ch1 Introduction", "C2": "Ch2 ..."}          # book numbering
ORDER   = ["C1", "C2"]                                          # display order
WAVES   = {1: {"C1", "C2"}, 2: {"C3"}}                          # chapters per wave
Q = [  # (id, short description, marks, chapter)
 ("2025-Q1a", "…", "5", "C1"),
]
root = pathlib.Path(__file__).resolve().parent
STATUS = dict(l.split(None, 1) for l in (root/"status.txt").read_text().splitlines() if l.strip())
ids = [q[0] for q in Q]
assert len(ids) == len(set(ids)), "duplicate IDs"
assert not set(STATUS) - set(ids), "status refers to unknown IDs"
by_ch = collections.defaultdict(list)
for q in Q: by_ch[q[3]].append(q)
out = [f"# Progress\n\n**Solved: {len(STATUS)} / {len(Q)}**\n", "| Chapter | Wave | Questions | Solved |", "|---|---|---|---|"]
for c in ORDER:
    w = next((n for n, s in WAVES.items() if c in s), "-")
    out.append(f"| {CH_NAME[c]} | W{w} | {len(by_ch[c])} | {sum(q[0] in STATUS for q in by_ch[c])} |")
for c in ORDER:
    out += [f"\n## {CH_NAME[c]}", "| Done | ID | Question | Marks | Answer in |", "|---|---|---|---|---|"]
    out += [f"| {'[x]' if q[0] in STATUS else '[ ]'} | {q[0]} | {q[1]} | {q[2]} | {STATUS.get(q[0], '')} |" for q in by_ch[c]]
(root.parent/"progress.md").write_text("\n".join(out))
print(len(Q), "questions,", len(STATUS), "solved")
```

### 5b. Intake of one new paper (used by Mode B and by any later paper)

1. Save the PDF as `pdfs/<year>.pdf`, render pages to `pages/<year>-<n>.png`, and run `pdftotext -layout`. Typed papers have a clean text layer. Open the page images anyway, because plain-text extraction silently loses superscripts (for example 2^30 read as 230) and subscripts.
2. Write `pyqs/<year>.md` with a header that holds the choice structure of the paper (compulsory parts, OR pairs, any-n groups), an inventory table of every atomic ID with marks, chapter cluster and a short topic, and then the verbatim text. Add its checksum to `pyqs/MANIFEST.sha256`.
3. Add every ID to `Q` in `scripts/build_progress.py` with its chapter tag, add the year to the per-paper line, rebuild, and check that the printed count equals the number of parts counted by eye.
4. Note topics that no earlier paper asked. They are new to the bank and deserve extra care.

---

## 6. Phase 3: plan the waves

1. Group neighbouring chapters into waves of roughly 30 to 60 atomic questions. Ask the user which chapters go in the next wave, or take the order of their syllabus.
2. Keep a `Next wave` and `Remaining tags` line in `WORKFLOW.md` so a resumed session knows what is left.
3. Order of work inside a wave: chapter by chapter, and **within each chapter newest paper first**, then by question order inside that paper.

---

## 7. Phase 4: the per-wave procedure (run this for every wave)

1. **Re-read** `WORKFLOW.md` and `progress.md`. Create the task list (one task per major step; last task is "check the work").
2. **List the wave's unfinished IDs** from the tracker, newest year first. Read the full text of each from `pyqs/<year>.md`; if a number looks doubtful, check the scan in `pages/`.
3. **Classify each ID**: numerical (needs code), theory (needs book text), diagram (needs a figure drawn or fetched), or mixed.
4. **Numericals first**: write `scripts/wave<N>_verify.py`, run it, save output to `wave<N>_verify_output.txt` (section 9).
5. **Theory**: find the passage in `{BOOK}` (section 10) and write the answer from it.
6. **Figures**: fetch the slide deck for the chapter, find graphical slides, crop them (section 11).
7. **Write** one answer file per chapter (section 8).
8. **Tick**: add the IDs to `scripts/status.txt` (every `### <ID>` heading in the answer file must have a status line), rebuild `progress.md`.
9. **Check**: re-open each answer file; confirm every heading ID is in the tracker, every image link resolves, every code-derived number matches the saved output, every placeholder is filled.
10. **Push** to the device (section 12) and verify the listing.
11. **Draw progress** in chat: a compact SVG with per-chapter solved vs total, colour-coded by wave, and the overall percentage (section 13).
11b. **Fan-out (only when the user explicitly authorises subagents).** Write one shared brief file (`WAVE<N>_BRIEF.md`) with the rules, deliverables, numericals-by-code, figure policy and self-check, then spawn one subagent per chapter, each with its IDs, book line range and slide deck. Subagents write only their own answer file, scripts and images and never touch `status.txt`, `progress.md`, `README.md` or `WORKFLOW.md`. The coordinator then checks the heading count, image links, banned phrases, and recomputes the headline numbers independently before ticking anything.
12. **Close the wave**: update the wave log in `WORKFLOW.md`, `README.md`, and say in two or three sentences what came out and what is next. Flag anything inconsistent that was found in the papers.

---

## 7b. Mode B: the single-paper exam script

Use this when the user hands over one new paper and asks for one big file.

1. **Intake** as in section 5b. Cluster every ID by chapter for the tracker and for planning only.
2. **Answer everything**, including both sides of OR pairs and every part of any-n groups, because the student does not know yet which ones to attempt. Mark the choice structure in the file header in one short line.
3. **Order** of the file follows the paper: question 1 to the last, parts in printed order. Headings are the tracker IDs.
4. **Numericals first** with `scripts/<year>_verify.py` and its saved output. Reuse the earlier simulators (scheduling, page replacement, disk scheduling, allocation, semaphores). If the question leaves a convention open (preemptive or not, scan direction, tie break), solve both ways in code, write the main reading as the answer with one sentence stating the assumption, and add the other result in one further sentence.
5. **Theory** is checked privately against the book and slides so it is correct, but the answer never says so. Where the book is silent the answer is written from standard knowledge in the same voice.
6. **Figures** appear where the exam answer would contain a drawing: a Gantt chart, a memory map, an address layout, a block diagram, an inode. Reuse a graphical crop from `images/` or draw with Excalidraw (section 11). Each figure appears once.
7. **One writer.** The whole file is written in one pass by one writer so the voice is uniform.
8. **Notes outside the answers.** Printed ambiguities, assumptions that mattered and things new to the bank go in a short `## Notes for revision` section at the very end of the file, after all answers.
9. **Checks** with `scripts/check_exam_voice.py <file>`: heading count equals the number of IDs, images resolve, no banned phrases, punctuation density within limits, every code-derived number matches the saved output.
10. **Tick, push, draw progress** as in section 7 steps 8 to 12.

---

## 8. Answer files: format and rules

### 8.1 File naming
`answers/wave<N>_ch<X>_<short_name>.md`, one per chapter per wave.

### 8.2 Order
Questions **newest year first** (2025, 2024, ... 2019); inside a year, highest question number first, as in the files already produced. Say the order in the file header.

### 8.3 Header of each file
Title with chapter and question count; the book sections and the slide deck used; a note that numbers were verified by code (name the script and output file); the order used.

### 8.4 Block for each question (template)

```markdown
### 2024-Q5B  [2+3 marks]
> **Question (as printed):** "<the whole question, word for word, including any typo>"

<complete exam-grade answer>
```

- The ID heading must match the tracker ID exactly (scripts read these headings).
- Quote the question in full. If the OCR text had a typo, keep the printed wording and note the fix in the answer.
- The answer is as long as the marks warrant: definition, mechanism, example or table, conclusion. Tables for comparisons, numbered steps for procedures, formulas written out.
- Cite book section and figure numbers. Paraphrase; quote only short phrases.
- Mark the scope where the question splits: "(this entry answers part (ii); part (i) is in 2024-Q1B-i)".
- Use "Draw:" or "Draw/refer:" lines to name the exact slide figure or diagram the student should reproduce in the exam when no image is embedded.

### 8.5 Repeated questions
Questions repeat across years, often word for word. When a question is the same as one already answered:
- **Copy the complete answer again, verbatim, under the new ID.** Do not re-derive it and do not shorten it.
- **Never write** "same as 2023-Q4", "already answered", or any cross-reference. Each ID stands alone, as the examiner would expect it.
- Only the question text changes (it is quoted as printed for that year). If the numbers differ (new reference string, new matrix), it is a new numerical: recompute with code.
- Optional tool: keep a canonical block per concept and paste it with a script, so the copies are guaranteed identical.

### 8.6 Graphical images
Embed with a relative link: `![deck p42 - paging hardware with TLB](../images/<deck>_p42.png)`. Embed each figure once, where it is central. Elsewhere use a "Draw/refer" line naming it.

### 8.7 Inconsistent or damaged questions
State the printed problem, give the primary reading with a full answer, then the alternative reading with its result. Collect these and mention them in the closing message of the wave.

### 8.8 Multiple-choice and short questions
Give the answer, then one or two lines of justification (and the computed check if numerical).

### 8.9 Exam-voice style (mandatory for Mode B, preferred for any new answer)

Write what the student would write on the answer sheet.

- **No sources inside the answer.** Never write "the book", "the text", "Silberschatz", "this chapter", a section sign, a figure number from a book, "the slide" or a "Draw/refer" line. The answer must read the same if the student had never seen the book.
- **Fluent academic prose.** Full sentences, plain connectives such as because, therefore, whereas, hence. Define the term first and then explain how it works and why it matters. One idea per sentence.
- **Light punctuation.** Avoid semicolons, dashes, stacked parentheses, slashes, arrows and long colon chains. Use commas only where a sentence needs them. Write numbers and symbols the way an answer sheet would.
- **Lists only when the content is a list.** Use a nested bullet when a head item has sub-items, each sub-item a short phrase or a single sentence with no bold label scaffolding. Use a table for differences between two things, with short cells.
- **Length follows marks.** About 2 to 3 sentences for 2 marks, a short paragraph plus 2 or 3 points for 3 to 4 marks, about 120 to 180 words plus a figure or table for 5 marks, a structured answer for 7 or more.
- **Calculations** show the formula, the substitution and the result with its unit. The final value goes on its own line in bold. Trace tables and Gantt charts come from code.
- **Assumptions** are one sentence inside the answer. Meta notes about the paper stay out of the answer.
- **Examples** are small and concrete and come with a result a marker can check.

---

## 9. Numericals: always code

1. One script per wave (`scripts/wave<N>_verify.py`), with a section per question ID, printing labelled results. Save its output to `wave<N>_verify_output.txt`.
2. Write simulators for process-heavy questions (scheduling, page replacement, disk scheduling, routing tables, window protocols, rasterisation, clipping, transformation matrices, normal-form closure, query cost) so a traced table can be generated instead of typed.
3. **Generate trace tables from code.** Put placeholders in the answer text such as `{{TBL:<id>:<POLICY>:<n>}}` and run a filler script that replaces them with markdown tables produced by the same simulator, asserting that counts agree with the verification script. This removes copy errors from long traces.
4. State assumptions that change the number (single-level page table, TLB time included or not, tie-breaking rule, time units). If two conventions are plausible, give the main one and the other result.
5. Cross-check: for each result, run a second method (for example a reference algorithm, an optimal-case bound, or a hand check of a small case).
6. Cite results in the answer, and say that they were verified by code only in the file header, not in every line.
7. Charts needed for an explanation (a curve, a diagram of a numeric result) are generated by the same script into `images/`.

---

## 10. Theory: grounding in the textbook

1. Keep the textbook as plain text (`book.txt`) in the workspace. **grep and read it directly** for exact text and figure numbers: find the chapter's section boundaries by number, then read the line range. A semantic search tool (if the project offers one) is a fallback for loosely worded questions.
2. For each question, find: the definition, the mechanism (steps), the figure or table, the worked example, the advantages and disadvantages. Use the book's own numbers for examples when they exist.
3. If a topic is not in the book (an older edition's section, a standard concept the book never names), say so in one line, answer from standard knowledge, and label it as such.
4. Use the lecture slides for what the book omits, and the slide wording for the course's expected terms.
5. Real-system relevance beats textbook pseudocode: do not write implementation intricacies that the papers never ask for.

---

## 11. Figures from the slide decks

1. Get the decks from the project (`project_read` with `original=true` for PDFs) into `slides/`. Keep the deck-to-chapter map in `WORKFLOW.md`.
2. Render each deck to low-resolution contact sheets (e.g. 12 slides per sheet with page numbers) and look at them: pick only slides whose content is a diagram, graph, state machine, memory layout, timing chart or schematic. Text slides are never used, because their text is already in the answer.
3. Render the chosen pages at high resolution and crop with fractional boxes (so the same crop works at any DPI), auto-trim white margins, and paint out recurring logos or mascots.

```python
from PIL import Image, ImageChops, ImageDraw
def crop(path_in, path_out, box=(0.03, 0.13, 0.97, 0.90), mask=(0.83, 0.84, 1.0, 1.0), pad=14):
    im = Image.open(path_in).convert("RGB"); W, H = im.size
    ImageDraw.Draw(im).rectangle((int(mask[0]*W), int(mask[1]*H), int(mask[2]*W), int(mask[3]*H)), fill="white")
    c = im.crop((int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H)))
    diff = ImageChops.difference(c, Image.new("RGB", c.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 25 else 0)
    x0, y0, x1, y1 = diff.getbbox()
    c.crop((max(0, x0-pad), max(0, y0-pad), min(c.size[0], x1+pad), min(c.size[1], y1+pad))).save(path_out)
```

4. Name files `<deck>_pNN.png`. Build a QA montage of all crops and look at it: each must be the intended figure with nothing cut off.
5. Decide placement per question from the "figure plan": which question carries which figure. Embed once, "Draw/refer" for repeats.
6. For diagrams that no slide has (or the slide is a photo of handwriting), draw one with Excalidraw. Build the scene in Python with `scripts/excalidraw_lib.py` (boxes, diamonds, ellipses and bound arrows), save it as `excalidraw/src/<name>.excalidraw`, then render with `python3 <tool dir>/render.py excalidraw/src/<name>.excalidraw --out DIR`. The renderer bundles `@excalidraw/excalidraw` with esbuild and exports through headless Chrome to SVG and PNG. Copy the PNG to `images/<name>.png`, look at it, and fix overlaps before embedding. The sandbox cannot fetch the hand-drawn font, so text renders in a plain sans font while shapes stay hand-drawn. Keep each diagram to about eight nodes. The tool folder is outside the workspace and is rebuilt from `excalidraw/README.md` if lost.

---

## 12. Saving to the user's device

1. Work in `{ROOT}` and copy changed files into the mirror under the outputs folder with the same relative paths.
2. Push with the device bridge's commit tool: `stagedPath` under the outputs mirror, `devicePath` under the device folder. Up to 50 files per call; overwriting an existing file is allowed; deletions are disabled by default (ask for delete permission only if the user asks for deletions).
3. After each wave push: the new answer files, new images, slide decks, `progress.md`, `README.md`, `WORKFLOW.md`, changed scripts, saved outputs.
4. Verify with a directory listing and check sizes.
5. If the device is unreachable, keep the workspace copy, say so, and push when it is back.
6. Overwriting a file that already exists on the device needs two steps: stage that file once with the stage tool to learn its modification time, then commit it with `expectedMtimeMs`. A new file needs neither. A call accepts at most 50 files, so split large pushes.

---

## 13. Progress drawing after every wave

Draw one compact SVG in chat (not a file): an overall segmented bar (solved by wave, remaining) with the count and percentage, then one row per chapter with a bar the length of its question count, filled by the solved part, coloured by wave, labelled `solved / total`. Numbers come from `progress.md`, not from memory. Text goes in the reply, the graphic carries only the picture.

---

## 14. Quality checklist (run before closing a wave)

- [ ] Every ID of the wave is in `status.txt`; `progress.md` rebuilt; totals match the papers.
- [ ] Each answer file has one heading per ID, in newest-first order, and the question quoted in full.
- [ ] No answer says "already answered" or points to another question.
- [ ] Every number in an answer matches the saved script output.
- [ ] Every image link resolves; only graphical slides embedded; each figure embedded once.
- [ ] Anything not in the book is labelled as standard knowledge.
- [ ] Printed inconsistencies are flagged in the answer and in the closing message.
- [ ] Files pushed and verified on the device; `WORKFLOW.md` wave log and `README.md` updated.
- [ ] Progress SVG drawn.
- [ ] Mode B only: no source mentions in any answer, punctuation scan clean, notes confined to the closing section, both sides of every OR pair answered.

---

## 15. Adapting the method to a new subject

Only three things change: the question types, the verification code, and the figures.

| Subject | Typical numericals (code them) | Typical figures (draw or crop) | Notes |
|---|---|---|---|
| Computer Networks | subnetting and CIDR, VLSM, checksum, CRC, Hamming code, sliding window / Go-Back-N / selective repeat timelines, throughput and utilisation, Dijkstra / Bellman-Ford routing tables, TCP congestion window traces, token bucket | layered models, frame formats, protocol timing diagrams, topologies, state machines, routing graphs | Textbook decks often follow another edition; map them. Simulate protocols to get exact timelines. |
| Computer Graphics | line and circle rasterisation (DDA, Bresenham, midpoint) pixel lists, 2D/3D transformation matrices and composition, clipping (Cohen-Sutherland, Liang-Barsky, Sutherland-Hodgman), curve points (Bezier, B-spline), projection matrices, Phong/Gouraud intensity | rasterised grids, pipelines, clipping regions, viewing volumes | Plot the computed pixels to an image and embed it. Show matrices in full. |
| DBMS | normal-form checks, closure and candidate keys, relational algebra, query cost and B-tree sizing, schedule serialisability, recovery logs | ER and schema diagrams, B-tree figures, precedence graphs | Verify closures and schedules with code. |
| Compilers | FIRST/FOLLOW, LL(1) tables, LR item sets and parse tables, DFA/NFA minimisation, code optimisation, register allocation | automata, parse trees, DAGs, control-flow graphs | Generate tables with code. |
| Algorithms, Theory of Computation | recurrence solutions, DP tables, complexity counts, automata constructions | recursion trees, automata, graphs | Code the DP and automata; check small cases. |

Subject-specific traps to settle in `WORKFLOW.md` before the first wave: which edition the slides follow versus the book; which units the papers use (bits versus bytes, ms versus s, 0- versus 1-based); and what tie-break rules the course uses in simulators.

---

## 16. Pitfalls we hit (and the fix)

- Stale or textual slide images copied under every question: embed only graphical figures, once.
- A transcription error in a numeric reference string changes every result: reconcile OCR against the page image and keep a verbatim copy.
- Mixed numbering between book edition and slide deck: write the mapping once and tag by the book's chapters.
- Writing answers before collecting the material produces thin content: gather results from code, book and slides first, then write the file.
- Reasoning a calculation by hand is the likeliest source of wrong answers: always run code.
- Over-deep topics the papers never ask (implementation pseudocode, classical problems with no PYQ) waste time: follow the papers.
- Quote limits: paraphrase the book; short phrases only.
- Plain-text extraction of a typed paper drops superscripts and subscripts: compare every number with the page image.
- A semaphore, scheduling or disk question that does not state its convention hides two answers: solve both in code and say which one is the main reading.
- Subagent output must be re-checked by the coordinator before ticking: heading counts, image links, independent recomputation of the headline numbers.
- Long sessions lose context: `WORKFLOW.md`, `progress.md`, and the scripts are the memory; rebuild state from them.

---

## 17. Kick-off prompt for a new course

**Mode A (study bank).**

> Follow `PYQ_REVISION_PLAYBOOK.md` for `{COURSE}`. Papers are attached ({PAPERS}); the book is `{BOOK}`; slide decks are in the project. Save the standing rules to `WORKFLOW.md` first. Then OCR the papers with parallel Haiku subagents, build the question table, and wait for me to choose Wave 1 chapters. Solve each chapter newest-paper-first with code for numericals, slide figures only when graphical, repeated questions answered in full every time, files saved to disk and my device folder, and a progress SVG after every wave.

**Mode B (one new paper).**

> Follow `PYQ_REVISION_PLAYBOOK.md` Mode B for the attached `{YEAR}` paper of `{COURSE}`. Find every question, add it to the tracker clustered by chapter, then write one file `answers/{YEAR}.md` in paper order with no chapter split. Answer every part including both sides of OR pairs. Write exactly what I would write in the exam in fluent academic prose with light punctuation and no mention of the book or slides. Code every numerical, draw figures only where an answer needs one, check the file, tick the tracker, push to my device and draw the progress chart.
