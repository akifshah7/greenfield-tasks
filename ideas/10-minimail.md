# 10. minimail

A native mail reader for local mailbox files.

- **Language:** Go
- **Group:** Desktop apps
- **Compare with:** Thunderbird (offline)
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Go toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Read an mbox file and list messages.
3. Show a message with headers.
4. Attachments and encodings.
5. Threads and sorting.
6. Search with an index.
7. Bug round: no new features. Use it on real inputs, compare with Thunderbird (offline), fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Compose to a drafts folder, several mailboxes.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
