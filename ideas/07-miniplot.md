# 07. miniplot

A native chart viewer for data files.

- **Language:** Python
- **Group:** Desktop apps
- **Compare with:** gnuplot
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Python toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Read CSV and draw a line chart.
3. Axes, ticks and labels.
4. Bar and scatter charts.
5. Several series, legend, colours.
6. Zoom and pan, export PNG and SVG.
7. Bug round: no new features. Use it on real inputs, compare with gnuplot, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. A script mode that renders with no display.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
