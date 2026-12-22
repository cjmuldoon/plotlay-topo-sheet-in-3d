"""The figures of the topo-sheet-in-3d showcase, from the terrain tiles the 3D view reads. Writes numbers.json."""
import heapq, sys
from heights import *
d = Dem('copernicus', (-31.75, 138.38, -31.38, 138.78)); s = Dem('srtm', (-31.75, 138.38, -31.38, 138.78))
KY, KX = 110.87, 111.32 * math.cos(math.radians(31.558))
C = (-31.558, 138.572)
def km(a, b): return math.hypot((a[0] - b[0]) * KY, (a[1] - b[1]) * KX)
# highest within 1.5 km of the sheet's spot height marks
peaks = {}
for nm, la, ln, sheet in [('St Mary Peak', -31.5037, 138.5514, 1168), ('Point Bonney', -31.5842, 138.6286, 1132)]:
    h, at = d.top(la, ln, 1500); h2, at2 = s.top(la, ln, 1500)
    peaks[nm] = dict(sheet_m=sheet, copernicus_m=round(float(h), 1), at=[round(float(x), 5) for x in at], srtm_m=round(float(h2), 1), from_sheet_mark_m=round(km(at, (la, ln)) * 1000))
# the lowest way out of the Pound: water rising from the middle of the floor spills at the lowest point of the ring
H = d.h[::2, ::2]
def ij(la, ln): x, y = wpx(la, ln, d.z, d.ts); return int((y - d.ty * d.ts) // 2), int((x - d.tx * d.ts) // 2)
def latlng(c): a = unpx(c[1] * 2 + .5 + d.tx * d.ts, c[0] * 2 + .5 + d.ty * d.ts, d.z, d.ts); return float(a[0]), float(a[1])
st = ij(-31.56, 138.578); came = {st: None}; q = [(H[st], 0, st)]; top = (H[st], st); n = 0; out = None; basin = set()
while q:
    h, _, c = heapq.heappop(q)
    if h > top[0]: top = (h, c)
    if km(latlng(c), C) > 11: out = c; break
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            k = (c[0] + dj, c[1] + di)
            if k in came or not (0 <= k[0] < H.shape[0] and 0 <= k[1] < H.shape[1]): continue
            came[k] = c; n += 1; heapq.heappush(q, (H[k], n, k))
path = []; c = out
while c: path.append((*[round(x, 5) for x in latlng(c)], round(float(H[c])))); c = came[c]
path = path[::-1]
# the floor: ground under 640 m reached from the middle without crossing higher ground, inside the ring (cut at the gap)
gap = min(path, key=lambda p: km(p, (-31.5329, 138.5972)))
def ring_top(az):   # the highest ground along a bearing from the middle, out to 9.5 km
    a = math.radians(az); return max((float(d.at(C[0] + r * math.cos(a) / KY, C[1] + r * math.sin(a) / KX)), r) for r in np.arange(1.5, 9.5, .04))
ring = {az: ring_top(az) for az in range(0, 360, 5)}
ring_km = 'height in metres and distance from the middle in km, by compass bearing'
low = min(ring.items(), key=lambda x: x[1][0])
seen = {st}; stack = [st]
while stack:
    c = stack.pop()
    for k in ((c[0]+1,c[1]),(c[0]-1,c[1]),(c[0],c[1]+1),(c[0],c[1]-1)):
        if k in seen or H[k] > 640: continue
        p = latlng(k)
        if km(p, C) > 8 or (p[1] > 138.5972 and p[0] > -31.545): continue
        seen.add(k); stack.append(k)
fl = np.array([H[k] for k in seen]); cell = (2 * 156543.03392 * math.cos(math.radians(31.558)) / 4096 / 2) ** 2 / 1e6
pts = np.array([latlng(k) for k in seen])
res = dict(terrain='Copernicus GLO-30 through Mapterhorn, zoom 12 tiles (16 m a pixel, 30 m data)', peaks=peaks,
    floor=dict(median_m=round(float(np.median(fl))), p10=round(float(np.percentile(fl, 10))), p90=round(float(np.percentile(fl, 90))), area_km2_under_640=round(len(fl) * cell, 1), lat=[float(pts[:,0].min()), float(pts[:,0].max())], lng=[float(pts[:,1].min()), float(pts[:,1].max())]),
    spill=dict(height_m=round(float(top[0])), at=latlng(top[1])), gap=dict(at=gap[:2], height_m=gap[2]), ring_lowest_bearing=dict(bearing=low[0], height_m=round(low[1][0]), km=round(low[1][1], 1)),
    ring_km=ring_km,
    ring={a: [round(v[0]), round(v[1], 1)] for a, v in ring.items()}, plain_west_m=round(float(np.median([d.at(la, 138.42) for la in np.arange(-31.60, -31.46, .005)]))), way_out=path[::20])
json.dump(res, open(f'{HERE}/data/numbers.json', 'w'), indent=1); print(json.dumps(res))
