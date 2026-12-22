"""data/numbers.json and the terrain tiles to three tables: places.csv, ring_by_bearing.csv and heights_250m.csv."""
import csv
from heights import *
n = json.load(open(f'{HERE}/data/numbers.json')); C = (-31.558, 138.572)
def write(name, head, rows): csv.writer(open(f'{HERE}/data/{name}', 'w', newline='')).writerows([head, *rows])
P = n['peaks']; PARK = {'St Mary Peak': 1171}
write('places.csv', ['place', 'lat', 'lng', 'height_data_m', 'sheet_m', 'park_m'],
      [[k, *v['at'], round(v['copernicus_m'] + 1e-6), v['sheet_m'], PARK.get(k, '')] for k, v in P.items()] + [['Middle of the floor', -31.56, 138.578, n['floor']['median_m'], '', ''], ['Pound Gap', *n['gap']['at'], n['gap']['height_m'], '', '']])
write('ring_by_bearing.csv', ['bearing_deg', 'highest_ground_m', 'km_from_middle'], [[a, *v] for a, v in n['ring'].items()])
d = Dem('copernicus', (-31.75, 138.38, -31.38, 138.78)); rows = []
for j in range(-48, 49):
    for i in range(-40, 41):
        la, ln = C[0] + j * .25 / 110.87, C[1] + i * .25 / 94.86; rows.append([round(la, 5), round(ln, 5), round(float(d.at(la, ln)))])
write('heights_250m.csv', ['lat', 'lng', 'height_m'], rows)
h = [r[2] for r in rows]; print(len(rows), min(h), max(h), sum(x < 640 for x in h)); r = [v[0] for v in n['ring'].values()]; print(len(r), min(r), max(r))
