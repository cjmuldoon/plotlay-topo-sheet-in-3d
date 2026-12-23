# Wilpena Pound: a topo sheet over the ground it maps

Geoscience Australia's 1:250,000 topographic sheet laid over the shape of the ground at Ikara (Wilpena Pound), in South Australia's Flinders Ranges, in [Plotlay](https://www.getplotlay.com)'s 3D view. **Live version, with the video:** [getplotlay.com/showcase/topo-sheet-in-3d](https://www.getplotlay.com/showcase/topo-sheet-in-3d/)

![The sheet laid over the ranges of Wilpena Pound, seen from the south, heights drawn twice as tall](visuals/3d-hero.jpg)

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=topo-sheet-in-3d&as=client)

## The numbers

| Place | Printed on the sheet | In the height data | As the park gives it |
|---|---:|---:|---:|
| St Mary Peak, Ngarri Mudlanha | 1,168 m | 1,154 m | 1,171 m |
| Point Bonney | 1,132 m | 1,121 m | |
| Middle of the floor | | about 590 m | |
| Pound Gap | | about 550 m | |
| Plain west of the ranges | 215 m (spot height) | about 220 m | |

National Parks and Wildlife Service South Australia gives the Pound, with its ranges, as about 17 km long and 8 km wide, and its level floor as about 8 km by 4 km.

The height data reads 14 m under the sheet at St Mary Peak. Each value stands for a patch of ground about 30 m across, so a narrow crest is averaged with the slopes beside it. The highest point in the data is about 30 m from the spot the sheet marks.

![West to east through the middle of the Pound](visuals/section.png)

If water filled the Pound it would spill first to the north-east, at Pound Gap (also called Wilpena Gap), where Wilpena Creek runs through the ring.

![The highest ground by bearing from the middle of the Pound](visuals/ring.png)

## How it was made

Every step is in the Plotlay app. An AI agent does the same through Plotlay's connector with `place_in_3d`, `import_file`, `set_ground_drawing_3d`, `set_ground_3d`, `ground_heights`, `set_ground_labels_3d`, `make_tour`, `tour_video` and `sheet_on_table`.

1. **The place.** Any place in 3D as a landscape, 15 km round 31.558 S, 138.572 E, Paper.
2. **The sheet.** Parachilna SH54-13, found in Geoscience Australia's AUSTopo index. `scripts/get_sheet.sh` downloads the GeoPDF; it is not copied here (17 MB). Overlay, Drawing or image file, and Part for the 3D place. It lands where its own map information says (GDA2020 / MGA zone 54).
3. **On the ground.** In 3D, Show: the sheet beside Then and now, Whole drawing, and Heights x2.
4. **The figures.** More, Ground heights, with It is a ring ticked, reads the floor, the crest and the lowest way out. `python3 scripts/figures.py` reads the same terrain tiles and writes `data/numbers.json`. `notebook.ipynb` shows them.
5. **The video.** Tour, New tour from this view, then 3D video.
6. **On a table.** More, Map on a table, for the AR model.

## Files

| File | What |
|---|---|
| `data/numbers.json` | Every figure read from the heights: peaks, floor, ring by bearing, the lowest way out |
| `data/places.csv`, `data/ring_by_bearing.csv`, `data/heights_250m.csv` | The places and their heights, the ring every 5 degrees, the ground every 250 m |
| `powerbi/README.md` | A Power BI guide: loading the tables, two pictures, the measures and what they read |
| `scripts/get_sheet.sh` | Downloads the sheet from Geoscience Australia |
| `scripts/heights.py`, `scripts/figures.py`, `scripts/tables.py` | The terrain tiles to `numbers.json` and the tables (Python, numpy, Pillow) |
| `notebook.ipynb` | The comparison with the sheet, the ring by bearing, a section |
| `visuals/` | The 3D pictures and the two charts |

## Read it carefully

- Heights are drawn twice as tall in the 3D pictures. The figures are true heights.
- The ground is Copernicus GLO-30, satellite heights about every 30 m. It is a surface model, so it reads a little high under close trees, and a cleft narrower than about 30 m does not show.
- A line on a 1:250,000 sheet is drawn 50 to 100 m wide. The sheet carries Geoscience Australia's own note that it may contain automation errors or omissions.
- The Adnyamathanha people would prefer that visitors do not climb to the summit of St Mary Peak, which the park says is central to their creation story.

## Sources and licences

- Map: Parachilna SH54-13, AUSTopo 1:250 000 digital map, December 2026 file, [doi 10.26186/148385](https://dx.doi.org/10.26186/148385), © Commonwealth of Australia (Geoscience Australia) 2023-2026, CC BY 4.0.
- Ground: Copernicus GLO-30, © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA; all rights reserved. Through [Mapterhorn](https://mapterhorn.com/attribution). A second reading for comparison: AWS Terrain Tiles (SRTM, courtesy of the U.S. Geological Survey).
- The park, its names and sizes: [Ikara-Flinders Ranges National Park](https://www.parks.sa.gov.au/parks/ikara-flinders-ranges-national-park), National Parks and Wildlife Service South Australia, read 22 December 2026.

Code: MIT (`LICENSE`). Data and pictures: see `LICENSE-DATA` and `NOTICE`. Made with [Plotlay](https://www.getplotlay.com). Independent work using open data, not endorsed by Geoscience Australia, the European Union, ESA or the park.
