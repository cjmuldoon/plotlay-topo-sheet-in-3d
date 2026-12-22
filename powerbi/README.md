# Wilpena Pound in Power BI

Three tables, all in `data/`:

- `places.csv`: St Mary Peak, Point Bonney, the middle of the floor and Pound Gap, with their positions and heights in the height data, printed on the sheet and as the park gives them.
- `ring_by_bearing.csv`: the highest ground along each bearing from the middle of the Pound, every 5 degrees.
- `heights_250m.csv`: ground heights every 250 m over 20 by 24 km (7857 points).

## Load them

1. **Get data, Text/CSV**, pick each file (or **Get data, Web** with `https://raw.githubusercontent.com/cjmuldoon/plotlay-topo-sheet-in-3d/main/data/heights_250m.csv`). In Power Query set `lat` and `lng` to Decimal number and the heights to Whole number.
2. An **Area chart** of `bearing_deg` against `highest_ground_m` shows the ring. Its low point, at 45 degrees, is Pound Gap.
3. An **Azure Maps** bubble layer with `lat`, `lng` and `height_m` as the colour shows the bowl from above.

## Measures

```
Points = COUNTROWS ( heights_250m )
Highest (m) = MAX ( heights_250m[height_m] )
Lowest (m) = MIN ( heights_250m[height_m] )
Ring low point (m) = MIN ( ring_by_bearing[highest_ground_m] )
```

With no filter, `Points` reads 7857, `Highest (m)` 1127, `Lowest (m)` 160 and `Ring low point (m)` 651. The highest point is under the peak's own height because the grid steps over the summit.
