# 50 ideas for 0-to-1 coding projects

Fifty small projects to build from an empty folder with a coding agent, one milestone per chat.

- None of them is a web project: they are command line tools, terminal apps, native desktop apps, storage engines, interpreters, systems tools and games.
- Each one has an existing tool to compare its behaviour with.
- Each one has 10 milestones in its own file under `ideas/`.
- They are sized to work offline: everything is written from scratch with a small, fixed set of libraries.

## How each project is laid out

Every project follows the same 10 steps:

1. Plan and architecture (discussion, no features)
2. to 6. Five feature milestones
7. Bug round against the reference tool
8. Speed
9. One more feature milestone
10. Clean-up and 1.0

## The list

### Command line tools

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 1 | [minigrep](ideas/01-minigrep.md) | Rust | A grep-style text search tool | grep |
| 2 | [minifind](ideas/02-minifind.md) | Rust | A find-style file finder | find |
| 3 | [minidiff](ideas/03-minidiff.md) | Go | A diff and patch pair for text files | diff and patch |
| 4 | [minised](ideas/04-minised.md) | Rust | A sed-style stream editor | sed |
| 5 | [miniawk](ideas/05-miniawk.md) | Go | An awk-style text processing language | awk |
| 6 | [minijq](ideas/06-minijq.md) | Rust | A jq-style JSON query tool | jq |
| 7 | [minitar](ideas/07-minitar.md) | C | A tar-style archiver | tar |
| 8 | [minizip](ideas/08-minizip.md) | Rust | A zip and unzip pair with its own DEFLATE | zip and unzip |
| 9 | [minimake](ideas/09-minimake.md) | C | A make-style build runner | make |
| 10 | [minisort](ideas/10-minisort.md) | C | sort, uniq, cut, join and paste in one binary | coreutils |
| 11 | [minixargs](ideas/11-minixargs.md) | Go | An xargs-style command runner with parallel jobs | xargs |
| 12 | [minihexdump](ideas/12-minihexdump.md) | C | A hexdump and reverse-hexdump tool | xxd |
| 13 | [miniwatch](ideas/13-miniwatch.md) | Rust | A tool that reruns a command when files change | entr |
| 14 | [minicron](ideas/14-minicron.md) | Go | A cron-style job scheduler run from the terminal | cron |

### Terminal apps

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 15 | [minitop](ideas/15-minitop.md) | Rust | A top-style process viewer | top |
| 16 | [miniedit](ideas/16-miniedit.md) | C | A small terminal text editor | nano |
| 17 | [miniless](ideas/17-miniless.md) | C | A pager for long text | less |
| 18 | [minifm](ideas/18-minifm.md) | Rust | A two-pane terminal file manager | Midnight Commander |
| 19 | [minihex](ideas/19-minihex.md) | Rust | A terminal hex editor | hexedit |
| 20 | [minical](ideas/20-minical.md) | Go | A terminal calendar and to-do app with plain text storage | calcurse |

### Desktop apps

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 21 | [minisheet](ideas/21-minisheet.md) | Rust | A native spreadsheet with its own formula engine | LibreOffice Calc |
| 22 | [minipaint](ideas/22-minipaint.md) | C++ | A native pixel paint program | MS Paint |
| 23 | [miniplot](ideas/23-miniplot.md) | Python | A native chart viewer for CSV files | gnuplot |

### Data and storage

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 24 | [minidb](ideas/24-minidb.md) | Rust | A small SQL database with a sqlite3-style command line | sqlite3 |
| 25 | [minikv](ideas/25-minikv.md) | Go | An embedded key-value store with a log-structured file | Bitcask |
| 26 | [minicsv](ideas/26-minicsv.md) | Rust | A CSV toolkit: select, filter, sort, join, stats | xsv |
| 27 | [minigit](ideas/27-minigit.md) | C | A small version control tool that reads real git repositories | git |
| 28 | [minibackup](ideas/28-minibackup.md) | Go | A deduplicating backup tool | restic |
| 29 | [minisearch](ideas/29-minisearch.md) | Rust | A full-text search index for a folder of documents | ripgrep plus an index |
| 30 | [minicache](ideas/30-minicache.md) | C | An in-memory cache server speaking the Redis protocol | Redis |
| 31 | [minilog](ideas/31-minilog.md) | Go | A log query tool for structured log files | lnav |

### Languages and interpreters

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 32 | [minicalc](ideas/32-minicalc.md) | C | An arbitrary-precision calculator | bc |
| 33 | [minilisp](ideas/33-minilisp.md) | C | A Scheme-style Lisp interpreter | Scheme |
| 34 | [minilua](ideas/34-minilua.md) | Rust | An interpreter for a Lua-like scripting language | Lua |
| 35 | [miniforth](ideas/35-miniforth.md) | C | A Forth system | gforth |
| 36 | [minibasic](ideas/36-minibasic.md) | Go | A BASIC interpreter with line numbers | classic BASIC |
| 37 | [minicc](ideas/37-minicc.md) | C | A compiler for a small subset of C to x86-64 assembly | gcc |
| 38 | [miniasm](ideas/38-miniasm.md) | Rust | An assembler and emulator for a small 16-bit machine | a teaching CPU |
| 39 | [miniregex](ideas/39-miniregex.md) | Rust | A regular expression engine with a test tool | grep -E |
| 40 | [minitmpl](ideas/40-minitmpl.md) | Python | A text template engine | Jinja |

### Systems

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 41 | [minishell](ideas/41-minishell.md) | C | A Unix shell | bash |
| 42 | [minimalloc](ideas/42-minimalloc.md) | C | A memory allocator with a test harness | glibc malloc |
| 43 | [minitrace](ideas/43-minitrace.md) | C | A system call tracer | strace |
| 44 | [minildd](ideas/44-minildd.md) | Rust | A reader for ELF files: headers, symbols, dependencies | readelf and nm |
| 45 | [minivm](ideas/45-minivm.md) | Go | A container-style process sandbox runner | bubblewrap |
| 46 | [minifs](ideas/46-minifs.md) | C | A simple file system in a disk image, with tools to use it | mkfs and debugfs |

### Games and simulation

| # | Project | Language | What it is | Compare with |
|---|---|---|---|---|
| 47 | [miniroguelike](ideas/47-miniroguelike.md) | C# | A turn-based dungeon crawler with a text mode | classic roguelikes |
| 48 | [minichess](ideas/48-minichess.md) | Rust | A chess engine that speaks UCI, with a terminal board | Stockfish at low depth |
| 49 | [minilife](ideas/49-minilife.md) | C | A cellular automaton explorer in the terminal | Golly |
| 50 | [miniphys](ideas/50-miniphys.md) | C++ | A 2D rigid body physics sandbox with a native window | Box2D demos |
