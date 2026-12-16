# OS_PYQ_Recap

Operating Systems (CSE/T/313A) PYQ revision, built wave by wave.

- `PYQ_REVISION_PLAYBOOK.md` : the whole method (OCR with subagents, question table, chapter waves, code-verified numericals, slide figures, device push, progress SVG) written subject-agnostic for reuse on other courses.
- `progress.md` : every question (244 atomic parts, 2019-2026) with chapter tag and tick box. Regenerate with `python3 scripts/build_progress.py` after editing `scripts/status.txt`.
- `answers/` : full exam-grade reference answers per wave and chapter (Wave 1 = Ch 1, 2, 3, 5; Wave 2 = Ch 6, 7, 8; Wave 3 = Ch 9, 10; Wave 4 = Ch 4, 11, 14, 16, 17 and the Unix case study). `answers/2026.md` is the one big exam-script file for the 2026 paper, in paper order with no chapter split, written in plain exam voice with no references to the book or slides. All 244 question parts are now answered. Wave 2 onward is ordered newest paper first and embeds a slide image only when it is a real diagram (graph, state-transition, schematic).
- `CHAPTER_MAP.md` : book chapter (Silberschatz 10e, with line ranges in the text copy) <-> slide deck <-> PYQ tag <-> answer file. `slides_index.md` lists the title of every slide page per deck.
- `excalidraw/` : sources (`src/*.excalidraw`) and render tooling for the hand-drawn flowcharts/block diagrams (rendered PNGs are in `images/`). Open the `.excalidraw` files at excalidraw.com or in Obsidian's Excalidraw plugin to edit.
- `WAVE4_BRIEF.md` : the instruction sheet given to each parallel subagent in Wave 4.
- `images/` : the slide pages used in the answers (cropped PNGs, named `<deck>_pNN.png`).
- `pyqs/2026.md` : the 2026 paper with its question inventory, choice structure and verbatim text. `verify_2026.py` in `scripts/` holds the code behind every 2026 numerical.
- `pyqs/` and `pyqs_all.md` : the seven papers saved verbatim (2021 and 2022 from the PDF text layer; 2019, 2023, 2024, 2025 from haiku OCR, corrected against the page images). `pyqs/MANIFEST.sha256` has checksums.
- `ocr/` : raw OCR outputs (haiku agent transcriptions and tesseract baselines).
- `pages/` : each exam page rasterised to JPEG.
- `pdfs/` : original exam PDFs (2019, 2021-2025) and slide decks 15, 16, 18.
- `slides/` : the chapter slide decks used for figures.
- `scripts/` : `wave4_*_verify.py` (+ `*_output.txt`: disk scheduling, RSA, Unix max file size, access matrix, block counts), `wave4_*_build.py` (answer builders that paste repeated answers verbatim), `excalidraw_lib.py`, `build_chapter_map.py`, `sched.py` (CPU-scheduling simulator), `wave2_verify.py` (Banker's, semaphore and interleaving checks), `build_progress.py`, `status.txt`.
- `sched_output.txt`, `wave2_verify_output.txt` : outputs of the verification scripts.

Chapter numbers follow Silberschatz 10th ed. The slide decks use 9th-edition numbering (e.g. `ch6-scheduling` = Ch 5 CPU scheduling).
