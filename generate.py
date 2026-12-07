import os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
# name | language | group | what it is | reference to compare with | six feature milestones (2-6, 9)
RAW = """
minisheet|Rust|Desktop apps|A native spreadsheet with its own formula engine|LibreOffice Calc|Grid, formula bar and a script mode for checks;Functions, ranges and Excel-style errors;Save, open, CSV import and export;Insert and delete rows and columns, copy and paste;Undo and redo, selection, column resize;Number formats, sorting, freeze panes
minipaint|C++|Desktop apps|A native pixel paint program|MS Paint|Canvas, pencil and colours;Lines, rectangles, ellipses, fill;Save and open PNG written by hand;Selection, move, copy and paste;Undo and redo, zoom;Layers and a script mode that draws with no window
minidraw|Rust|Desktop apps|A native vector drawing app|Inkscape|Canvas with rectangles, ellipses and lines;Select, move, resize, rotate;Paths with curves;Fill, stroke, order, grouping;Save and open SVG, undo and redo;Text objects, align and distribute, export PNG
miniwrite|C++|Desktop apps|A native rich text editor|WordPad|Window with typing, caret and selection;Bold, italic, fonts, sizes;Paragraph alignment, lists;Save and open its own format and RTF;Undo and redo, find and replace;Images in the text, print to PDF
minicode|Rust|Desktop apps|A native code editor with tabs|Notepad++|Open, edit and save a file;Tabs and a file tree;Syntax colouring for three languages;Find in file and in folder;Undo history, multiple cursors;Very large files, line endings and encodings
minimd|Go|Desktop apps|A native Markdown editor with live preview drawn by its own renderer|Typora|Editor pane and a parsed preview;Headings, lists, emphasis, links;Code blocks and tables;Images and scroll sync;Export to PDF;Outline panel, themes, spell-check hooks
miniplot|Python|Desktop apps|A native chart viewer for data files|gnuplot|Read CSV and draw a line chart;Axes, ticks and labels;Bar and scatter charts;Several series, legend, colours;Zoom and pan, export PNG and SVG;A script mode that renders with no display
minipdf|C++|Desktop apps|A native PDF viewer with its own parser|Evince|Parse the file structure and list pages;Draw text;Draw vector shapes and images;Page navigation, zoom, continuous scroll;Text search and selection;Outline panel, compressed streams, damaged files
miniimg|Rust|Desktop apps|A native image viewer and editor with its own decoders|IrfanView|Decode and show PNG;Decode JPEG;Zoom, pan, next and previous in a folder;Crop, rotate, resize;Brightness, contrast, filters;Save in both formats, batch convert
minimail|Go|Desktop apps|A native mail reader for local mailbox files|Thunderbird (offline)|Read an mbox file and list messages;Show a message with headers;Attachments and encodings;Threads and sorting;Search with an index;Compose to a drafts folder, several mailboxes
minidiffview|Rust|Desktop apps|A native side-by-side file and folder compare app|Meld|Two files side by side with changes marked;Its own diff engine;Move changes left and right, save;Folder compare;Three-way merge;Ignore rules, word-level changes, big files
minihexwin|C++|Desktop apps|A native hex editor with structure templates|HxD|View a file in hex and text;Edit, insert, delete, save;Search bytes and text;Undo and redo, very large files;Templates that name fields in a file;Compare two files, checksums panel
minifiles|Rust|Desktop apps|A native two-pane file manager|Total Commander|List a folder, move around;Two panes, copy and move with progress;Delete, rename, new folder;Preview pane for text and images;Sorting, filters, search in folder;Archives opened as folders, bulk rename
miniterm|C|Desktop apps|A native terminal emulator|xterm|Window that runs a shell and shows output;Cursor movement and colours;Scrollback and selection;Alternate screen, full-screen programs;Resize, Unicode, wide characters;Tabs, font settings, speed on heavy output
minisynth|C++|Desktop apps|A native software synthesizer with a piano roll|a simple tracker|Sine wave to a WAV file;Oscillators and envelopes;A note sequencer;Piano roll window;Filters and effects;Several tracks, save and open songs, live playback
minicad|Rust|Desktop apps|A native 2D drafting app with exact dimensions|LibreCAD|Lines and circles by coordinates;Snap to points and grid;Trim, extend, offset;Layers and line styles;Dimensions and text;Save and open DXF, print to PDF
minigantt|Go|Desktop apps|A native project planner with a Gantt chart|GanttProject|Task list with dates;Chart drawn from the tasks;Dependencies and automatic scheduling;Working days and holidays;Critical path, progress;Save and open, export PDF and CSV
minimap|C++|Desktop apps|A native viewer for map data files|QGIS (tiny subset)|Read a GeoJSON file and draw shapes;Pan and zoom;Projections;Styles by attribute, labels;Layers panel, attribute table;Shapefile reading, measuring distances
minidb|Rust|Data and storage engines|A small SQL database engine|SQLite|Create, insert, update, delete, select;Data kept on disk, safe after a crash;Indexes, joins, grouping, query plans;Transactions and several processes at once;A full-screen terminal interface;Compaction and old file formats
minikv|Go|Data and storage engines|An embedded key-value store with a log-structured file|Bitcask|Put, get, delete in memory;Append-only data file and recovery;Hint files and fast start;Compaction;Range scans with an ordered index;Batches, checksums, several readers
minilsm|Rust|Data and storage engines|An LSM-tree storage engine|LevelDB|Memtable and write-ahead log;Sorted table files;Levels and compaction;Bloom filters and a block cache;Snapshots and iterators;Compression, recovery after a kill at any point
minibtree|C|Data and storage engines|A B+tree index library on disk pages|LMDB|Pages and a page cache;Insert and search;Splits;Delete and merges;Range cursors;Copy-on-write transactions, a checker for damaged files
minicolumn|C++|Data and storage engines|A column store that answers analytic queries|DuckDB (tiny subset)|Load CSV into typed columns;Filter and project;Aggregates and group by;Encodings: dictionary and run length;Vectorised execution;Joins, sorting, files bigger than memory
minisearch|Rust|Data and storage engines|A full-text search engine library|Lucene (tiny subset)|Tokenise and build an inverted index;Queries with and, or, not;Ranking;Phrases and prefix search;Incremental update, segments and merges;Snippets, index read from disk on demand
minitsdb|Go|Data and storage engines|A time series database engine|InfluxDB (tiny subset)|Write and read points;Compression of timestamps and values;Queries over a time range;Aggregation in windows;Retention and downsampling;Tags with an index, recovery after a crash
minigraphdb|Rust|Data and storage engines|A graph database with a small query language|Neo4j (tiny subset)|Nodes and edges in memory;A pattern query language;Storage on disk;Indexes on properties;Shortest path and traversals;Transactions, query plans
minicache|C|Servers and daemons|An in-memory cache server speaking the Redis protocol|Redis|GET and SET over a socket;Expiry;Lists and hashes;Many clients with an event loop;Snapshots to disk;Memory limits with eviction, pipelining
minimq|Go|Servers and daemons|A message queue broker with its own binary protocol|RabbitMQ (tiny subset)|Publish and consume over a socket;Queues kept on disk;Acknowledgements and redelivery;Topics and routing;Consumer groups;Back-pressure, dead letters, recovery after a kill
minidns|Rust|Servers and daemons|A DNS server and resolver|BIND and dig|Parse and build DNS packets;Answer from a zone file;Recursive lookups against local test servers on the loopback address;Caching with TTLs;TCP fallback and big answers;Wildcards, CNAME chains, negative caching
minismtp|Go|Servers and daemons|A mail server that receives and stores mail|Postfix (receive only)|Accept a message over SMTP;Mailboxes on disk;Size limits, several recipients;A POP3 side to read the mail;Queues and retries for relaying;Header parsing, logs, protocol error handling
miniraft|Go|Servers and daemons|A replicated key-value service using Raft|etcd (tiny subset)|One node with a log;Leader election;Log replication;A key-value state machine with a client;Snapshots and log trimming;Membership changes, a test harness that drops messages
minisched|Rust|Servers and daemons|A job scheduler daemon with a control client|systemd timers|Job definitions and next run times;Run jobs and capture output;Overlap rules and timeouts;A control client: list, run now, disable;Dependencies between jobs;Missed runs after downtime, time zones
minisync|Rust|Servers and daemons|A two-way folder sync daemon, tested between two instances on one machine|Syncthing (tiny subset)|Scan a folder into an index;Send whole files to a peer;Block-level deltas;Two-way sync and conflicts;Watching for changes;Resume after disconnect, ignore rules
miniftp|C|Servers and daemons|An FTP server|vsftpd|Login and list a folder;Download and upload;Passive and active modes;Users and a locked root folder;Resume and rename, delete;Many clients, limits, logs
minilisp|C|Languages and compilers|A Scheme-style Lisp interpreter|Scheme|Reader and printer;Arithmetic and define;Lambdas and closures;Lists, let, cond, strings;Tail calls and garbage collection;Macros, error messages with locations
minilua|Rust|Languages and compilers|An interpreter for a Lua-like scripting language|Lua|Lexer and expressions;Variables, if, while, for;Functions and closures;Tables;A bytecode compiler and virtual machine;String library, metatables, error handling
minicc|C|Languages and compilers|A compiler for a small subset of C to x86-64 assembly|gcc|Integer expressions to assembly;Variables and statements;Functions and calls;Pointers and arrays;Structs, strings, globals;A small preprocessor, compiling its own test programs
miniml|Rust|Languages and compilers|A small typed functional language with type inference|OCaml (tiny subset)|Parser and evaluator for expressions;Functions and let;Type inference;Data types and pattern matching;Modules and a standard library;Compile to bytecode, good type errors
minijit|C++|Languages and compilers|A JIT compiler for a small expression language|LuaJIT (the idea, not the size)|Interpreter for the language;Emit machine code for arithmetic;Variables and branches;Loops and calls;Register allocation;Fall back to the interpreter, benchmarks
miniwasm|Go|Languages and compilers|A WebAssembly interpreter that runs .wasm files natively|wasmtime|Parse the binary format;Run integer instructions;Control flow and calls;Memory and globals;Floats, tables, imports;Validation, a host interface for files
miniprolog|C|Languages and compilers|A Prolog interpreter|SWI-Prolog|Parse terms and clauses;Unification;Backtracking search;Lists and arithmetic;Cut and negation;Built-in predicates, first-argument indexing
miniregex|Rust|Languages and compilers|A regular expression engine library|RE2|Literals, dot and star with backtracking;Classes, anchors, alternation, groups;Compile to an NFA, no blow-up;Captures;Lazy operators and counted repeats;A DFA fast path, Unicode classes
minishell|C|Systems|A Unix shell|bash|Run commands with arguments;Pipes and redirection;Variables, quoting, expansion;Job control and signals;if, while, for, functions;History, line editing, globbing
minimalloc|C|Systems|A memory allocator with a test harness|glibc malloc|malloc and free with a free list;Splitting and joining blocks;realloc and calloc, alignment;Size classes;Thread safety;A leak and overrun checker mode
minifs|C|Systems|A simple file system in a disk image, mountable through FUSE|ext2|Make an empty image;Create, read, list files;Folders;Delete and free space reuse;Large files with indirect blocks;A checker that finds and repairs damage
minibox|Go|Systems|A container runtime|runc (tiny subset)|Run a command in a new root folder;Namespaces for processes and mounts;Read-only binds and temp folders;Resource limits with cgroups;Images as layered folders;Clean-up after kills, exit code passing
minidbg|Rust|Systems|A debugger for native programs|gdb|Start a program and stop it;Breakpoints by address;Read registers and memory;Symbols and line numbers from debug info;Step over and into, backtraces;Watchpoints, attach to a running process
minikernel|C|Systems|A tiny operating system kernel that boots in an emulator|xv6|Boot and print to the screen;Interrupts and a timer;Memory paging;Processes and a scheduler;System calls and a user program;A simple file system and a shell
miniray|C++|Media and science|A ray tracer that renders scenes to image files|POV-Ray|Spheres and a camera to an image;Lighting and shadows;Reflection and refraction;Triangles and loading a mesh;An acceleration tree;Textures, soft shadows, several threads
minicodec|C|Media and science|An audio codec with encoder and decoder|FLAC|Read and write WAV;Linear prediction;Entropy coding of residuals;A file format with frames and seeking;Stereo decorrelation;Bit-exact round trips, checksums, streaming
"""
PRINCIPLES = '## The principles\n\nThese are the rules every project on this list follows. They matter more than the idea itself: a good idea run without them gives a poor result.\n\n### 1. Start from zero\n\nThe project begins as an empty repository that only builds. Nothing is copied in from an existing code base. The point is to see a whole product come into being, with every design choice made along the way and visible in the history.\n\n### 2. No web development\n\nNo websites, web apps, browser front ends or web servers as the product. The same goes for small command line utilities and games on this list. What is left is software with real internals: desktop apps, storage engines, servers, compilers, systems code.\n\n### 3. Small enough to finish, deep enough to matter\n\nEach project must reach a usable 1.0 in ten sittings. That rules out anything huge. It must also have enough depth that later work depends on early decisions, so a weak design shows up by milestone 6 or 7 as slow or tangled code.\n\n### 4. Plan all 10 milestones before any code\n\nThe ten milestones are written and agreed first. Without a plan the work drifts, and one sitting ends up doing three things while another does nothing. Each milestone gets one or two lines of goals, and the prompts are written from those lines.\n\n### 5. Milestone 1 is a discussion, not a build\n\nThe first sitting builds no features. The user and the agent go back and forth on the architecture: language, libraries, code layout, testing, and what the product will not do. The agent proposes and the user decides, disagreeing at least once. It ends with a design note, a feature checklist and an empty skeleton that builds.\n\n### 6. Build like a normal coding session\n\nMilestones 2 to 9 go the way real work goes: ask for one thing, try it, say what is wrong, ask for the next thing. The plan always includes one bug round, where the user reports problems found in use, and one milestone that is not about features, such as speed. Milestone 10 is clean-up and a first release.\n\n### 7. Loose prompts, one small ask at a time\n\nPrompts say what is wanted, never how to build it. They sound like a person typing at a keyboard: short, casual, one small request each. Each prompt is written only after reading the last reply and reacts to it. No pasted code, no step lists. Big bundled requests make a sitting slow and hide where the agent made its own choices.\n\n### 8. Each sitting starts fresh, so the notes live in the repository\n\nA new sitting remembers nothing of the earlier ones. Three files carry the project forward: `DESIGN.md` (decisions and reasons), `FEATURES.md` (the checklist, ticked as work is done) and `CHANGELOG.md` (one entry per sitting). The first prompt of a sitting points at them. The last prompt always asks for the same wrap-up: run all tests and fix failures, update the three files, give a short summary.\n\n### 9. Written from scratch\n\nThe main job of the project is written by hand. A database does not use a database library, and a spreadsheet does not use a formula library. Small helper libraries are fine, but they are chosen up front and fixed, because the work runs offline and nothing can be downloaded later.\n\n### 10. Everything happens offline\n\nThe machine has no internet while the work is done. The compiler, build tools, test tools, the fixed libraries and the reference tool are installed beforehand, and nothing can be downloaded later. No project needs an account, a key or a paid service. Servers and daemons on this list are built and tested on the loopback address, with their own test clients, so they need no outside network either. A prompt never asks to install or download anything.\n\n### 11. Results must be checkable\n\nEvery idea names an existing tool to compare against. Checks are real commands run on the final build, with the output compared to that tool where possible. Desktop apps need a script mode that runs with no window, so the same checks work on a server. Only what the prompts asked for is checked.\n\n### 12. Everything stays inside the project folder\n\nAll files, sample data and builds stay in the project folder, with throwaway files in a git-ignored `scratch/` folder kept small (tens of megabytes, not gigabytes). Build output, scratch files and tool folders are never committed. A recorded sitting cannot be replayed if the work leaned on files outside the folder.\n\n### 13. One commit per milestone\n\nAfter each sitting the project is pushed as one commit. The next sitting starts from a fresh clone of it. The history then reads as ten steps from empty to 1.0, and any step can be checked on its own.\n\n'
USING = '## Using a milestone\n\nEach project page has one table per milestone, with 10 proposed turns. Every row gives a prompt, when to use it, and what to check afterward on the actual build.\n\n- **Start with turn one.** It is an open request that says what someone wants to do and leaves the implementation choices to the agent. Then try the check beside it.\n- **Before the next turn, look at what happened.** Write down the input you tried, what you saw, and what you want changed.\n- **Read "When to use it" before picking the next row.** Turns two and seven each offer two rows for the same turn. Use the first when the check passed. Use the second, the repair row, when the check showed a problem, then run the failed check again.\n- **Your own observation beats the plan.** A different bug, an awkward interaction or a change of taste can make a better next prompt than the planned one. Spend the turn on what you saw and move the planned row later.\n- **Turn ten is the wrap-up.** It asks for the tests to be run, the notes files to be updated and a summary. Its check tells you whether the milestone is ready to save.\n\nThese tables are AI-authored planning examples. In a real run, the person at the keyboard writes the actual prompts from what they see first-hand, in their own words.\n\n'
ideas=[]
for line in RAW.strip().splitlines():
    name,lang,group,what,ref,ms=line.split("|"); ms=ms.split(";"); assert len(ms)==6,name
    ideas.append(dict(name=name,lang=lang,group=group,what=what,ref=ref,ms=ms))
assert len(ideas)==50, len(ideas)
os.makedirs(os.path.join(OUT,"ideas"),exist_ok=True)
import json
PROMPTS = json.load(open(os.path.join(OUT,"turns.json"))) if os.path.exists(os.path.join(OUT,"turns.json")) else {}
DUMP = []
for i,d in enumerate(ideas,1):
    m=d["ms"]
    stages=["Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.",
            m[0],m[1],m[2],m[3],m[4],
            "Bug round: no new features. Use it on real inputs, compare with %s, fix what differs."%d["ref"],
            "Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.",
            m[5],
            "Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0."]
    DUMP.append(dict(n=i,name=d["name"],lang=d["lang"],what=d["what"],ref=d["ref"],stages=stages))
    body=["# %02d. %s"%(i,d["name"]),"",d["what"]+".","",
          "- **Language:** "+d["lang"],"- **Group:** "+d["group"],"- **Compare with:** "+d["ref"],
          "- **Rule:** written from scratch; no library that already does the main job.",
          "- **Offline:** the whole build happens with no internet. Install the %s toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only."%d["lang"],"",
          "## Milestones","","One chat per milestone, 8 to 10 prompts each.",""]
    body+=["%d. %s"%(k,s if s.endswith(".") else s+".") for k,s in enumerate(stages,1)]
    ps=PROMPTS.get(d["name"])
    if ps:
        titles=[s.split(":")[0].split(";")[0].rstrip(".") for s in stages]
        anchor=lambda k,t: "#"+re.sub(r"[^a-z0-9 -]","",("%d %s"%(k,t)).lower()).replace(" ","-")
        body=body[:body.index("## Milestones")]
        body+=["**Milestones** — "+" · ".join("[%s](%s)"%(t,anchor(k,t)) for k,t in enumerate(titles,1)),"",
               "One chat per milestone, 10 turns each. [How to use a milestone](../README.md#using-a-milestone)",""]
        esc=lambda x: str(x).replace("|","\\|").replace("\n"," ").strip()
        for k,(s,t,rows) in enumerate(zip(stages,titles,ps),1):
            body+=["## %d. %s"%(k,t),"","**Goal.** "+(s if s.endswith(".") else s+"."),"",
                   "| Turn | When to use it | Proposed prompt | What to check afterward |","| --- | --- | --- | --- |"]
            body+=["| %s | %s | %s | %s |"%(r["turn"],esc(r["when"]),esc(r["prompt"]),esc(r["check"])) for r in rows]
            body.append("")
    open(os.path.join(OUT,"ideas","%02d-%s.md"%(i,d["name"])),"w").write("\n".join(body).rstrip()+"\n")
if os.environ.get("DUMP_IDEAS"): json.dump(DUMP,open(os.environ["DUMP_IDEAS"],"w"),indent=1)
r=["# greenfield-tasks","",
   "Fifty greenfield tasks: small projects to build from an empty folder with a coding agent, one milestone per chat.","",
   "- None of them is a web project, a command line utility or a game: they are native desktop apps, storage engines, servers and daemons, languages and compilers, systems software, and media and science programs.",
   "- Each one has an existing tool to compare its behaviour with.",
   "- Each one has its own page under `ideas/` with 10 milestones and a table of 10 proposed turns for each: 100 turns per project, 5,000 in all.",
   "- They are sized to work offline: everything is written from scratch with a small, fixed set of libraries.","",
   *PRINCIPLES.split("\n"),
   *USING.split("\n"),
   "## How each project is laid out","",
   "Every project follows the same 10 steps:","",
   "1. Plan and architecture (discussion, no features)",
   "2. to 6. Five feature milestones",
   "7. Bug round against the reference tool",
   "8. Speed",
   "9. One more feature milestone",
   "10. Clean-up and 1.0","",
   "## The list",""]
groups=[]
for d in ideas:
    if d["group"] not in groups: groups.append(d["group"])
for g in groups:
    r+=["### "+g,"","| # | Project | Language | What it is | Compare with |","|---|---|---|---|---|"]
    for i,d in enumerate(ideas,1):
        if d["group"]==g: r.append("| %d | [%s](ideas/%02d-%s.md) | %s | %s | %s |"%(i,d["name"],i,d["name"],d["lang"],d["what"],d["ref"]))
    r.append("")
open(os.path.join(OUT,"README.md"),"w").write("\n".join(r))
from collections import Counter
print(Counter(d["lang"] for d in ideas), Counter(d["group"] for d in ideas))
