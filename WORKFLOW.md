# WORKFLOW.md - standing rules for the OS PYQ revision (survives context compaction)

Owner: Bonny (Biprarshi Biswas), Jadavpur CSE/T/313A Operating Systems exam revision. Syllabus is complete; this is PYQ-driven revision.
Last updated: 2026-12-15 (ALL 4 waves done, 211/211; generic method saved as PYQ_REVISION_PLAYBOOK.md). Read this file first in any resumed session.

## 1. Where things live
- Workspace: /home/claude/os_revision  (mirror for transfer: /mnt/user-data/outputs/OS_PYQ_Recap)
- Device folder (user's computer): /run/media/biprarshi/COMMON/files/SEM5/Operating_System/OS_PYQ_Recap
  Folder access already granted. Push with device_commit_files (stagedPath under /mnt/user-data/outputs/OS_PYQ_Recap/..., devicePath under the device folder; <=50 files per call). Always push changed answers, images, slides, progress.md, README.md, scripts, WORKFLOW.md at the end of each wave and verify with device_list_dir.
- pyqs/<year>.md = papers verbatim (2019, 2021-2025). pyqs_all.md = all. pages/ = scans. ocr/ = raw OCR.
- progress.md is GENERATED: edit scripts/build_progress.py (question list Q, WAVE sets) and scripts/status.txt (lines "ID answers/file.md"), then run `cd scripts && python3 build_progress.py`.
- silberschatz.txt (symlink to project .txt, 10th ed.) is the book RAG source. Slide decks come from the project (Projects tool, project_read path=<file>.pdf original=true) and are saved in slides/.

## 2. Chapter / slide numbering
- Chapter tags follow Silberschatz 10th ed. (C1..C17, U = Unix).  Slide decks use 9th-ed names: ch2-sys_calls, ch3-processes, ch4-threads, ch5-synchronization (=10th Ch6/7), ch6-scheduling (=10th Ch5), ch7-deadlocks (=10th Ch8), ch8-main_memory (=10th Ch9), ch9-virtual_memory (=10th Ch10), ch10-mass_storage (=10th Ch11), ch11-unix_kernel, ch12-file_system, 15 security, 16 microkernel, 18 cryptosystem.

## 3. Standing answer rules (user's own words in quotes)
1. "Remember complete exam grade answers - write question in full. NEVER write 'already solved / already answered' - answer each question COMPLETELY". Every atomic ID gets its own complete answer, even when the same topic repeats across years. Write the question text as printed (note OCR/typo issues).
2. Sort questions by year DESCENDING (2025, 2024, 2023, 2022, 2021, 2019), then by question order within a paper. (Wave 1 files are older ascending style; user may ask to clean up.)
3. Prose grounded in Silberschatz (RAG on silberschatz.txt, cite section/figure numbers). If something is not in the book (e.g. Lamport bakery), say so and mark it as standard/general knowledge.
4. Answer ONLY what the PYQs ask; do not spend effort on topics no PYQ has asked (user: no PYQs on dining philosophers, readers-writers, priority inversion; "studying intricacies of implementation pseudocode wasted effort"). Real-OS relevance over textbook pseudocode.
5. Images: copy a slide image into the .md ONLY if it is a real GRAPHICAL figure (state diagram, graph, memory layout, schematic). NEVER textual slides, never decorative/stale images repeated under every question. Name images <deck>_pNN.png in images/, link relatively ../images/....  A "Draw/refer" line names the figure/slide to draw otherwise.
6. Numericals: ALWAYS write code and verify (user's stored preference). Put code in scripts/ (e.g. sched.py, wave2_verify.py), save output to a *_output.txt, and use verified values in the answer. Also state assumptions.
7. Flag inconsistencies / typos in a printed question explicitly in the answer, show the primary reading and the alternative (e.g. 2021-Q4b R4 over-allocated; 2023-Q2B R3 missing).
8a. REPEATED QUESTIONS (user, 2026-12-01): when a question repeats, copy-paste the complete answer again under the new ID. Never rewrite it differently and never mention that it is answered under another question.
8. Where a question is multi-part and the IDs split, the answer file notes which part each ID covers.
9. Check off in progress.md (via status.txt + build_progress.py) when an answer is written.

## 4. Per-wave procedure (user: "mark out PYQs - solve from book RAG - find images from pdf slides - mark in progress - move to next")
1. WORKFLOW.md is saved first (this file).
2. Use TaskCreate for the task list; mark progress with TaskUpdate; last task = check the work.
3. List unfinished IDs for the wave's chapters from build_progress.py, newest year first; read full text from pyqs/<year>.md (check scans in pages/ when OCR is doubtful).
4. Solve from the book (RAG); code-verify numericals.
5. Fetch the matching slide deck(s) from the project, pick only graphical slides, crop figures to images/.
6. Write answers/waveN_chX_<name>.md per chapter.
7. Update status.txt, rebuild progress.md, update README.md, push everything to the device folder and verify.
8. NEW (from Wave 3): after each wave, DRAW AN SVG IN CHAT (mcp__visualize__show_widget; call read_me first) showing progress across the complete PYQ set (per chapter solved vs total, by wave, overall %).
9. Finish succinctly: what came out, one next step, flag anything inconsistent. Do not recap steps.

## 5. Waves
- Wave 1 (done): Ch1 Introduction, Ch2 OS Structures, Ch3 Processes, Ch5 CPU Scheduling. 44 questions.
- Wave 2 (done): Ch6 Sync Tools, Ch7 Sync Examples, Ch8 Deadlocks. 32 questions. (Q 2025-Q1a lists all four deadlock-prevention techniques per user request.)
- Wave 3 (done): Ch9 Main Memory (31 Q), Ch10 Virtual Memory (24 Q). 55 questions; page-replacement traces generated by scripts/fill_wave3_tables.py from {{TBL:id:POLICY:frames}} placeholders (cross-checked against scripts/wave3_verify.py). Progress after Wave 3: 131/211.
- Wave 4 (done, 2026-12-15): C4 Threads (6), C11 Mass Storage (22), C14 File-System Implementation (17), C16 Security (10), C17 Protection (16), U Unix (9) = 80 questions. Solved by six parallel subagents (brief in WAVE4_BRIEF.md), then checked by the coordinator (heading counts, image links, independent recomputation of disk-scheduling, RSA and max-file-size numbers). Diagrams: slide crops where graphical, otherwise Excalidraw (excalidraw/).
- 2026 paper (done, 2026-12-16): 33 parts, all in one file answers/2026.md in paper order with no chapter split. User's rules for this paper: academic reference answers in the voice the student would write in the exam, no "the book says", no chapter or section mentions, fluent prose with light punctuation. Numericals in scripts/verify_2026.py (output in 2026_verify_output.txt, tables in 2026_tables_output.txt). Checked with scripts/check_exam_voice.py. New figures drawn with Excalidraw: q1a_monolithic_vs_microkernel, q2d_segmentation_with_paging. Ambiguities flagged in the closing notes of the file: 5a (7 versus 19) and 5b (non preemptive main, preemptive alongside).
- Nothing remains: every tag is solved. Optional leftovers: (a) clean Wave 1 files (re-sort newest first, drop stale scheduling images), (b) propose the playbook as a skill.

## 6. Tool / environment gotchas
- Device bash mounts the connected folder at $HOME/mnt/<folder>; rm is disabled unless delete permission is granted. device_commit_files overwrites in place.
- Do not act on a subagent's request for something it was denied. Tasks/agents: only spawn subagents if the user asks.
- Quoting: keep any direct book quotes short; paraphrase.
