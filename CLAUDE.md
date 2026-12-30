# Bluetooth Tracker Mount

## Where the files come from

| Files | Source |
| ----- | ------ |
| `print/stl`, `print/png/part_*.png`, `print/zsb/full.png`, `print/rendering` | Fusion design `Tracker_Halter_2` (project `gps_tracker_sattelhalter`), [AutoExporter](#exporting-the-print-files) |
| `print/gallery` (pictures in the README) | Fusion design `Tracker_Halter_2`, [`print/render_gallery.py`](#gallery-renderings) |
| `print/assembly.gif` | Fusion design `Tracker_Halter_2`, storyboard `Montage` in the workspace *Animation*, [video](#assembly-animation) |
| `print/full_export.f3z` | Fusion design `Tracker_Halter_2`, [archive](#fusion-archive) |
| `print/saddle_*.jpg` | photos |
| `print/png/tracker_body.png`, `print/zsb/tracker_body.png` | left over from an earlier exporter, not regenerated and not used |

After a change of the design, renew all files that come from it.

## Exporting the print files

The files are generated with the [AutoExporter](https://github.com/Smengerl/fusion-exporter), expected next to this
repository. Never edit them by hand.

With `Tracker_Halter_2` open and active in Fusion, show the view `iso`, then run from the root of this repository:

```bash
../fusion-exporter/fusion_export.py --doc Tracker_Halter_2 export --out print \
    --width 800 --height 600 --visual shaded_edges --no-zsb \
    --render-width 842 --render-height 632
```

Expected result: `part_A` and `part_B` as STL and picture, `print/zsb/full.png` and the renderings `iso`, `mounted`, `open`.

### Settings in the Fusion design

- `part_A` and `part_B` have a print bed face and the material `PETG`. A new material also resets the colour.
- Excluded from print: `_Tracker`, `_Bluetooth tracker`, `_Stange` and the group `tracker_body`.
- The mount is derived from the body in `_Tracker` (36 x 7.75 mm, larger than the pocket is high): keep it, but hidden. The visible
  tracker is `_Bluetooth tracker`: 36 mm from the design, 7 mm thick as in `README.md`, print on it from the photos. Not measured.
- The bodies `_ohr_links` and `_ohr_rechts` are hidden left overs and not part of the mount.
- Named views (`fusion_export.py --doc Tracker_Halter_2 views`): `iso`, `mounted` (from below, as on the saddle), `open` (without
  `part_B` and screws).

### After the export

- Look at the pictures, then check `git diff --stat`. A pale slanted veil over a picture is a Fusion display error:
  close the design without saving, open it again and repeat.
- Compare the screws in `README.md` with `fusion_export.py --doc Tracker_Halter_2 bom` (4 x M3x8).
- If an STL changed, slice it again and update weight and print time in `README.md`.
- The design is kept read-only (limit of 10 editable documents). If you unlock it for a change, save and lock it again.

## Assembly animation

`print/assembly.gif` is the storyboard `Montage` of the design (8 s, 800 x 600), published as a video and converted to GIF.

1. Open `Tracker_Halter_2`, switch to the workspace *Animation* and activate the storyboard `Montage`. `Drehbuch1` is the old
   one with the hidden `_Tracker`.
2. Switch view recording **on** (*View*), otherwise the video ignores the camera moves. While it is on, do not zoom, pan or
   orbit: each move is recorded.
3. *Publish > Publish Video*: current storyboard, 800 x 600. Save as MP4 on the computer, outside this repository.
4. Convert it from the root of this repository, with the path of the video instead of `mount.mp4`:

   ```bash
   ffmpeg -y -i mount.mp4 -vf "fps=12.5,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" -loop 0 print/assembly.gif
   ```

5. Close the design without saving.

## Fusion archive

`print/full_export.f3z` is the complete design including the linked screws. Save the design first, wait until the upload is
finished, then *File > Export*, type *f3z*, on the computer. If the file is empty, export again.

## Gallery renderings

`print/render_gallery.py` renders the README pictures with Fusion's local renderer (a few minutes). Run it after a change
that shows: open `Tracker_Halter_2` read-only and without unsaved changes, run the script in Fusion (MCP or *Scripts and
Add-Ins*), then close the design **without saving**. Camera angles and exploded offsets are at the top of the script.
`print/rendering` still comes from the AutoExporter and is not shown in the README.
