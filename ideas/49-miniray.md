# 49. miniray

A ray tracer that renders scenes to image files.

- **Language:** C++
- **Group:** Media and science
- **Compare with:** POV-Ray
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the C++ toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Spheres and a camera to an image.
3. Lighting and shadows.
4. Reflection and refraction.
5. Triangles and loading a mesh.
6. An acceleration tree.
7. Bug round: no new features. Use it on real inputs, compare with POV-Ray, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Textures, soft shadows, several threads.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
