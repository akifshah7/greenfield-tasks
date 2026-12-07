# greenfield-tasks

Fifty greenfield tasks: small projects to build from an empty folder with a coding agent, one milestone per chat.

- None of them is a web project, a command line utility or a game: they are native desktop apps, storage engines, servers and daemons, languages and compilers, systems software, and media and science programs.
- Each one has an existing tool to compare its behaviour with.
- Each one has its own page under `ideas/` with 10 milestones and a table of 10 proposed turns for each: 100 turns per project, 5,000 in all.
- They are sized to work offline: everything is written from scratch with a small, fixed set of libraries.

## The principles

These are the rules every project on this list follows. They matter more than the idea itself: a good idea run without them gives a poor result.

### 1. Start from zero

The project begins as an empty repository that only builds. Nothing is copied in from an existing code base. The point is to see a whole product come into being, with every design choice made along the way and visible in the history.

### 2. No web development

No websites, web apps, browser front ends or web servers as the product. The same goes for small command line utilities and games on this list. What is left is software with real internals: desktop apps, storage engines, servers, compilers, systems code.

### 3. Small enough to finish, deep enough to matter

Each project must reach a usable 1.0 in ten sittings. That rules out anything huge. It must also have enough depth that later work depends on early decisions, so a weak design shows up by milestone 6 or 7 as slow or tangled code.

### 4. Plan all 10 milestones before any code

The ten milestones are written and agreed first. Without a plan the work drifts, and one sitting ends up doing three things while another does nothing. Each milestone gets one or two lines of goals, and the prompts are written from those lines.

### 5. Milestone 1 is a discussion, not a build

The first sitting builds no features. The user and the agent go back and forth on the architecture: language, libraries, code layout, testing, and what the product will not do. The agent proposes and the user decides, disagreeing at least once. It ends with a design note, a feature checklist and an empty skeleton that builds.

### 6. Build like a normal coding session

Milestones 2 to 9 go the way real work goes: ask for one thing, try it, say what is wrong, ask for the next thing. The plan always includes one bug round, where the user reports problems found in use, and one milestone that is not about features, such as speed. Milestone 10 is clean-up and a first release.

### 7. Loose prompts, one small ask at a time

Prompts say what is wanted, never how to build it. They sound like a person typing at a keyboard: short, casual, one small request each. Each prompt is written only after reading the last reply and reacts to it. No pasted code, no step lists. Big bundled requests make a sitting slow and hide where the agent made its own choices.

### 8. Each sitting starts fresh, so the notes live in the repository

A new sitting remembers nothing of the earlier ones. Three files carry the project forward: `DESIGN.md` (decisions and reasons), `FEATURES.md` (the checklist, ticked as work is done) and `CHANGELOG.md` (one entry per sitting). The first prompt of a sitting points at them. The last prompt always asks for the same wrap-up: run all tests and fix failures, update the three files, give a short summary.

### 9. Written from scratch

The main job of the project is written by hand. A database does not use a database library, and a spreadsheet does not use a formula library. Small helper libraries are fine, but they are chosen up front and fixed, because the work runs offline and nothing can be downloaded later.

### 10. Everything happens offline

The machine has no internet while the work is done. The compiler, build tools, test tools, the fixed libraries and the reference tool are installed beforehand, and nothing can be downloaded later. No project needs an account, a key or a paid service. Servers and daemons on this list are built and tested on the loopback address, with their own test clients, so they need no outside network either. A prompt never asks to install or download anything.

### 11. Results must be checkable

Every idea names an existing tool to compare against. Checks are real commands run on the final build, with the output compared to that tool where possible. Desktop apps need a script mode that runs with no window, so the same checks work on a server. Only what the prompts asked for is checked.

### 12. Everything stays inside the project folder

All files, sample data and builds stay in the project folder, with throwaway files in a git-ignored `scratch/` folder kept small (tens of megabytes, not gigabytes). Build output, scratch files and tool folders are never committed. A recorded sitting cannot be replayed if the work leaned on files outside the folder.

### 13. One commit per milestone

After each sitting the project is pushed as one commit. The next sitting starts from a fresh clone of it. The history then reads as ten steps from empty to 1.0, and any step can be checked on its own.


## Using a milestone

Each project page has one table per milestone, with 10 proposed turns. Every row gives a prompt, when to use it, and what to check afterward on the actual build.

- **Start with turn one.** It is an open request that says what someone wants to do and leaves the implementation choices to the agent. Then try the check beside it.
- **Before the next turn, look at what happened.** Write down the input you tried, what you saw, and what you want changed.
- **Read "When to use it" before picking the next row.** Turns two and seven each offer two rows for the same turn. Use the first when the check passed. Use the second, the repair row, when the check showed a problem, then run the failed check again.
- **Your own observation beats the plan.** A different bug, an awkward interaction or a change of taste can make a better next prompt than the planned one. Spend the turn on what you saw and move the planned row later.
- **Turn ten is the wrap-up.** It asks for the tests to be run, the notes files to be updated and a summary. Its check tells you whether the milestone is ready to save.

These tables are AI-authored planning examples. In a real run, the person at the keyboard writes the actual prompts from what they see first-hand, in their own words.


## How each project is laid out

Every project follows the same 10 steps:

1. Plan and architecture (discussion, no features)
2. to 6. Five feature milestones
7. Bug round against the reference tool
8. Speed
9. One more feature milestone
10. Clean-up and 1.0

## The list

### Desktop apps

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 1 | [minisheet](ideas/01-minisheet.md) | Rust | A native spreadsheet with its own formula engine | LibreOffice Calc |
| 2 | [minipaint](ideas/02-minipaint.md) | C++ | A native pixel paint program | MS Paint |
| 3 | [minidraw](ideas/03-minidraw.md) | Rust | A native vector drawing app | Inkscape |
| 4 | [miniwrite](ideas/04-miniwrite.md) | C++ | A native rich text editor | WordPad |
| 5 | [minicode](ideas/05-minicode.md) | Rust | A native code editor with tabs | Notepad++ |
| 6 | [minimd](ideas/06-minimd.md) | Go | A native Markdown editor with live preview drawn by its own renderer | Typora |
| 7 | [miniplot](ideas/07-miniplot.md) | Python | A native chart viewer for data files | gnuplot |
| 8 | [minipdf](ideas/08-minipdf.md) | C++ | A native PDF viewer with its own parser | Evince |
| 9 | [miniimg](ideas/09-miniimg.md) | Rust | A native image viewer and editor with its own decoders | IrfanView |
| 10 | [minimail](ideas/10-minimail.md) | Go | A native mail reader for local mailbox files | Thunderbird (offline) |
| 11 | [minidiffview](ideas/11-minidiffview.md) | Rust | A native side-by-side file and folder compare app | Meld |
| 12 | [minihexwin](ideas/12-minihexwin.md) | C++ | A native hex editor with structure templates | HxD |
| 13 | [minifiles](ideas/13-minifiles.md) | Rust | A native two-pane file manager | Total Commander |
| 14 | [miniterm](ideas/14-miniterm.md) | C | A native terminal emulator | xterm |
| 15 | [minisynth](ideas/15-minisynth.md) | C++ | A native software synthesizer with a piano roll | a simple tracker |
| 16 | [minicad](ideas/16-minicad.md) | Rust | A native 2D drafting app with exact dimensions | LibreCAD |
| 17 | [minigantt](ideas/17-minigantt.md) | Go | A native project planner with a Gantt chart | GanttProject |
| 18 | [minimap](ideas/18-minimap.md) | C++ | A native viewer for map data files | QGIS (tiny subset) |

### Data and storage engines

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 19 | [minidb](ideas/19-minidb.md) | Rust | A small SQL database engine | SQLite |
| 20 | [minikv](ideas/20-minikv.md) | Go | An embedded key-value store with a log-structured file | Bitcask |
| 21 | [minilsm](ideas/21-minilsm.md) | Rust | An LSM-tree storage engine | LevelDB |
| 22 | [minibtree](ideas/22-minibtree.md) | C | A B+tree index library on disk pages | LMDB |
| 23 | [minicolumn](ideas/23-minicolumn.md) | C++ | A column store that answers analytic queries | DuckDB (tiny subset) |
| 24 | [minisearch](ideas/24-minisearch.md) | Rust | A full-text search engine library | Lucene (tiny subset) |
| 25 | [minitsdb](ideas/25-minitsdb.md) | Go | A time series database engine | InfluxDB (tiny subset) |
| 26 | [minigraphdb](ideas/26-minigraphdb.md) | Rust | A graph database with a small query language | Neo4j (tiny subset) |

### Servers and daemons

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 27 | [minicache](ideas/27-minicache.md) | C | An in-memory cache server speaking the Redis protocol | Redis |
| 28 | [minimq](ideas/28-minimq.md) | Go | A message queue broker with its own binary protocol | RabbitMQ (tiny subset) |
| 29 | [minidns](ideas/29-minidns.md) | Rust | A DNS server and resolver | BIND and dig |
| 30 | [minismtp](ideas/30-minismtp.md) | Go | A mail server that receives and stores mail | Postfix (receive only) |
| 31 | [miniraft](ideas/31-miniraft.md) | Go | A replicated key-value service using Raft | etcd (tiny subset) |
| 32 | [minisched](ideas/32-minisched.md) | Rust | A job scheduler daemon with a control client | systemd timers |
| 33 | [minisync](ideas/33-minisync.md) | Rust | A two-way folder sync daemon, tested between two instances on one machine | Syncthing (tiny subset) |
| 34 | [miniftp](ideas/34-miniftp.md) | C | An FTP server | vsftpd |

### Languages and compilers

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 35 | [minilisp](ideas/35-minilisp.md) | C | A Scheme-style Lisp interpreter | Scheme |
| 36 | [minilua](ideas/36-minilua.md) | Rust | An interpreter for a Lua-like scripting language | Lua |
| 37 | [minicc](ideas/37-minicc.md) | C | A compiler for a small subset of C to x86-64 assembly | gcc |
| 38 | [miniml](ideas/38-miniml.md) | Rust | A small typed functional language with type inference | OCaml (tiny subset) |
| 39 | [minijit](ideas/39-minijit.md) | C++ | A JIT compiler for a small expression language | LuaJIT (the idea, not the size) |
| 40 | [miniwasm](ideas/40-miniwasm.md) | Go | A WebAssembly interpreter that runs .wasm files natively | wasmtime |
| 41 | [miniprolog](ideas/41-miniprolog.md) | C | A Prolog interpreter | SWI-Prolog |
| 42 | [miniregex](ideas/42-miniregex.md) | Rust | A regular expression engine library | RE2 |

### Systems

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 43 | [minishell](ideas/43-minishell.md) | C | A Unix shell | bash |
| 44 | [minimalloc](ideas/44-minimalloc.md) | C | A memory allocator with a test harness | glibc malloc |
| 45 | [minifs](ideas/45-minifs.md) | C | A simple file system in a disk image, mountable through FUSE | ext2 |
| 46 | [minibox](ideas/46-minibox.md) | Go | A container runtime | runc (tiny subset) |
| 47 | [minidbg](ideas/47-minidbg.md) | Rust | A debugger for native programs | gdb |
| 48 | [minikernel](ideas/48-minikernel.md) | C | A tiny operating system kernel that boots in an emulator | xv6 |

### Media and science

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 49 | [miniray](ideas/49-miniray.md) | C++ | A ray tracer that renders scenes to image files | POV-Ray |
| 50 | [minicodec](ideas/50-minicodec.md) | C | An audio codec with encoder and decoder | FLAC |
