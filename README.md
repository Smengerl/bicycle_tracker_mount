
# GPS Tracker Mount for Bicycle Saddle

[![3D Printing](https://img.shields.io/badge/3D_printing-STL-green)](#)
[![License](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](http://creativecommons.org/licenses/by-sa/4.0/)

<img src="./print/saddle_1.jpg" alt="GPS tracker mount installed under a bicycle saddle" width="480" />

A 3D-printed GPS tracker mount for installation underneath most common bicycle saddles.

## Table of Contents

- [Overview](#overview)
- [3D-printed Parts](#3d-printed-parts)
- [Standard Hardware](#standard-hardware)
- [Assembly](#assembly)
- [Development](#development)
- [License](#license)
- [Authors](#authors)

## Overview

Very simple mount for inexpensive GPS trackers for installation on a bicycle saddle. Consists of only two parts and 4 screws, and can be printed and assembled in just a few minutes.

![Assembly overview](./print/zsb/full.png)

| Example 1 | Example 2 | Example 3 |
| --------- | --------- | --------- |
| <img src="./print/saddle_1.jpg" width="320" alt="Mount under saddle, example 1"> | <img src="./print/saddle_2.jpg" width="320" alt="Mount under saddle, example 2"> | <img src="./print/saddle_3.jpg" width="320" alt="Mount under saddle, example 3"> |

## 3D-printed parts

Refer to the `print/stl/` and `print/png/` folders for all printable parts and preview images.

| Filename                           | Thumbnail                                                                            | Required | Notes |
| ---------------------------------- | -------------------------------------------------------------------------------------| -------- | ------|
| `./print/stl/lower_part.stl`          | <img src="./print/png/lower_part.png" alt="Lower half" width="300"/> | 1        |       |
| `./print/stl/upper_part.stl`          | <img src="./print/png/upper_part.png" alt="Upper half" width="300"/> | 1        |       |

### Print time and material

**Slicer settings:** Bambu Studio, printer Bambu Lab H2D 0.4 mm nozzle, process *0.20mm Standard @BBL H2D* (2 walls, 5 top / 3 bottom layers), textured PEI plate, one part per plate. PETG, 15 % grid infill, no supports.

The STL files are already turned into print orientation: load them as they are (the picture shows each part on the bed). Times and weights are slicer estimates, not measured prints.

**Mount**

| Part | On the print bed | Qty | Orientation | Time each | Weight each |
| ---- | ---------------- | --- | ----------- | --------- | ----------- |
| `lower_part.stl` | <img src="print/png/lower_part.png" width="200"/> | 1 | as loaded | 15 min | 2.9 g |
| `upper_part.stl` | <img src="print/png/upper_part.png" width="200"/> | 1 | as loaded | 15 min | 2.8 g |
| **Total** | | | | **30 min** | **6 g** |

## Standard hardware

- 4 M3*8mm cylinder head screws
- Compatible GPS tracker: [the tracker this mount was designed for](https://de.aliexpress.com/item/1005009320220018.html)

## Assembly

Place the tracker in the lower shell, hold it against the steel rails of the saddle, and then screw the upper part to the underside using the cylinder head screws.

<img src="./print/assembly.gif">

## Development

Contributions are welcome.  
See `CONTRIBUTING.md` for details and follow the `CODE_OF_CONDUCT.md` when contributing.

All .stl, .png, and assembly pictures are automatically exported via my Fusion add-in, see [here](https://github.com/smengerl/fusion-exporter)

## License

This project is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0) — see `LICENSE.txt` for details or visit <http://creativecommons.org/licenses/by-sa/4.0/>

## Authors

- Simon Gerlach <https://github.com/Smenger>

---

If something in this README is missing or unclear, please open an issue in the repository so the instructions can be improved.
