# Bluetooth Tracker Mount

## Keep the print files up to date

The files in `print/stl`, `print/png` and `print/zsb/full.png` are generated from the Fusion design `Tracker_Halter_2`
(project `gps_tracker_sattelhalter`) with the [AutoExporter](https://github.com/Smengerl/fusion-exporter), expected next to
this repository. Never edit them by hand.

**Whenever a part changes in Fusion, export again** and commit the result.

With `Tracker_Halter_2` open and active in Fusion, run from the root of this repository:

```bash
../fusion-exporter/fusion_export.py --doc Tracker_Halter_2 export --out print \
    --width 800 --height 600 --visual shaded_edges --referenced
```

```bash
rm print/stl/Innensechskant* print/png/Innensechskant*
```

`--referenced` puts the screws into `full.png`, but also exports them as a part (with a "no print bed face" warning).
The second command removes those two files.

Expected result: `part_A` and `part_B` as STL and picture, plus `print/zsb/full.png` with the four screws.

The same export in the dialog: **Export all parts to print**, chapter *Pictures*: width 800, height 600,
visualization *Shaded, visible edges*, *Transparent background* off.

### Settings kept in the Fusion design

Check them if the result differs (`fusion_export.py --doc Tracker_Halter_2 parts`):

- `part_A` and `part_B` have a print bed face (`mark`).
- `_Tracker`, `_Stange` and the group `tracker_body` are excluded from print (`exclude`).
- `full.png` shows the visible parts from the current view: set an isometric view and zoom to fit before exporting.

`print/png/tracker_body.png` and `print/zsb/tracker_body.png` are left over from an earlier exporter and are not regenerated.

### After the export

- Look at the pictures. A pale transparent area or dashed lines are a Fusion display error: close the design without saving, open it again and repeat.
- Check `git diff --stat`. If an STL changed, slice it again and update weight and print time in `README.md`.
- The design is kept read-only (limit of 10 editable documents). If you unlock it for a change, save and lock it again.
