
# Bluetooth Tracker Mount for Bicycle Saddle

[![3D Printing](https://img.shields.io/badge/3D_printing-STL-green)](#)
[![License](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](http://creativecommons.org/licenses/by-sa/4.0/)

**Out of sight, never out of mind.** A slim holder that clamps a Bluetooth tracker between the rails of your saddle, so your bike shows up in Google's Find Hub. Two printed parts, four screws, about half an hour on the printer.

<img src="./print/gallery/hero.jpg" alt="Tracker mount clamped to two saddle rails" width="820" />

*Rendering, shown upside down: on the bike the screws face the ground.*

## Table of Contents

- [Overview](#overview)
- [Inside](#inside)
- [On the bike](#on-the-bike)
- [3D-printed Parts](#3d-printed-parts)
- [Standard Hardware](#standard-hardware)
- [Assembly](#assembly)
- [Development](#development)
- [License](#license)
- [Authors](#authors)

## Overview

A very simple mount for inexpensive round Bluetooth trackers. It sits under the saddle where nobody looks, needs no drilling or glue and is removed again with a screwdriver.

- **🕵️ Discreet** - Hidden between the saddle rails
- **🧩 Simple** - Two parts and four screws
- **🖨️ Quick to print** - No supports, about half an hour and 6 g of PETG
- **🔧 Tolerant** - Fits round rails about 49 to 59 mm apart, they need not be parallel

## Inside

The tracker is held in a sandwich: part A lies on the rails from above, part B closes it from below and the screws pull both together.

<img src="./print/gallery/exploded.jpg" alt="Exploded view: part A, the rails, the tracker, part B and four screws" width="820" />

*From bottom to top: part A, rails, tracker, part B and the screws.*

## On the bike

| | | |
| --- | --- | --- |
| <img src="./print/saddle_1.jpg" width="270" alt="Mount under the saddle, example 1"> | <img src="./print/saddle_2.jpg" width="270" alt="Mount under the saddle, example 2"> | <img src="./print/saddle_3.jpg" width="270" alt="Mount under the saddle, example 3"> |

> [!NOTE]
> In December 2026 the four screw holes moved outwards to make the walls around them thicker (at least 0.8 mm instead of 0.2 mm). Parts from before and after this change do not fit together, so always print both. The photos still show the earlier shape. The new shape has not been test printed yet.

## 3D-printed parts

Print one of each. The STL files are already turned into print orientation: load them as they are (the picture shows each part on the bed).

| Part | On the print bed | Notes | Print time | Weight |
| ---- | ---------------- | ----- | ---------- | ------ |
| [`part_A.stl`](print/stl/part_A.stl) | <img src="print/png/part_A.png" alt="Part A" width="200"/> | Saddle side, above the rails. Screw holes 2.7 mm, the screws cut into them | 15 min | 3.1 g |
| [`part_B.stl`](print/stl/part_B.stl) | <img src="print/png/part_B.png" alt="Part B" width="200"/> | Ground side, below the rails. Screw holes 3.6 mm with a 7 mm recess for the heads | 16 min | 3.1 g |
| **Total** | | | **31 min** | **6 g** |

**Slicer settings:** Bambu Studio, printer Bambu Lab H2D 0.4 mm nozzle, process *0.20mm Standard @BBL H2D* (2 walls, 5 top / 3 bottom layers), textured PEI plate, one part per plate. PETG, 15 % grid infill, no supports. Times and weights are slicer estimates, not measured prints.

## Standard hardware

- 4 × M3×8 mm screws. They reach about 4.3 mm into part A and end about 0.4 mm before its outer face, so do not use longer ones. The head type does not matter: cylinder head screws work, button head screws sit flatter.
- Screwdriver or hex key matching the screws (2.5 mm for cylinder head, 2 mm for button head)
- About 6 g PETG
- A round Bluetooth tracker for Google Find My Device, up to about 37.5 mm in diameter and 7 mm thick ([the one this mount was designed for](https://de.aliexpress.com/item/1005009320220018.html))

## Does it fit your saddle?

Calculated from the model, only the author's saddle has been tried:

| | |
| --- | --- |
| Rail diameter | 7 mm round rails (the closed groove is 7.4 mm high) |
| Distance between the rails, centre to centre, at the mount | about 49 to 59 mm |
| Rail angle | rails need not be parallel. Up to about 15° off the groove on each side if the rails are 54 to 55 mm apart, less towards the limits (about 7° at 51 mm, 11° at 57 mm, 1 to 2° at 49 and 59 mm) |
| Tracker pocket | 38 mm diameter, 7.4 mm high |

## Assembly

| Tracker in part A, part B removed | Mounted, seen from below the saddle |
| --- | --- |
| <img src="./print/gallery/open.jpg" width="400" alt="Tracker lying in part A between the rails"> | <img src="./print/gallery/mounted.jpg" width="400" alt="Mount on the rails seen from below"> |

1. Lay part A onto the two rails from above, with the rails in its grooves.
2. Put the tracker into part B.
3. Hold part B with the tracker against part A from below.
4. Insert the four screws from below through part B and screw them into part A.
5. Turn the screws in slowly and straight, they cut their own thread into the 2.7 mm holes. Then tighten gently and crosswise, and stop as soon as the two parts touch: the wall around the holes is only about 1 mm thick.

<img src="./print/assembly.gif" alt="Animation of the assembly">

## Development

Contributions are welcome.  
See `CONTRIBUTING.md` for details and follow the `CODE_OF_CONDUCT.md` when contributing.

The STL files and part pictures are exported with my Fusion add-in, see [here](https://github.com/smengerl/fusion-exporter); the gallery renderings come from [`print/render_gallery.py`](print/render_gallery.py).

## License

This project is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0) — see `LICENSE.txt` for details or visit <http://creativecommons.org/licenses/by-sa/4.0/>

## Authors

- Simon Gerlach <https://github.com/Smengerl>

---

If something in this README is missing or unclear, please open an issue in the repository so the instructions can be improved.
