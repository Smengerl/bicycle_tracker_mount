
# Bluetooth Tracker Mount for Bicycle Saddle

[![3D Printing](https://img.shields.io/badge/3D_printing-STL-green)](#)
[![License](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](http://creativecommons.org/licenses/by-sa/4.0/)

<img src="./print/saddle_1.jpg" alt="Tracker mount installed under a bicycle saddle" width="480" />

A 3D-printed mount for a Bluetooth tracker (Google Find My Device / Find Hub) underneath a bicycle saddle with round rails.

## Table of Contents

- [Overview](#overview)
- [3D-printed Parts](#3d-printed-parts)
- [Standard Hardware](#standard-hardware)
- [Assembly](#assembly)
- [Development](#development)
- [License](#license)
- [Authors](#authors)

## Overview

Very simple mount for inexpensive Bluetooth trackers for installation on a bicycle saddle. Consists of only two parts and 4 screws, and can be printed and assembled in just a few minutes.

![Assembly overview](./print/rendering/iso.png)

*The overview shows the screws on top to make the construction easier to see. On the saddle the mount sits the other way up, so that the screws can be reached from below the saddle.*

| Example 1 | Example 2 | Example 3 |
| --------- | --------- | --------- |
| <img src="./print/saddle_1.jpg" width="320" alt="Mount under saddle, example 1"> | <img src="./print/saddle_2.jpg" width="320" alt="Mount under saddle, example 2"> | <img src="./print/saddle_3.jpg" width="320" alt="Mount under saddle, example 3"> |

> [!NOTE]
> In December 2026 the four screw holes moved outwards to make the walls around them thicker (at least 0.8 mm instead of 0.2 mm). Parts from before and after this change do not fit together, so always print both. The photos still show the earlier shape. The new shape has not been test printed yet.

## 3D-printed parts

Refer to the `print/stl/` and `print/png/` folders for all printable parts and preview images.

| Filename                           | Thumbnail                                                                            | Required | Notes |
| ---------------------------------- | -------------------------------------------------------------------------------------| -------- | ------|
| `./print/stl/part_A.stl` | <img src="./print/png/part_A.png" alt="Part A" width="300"/> | 1 | Saddle side, above the rails. Screw holes 2.7 mm, the screws cut into them |
| `./print/stl/part_B.stl` | <img src="./print/png/part_B.png" alt="Part B" width="300"/> | 1 | Ground side, below the rails. Screw holes 3.6 mm with a 7 mm recess for the heads |

### Print time and material

**Slicer settings:** Bambu Studio, printer Bambu Lab H2D 0.4 mm nozzle, process *0.20mm Standard @BBL H2D* (2 walls, 5 top / 3 bottom layers), textured PEI plate, one part per plate. PETG, 15 % grid infill, no supports.

The STL files are already turned into print orientation: load them as they are (the picture shows each part on the bed). Times and weights are slicer estimates, not measured prints.

**Mount**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `part_A.stl` | <img src="print/png/part_A.png" width="200"/> | 1 | as loaded | 15 min | 3.1 g |
| `part_B.stl` | <img src="print/png/part_B.png" width="200"/> | 1 | as loaded | 16 min | 3.1 g |
| **Total** | | | | **31 min** | **6 g** |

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
| <img src="./print/rendering/open.png" width="400" alt="Tracker lying in part A"> | <img src="./print/rendering/mounted.png" width="400" alt="Mount on the rails seen from below"> |

1. Lay part A onto the two rails from above, with the rails in its grooves.
2. Put the tracker into part B.
3. Hold part B with the tracker against part A from below.
4. Insert the four screws from below through part B and screw them into part A.
5. Turn the screws in slowly and straight, they cut their own thread into the 2.7 mm holes. Then tighten gently and crosswise, and stop as soon as the two parts touch: the wall around the holes is only about 1 mm thick.

<img src="./print/assembly.gif" alt="Animation of the assembly">

## Development

Contributions are welcome.  
See `CONTRIBUTING.md` for details and follow the `CODE_OF_CONDUCT.md` when contributing.

All .stl, .png, and assembly pictures are automatically exported via my Fusion add-in, see [here](https://github.com/smengerl/fusion-exporter)

## License

This project is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0) — see `LICENSE.txt` for details or visit <http://creativecommons.org/licenses/by-sa/4.0/>

## Authors

- Simon Gerlach <https://github.com/Smengerl>

---

If something in this README is missing or unclear, please open an issue in the repository so the instructions can be improved.
