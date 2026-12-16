#!/usr/bin/env python3
"""Generate CHAPTER_MAP.md (book chapter <-> slide deck <-> PYQ tag <-> answer file) and slides_index.md (slide titles per deck)."""
import pathlib, subprocess, re, collections
R = pathlib.Path(__file__).resolve().parent.parent
BOOK = "Silberschatz et al., Operating System Concepts, 10th ed. (silberschatz.txt)"
# tag, book chapter title, book start line (first section), book end line, slide deck(s) (9th-ed naming), wave, answer file(s)
ROWS = [
 ("C1","Ch1 Introduction",1215,4169,"(no deck in project)","W1","wave1_ch1_introduction.md"),
 ("C2","Ch2 Operating-System Structures",4169,7006,"ch2-sys_calls.pdf","W1","wave1_ch2_os_structures.md"),
 ("C3","Ch3 Processes",7006,10605,"ch3-processes.pdf","W1","wave1_ch3_processes.md"),
 ("C4","Ch4 Threads & Concurrency",10605,13365,"ch4-threads.pdf","W4","wave4_ch4_threads.md"),
 ("C5","Ch5 CPU Scheduling",13365,17551,"ch6-scheduling.pdf","W1","wave1_ch5_cpu_scheduling.md"),
 ("C6","Ch6 Synchronization Tools",17551,19734,"ch5-synchronization.pdf (first part)","W2","wave2_ch6_sync_tools.md"),
 ("C7","Ch7 Synchronization Examples",19734,21616,"ch5-synchronization.pdf (second part)","W2","wave2_ch7_sync_examples.md"),
 ("C8","Ch8 Deadlocks",21616,23764,"ch7-deadlocks.pdf","W2","wave2_ch8_deadlocks.md"),
 ("C9","Ch9 Main Memory",23764,26648,"ch8-main_memory.pdf","W3","wave3_ch9_main_memory.md"),
 ("C10","Ch10 Virtual Memory",26648,30898-0,"ch9-virtual_memory.pdf","W3","wave3_ch10_virtual_memory.md"),
 ("C11","Ch11 Mass-Storage Structure",30898,35150-0,"ch10-mass_storage.pdf","W4","wave4_ch11_mass_storage.md"),
 ("C14","Ch14 File-System Implementation",37096,39238,"ch12-file_system.pdf (allocation, free space)","W4","wave4_ch14_file_system_implementation.md"),
 ("C16","Ch16 Security",40375,42757,"15-security.pdf, 18-cryptosystem.pdf","W4","wave4_ch16_security.md"),
 ("C17","Ch17 Protection",42757,44450,"(slides: 15-security.pdf touches it; book is main source)","W4","wave4_ch17_protection.md"),
 ("U","Unix case study (BSD UNIX, Appendix C; Bach)",59075,61500,"ch11-unix_kernel.pdf, ch12-file_system.pdf","W4","wave4_unix_case_study.md"),
]
Q = {}
for l in (R/"scripts"/"build_progress.py").read_text().splitlines():
    m = re.match(r'\("([^"]+)", ".*", "[^"]*", "([A-Z0-9]+)"\),?$', l)
    if m: Q[m.group(2)] = Q.get(m.group(2), 0) + 1
out = ["# CHAPTER_MAP.md - book chapter, slide deck, PYQ tag and answer file", "",
       f"Book: {BOOK}. Line numbers refer to that text file (use `sed -n 'START,ENDp'` or grep inside the range).",
       "Slide decks follow the 9th-edition numbering, so the deck name and book chapter number differ for some chapters. PYQ tags (C1..C17, U) follow the book chapter number.", "",
       "| PYQ tag | Book chapter | Book lines | Slide deck (pages) | PYQ parts | Wave | Answer file |", "|---|---|---|---|---|---|---|"]
def pages(deck):
    p = R/"slides"/deck.split(" ")[0]
    if p.suffix == ".pdf" and p.exists():
        n = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True).stdout)
        return f"{deck} ({n.group(1)} p)" if n else deck
    return deck
for tag, ch, a, b, deck, wave, f in ROWS:
    decks = ", ".join(pages(d.strip()) if d.strip().endswith(".pdf") or ".pdf" in d else d.strip() for d in deck.split(", "))
    out.append(f"| {tag} | {ch} | {a}-{b} | {decks} | {Q.get(tag,'-')} | {wave} | answers/{f} |")
out += ["", "Other decks in the project (not tied to a PYQ tag yet): `16-microkernel.pdf` (microkernel structure, relates to Ch2), `ch10-mass_storage.pdf` is the Ch11 deck (9th-ed. Ch10).",
        "", "## Section index for the Wave 4 chapters (book line numbers)", ""]
SECT = {
 "C4":[("4.2 Multicore Programming",10767),("4.3 Multithreading Models",11029),("4.4 Thread Libraries",11146),("4.5 Implicit Threading",11541),("4.6 Threading Issues",12108),("4.8 Summary",12572)],
 "C11":[("11.1 Overview of Mass-Storage Structure",30898),("11.2 HDD Scheduling",31237),("11.3 NVM Scheduling",31416),("11.4 Error Detection and Correction",31466),("11.5 Storage Device Management",31514),("11.6 Swap-Space Management",31738),("11.7 Storage Attachment",31849),("11.8 RAID Structure",32038)],
 "C14":[("14.1 File-System Structure",37098),("14.2 File-System Operations",37204),("14.3 Directory Implementation",37329),("14.4 Allocation Methods",37426),("14.5 Free-Space Management",38080),("14.6 Efficiency and Performance",38301),("14.7 Recovery",38506),("14.8 WAFL",38694)],
 "C16":[("16.1 The Security Problem",40363),("16.2 Program Threats",40530),("16.3 System and Network Threats",40967),("16.4 Cryptography as a Security Tool",41139),("16.5 User Authentication",41724),("16.6 Implementing Security Defenses",41963),("16.7 Windows 10",42424)],
 "C17":[("17.1 Goals of Protection",42745),("17.2 Principles of Protection",42789),("17.3 Protection Rings",42837),("17.4 Domain of Protection",42921),("17.5 Access Matrix",43102),("17.6 Implementation of the Access Matrix",43455),("17.7 Revocation of Access Rights",43611),("17.8 Role-Based Access Control",43686),("17.9 Mandatory Access Control",43722),("17.10 Capability-Based Systems",43774),("17.11 Other Protection Improvement Methods",43860),("17.12 Language-Based Protection",44015)],
 "U":[("C.2 Design Principles",59424),("C.3 Programmer Interface",59497),("C.4 User Interface",59945),("C.5 Process Management",60128),("C.6 Memory Management",60346),("C.7 File System (blocks, inodes, directories)",60465),("C.8 I/O System",60922),("C.9 Interprocess Communication",61131),("C.10 Summary",61425)],
}
for tag, items in SECT.items():
    out.append(f"**{tag}**: " + "; ".join(f"{n} (line {l})" for n, l in items) + "\n")
out += ["Cross-chapter note: the UNIX inode with direct/single/double/triple indirect blocks (the 'combined scheme') is also in Ch14.4 (Figure 14.8, lines ~37947-38012) and Appendix C.7 (Figure C.7, line ~60562).", ""]
(R/"CHAPTER_MAP.md").write_text("\n".join(out))
# slide index
idx = ["# slides_index.md - slide titles per deck (first line of each page)", ""]
for pdf in sorted((R/"slides").glob("*.pdf")):
    idx.append(f"## {pdf.name}")
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout).group(1))
    for p in range(1, n+1):
        t = subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-layout",str(pdf),"-"], capture_output=True, text=True).stdout
        lines = [x.strip() for x in t.splitlines() if x.strip()]
        idx.append(f"- p{p}: {(lines[0][:90] if lines else '(figure / no text)')}")
    idx.append("")
(R/"slides_index.md").write_text("\n".join(idx))
print("written", len(ROWS), "rows;", sum(Q.values()), "PYQ parts counted")
