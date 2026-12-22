"""Ground heights round Wilpena Pound from the terrain tiles Plotlay's 3D view reads (Copernicus GLO-30 via Mapterhorn,
zoom 12 Terrarium WebP) and, as a second model, the AWS Terrain Tiles (SRTM). Writes tables/heights.json."""
import io, json, math, os, urllib.request, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = {'copernicus': ('https://plotlay-terrain.cjmuldoon.workers.dev/{z}/{x}/{y}.webp', 512, 12),
       'srtm': ('https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png', 256, 13)}
def wpx(la, ln, z, ts):
    n = ts * 2 ** z; s = math.sin(math.radians(la))
    return (ln + 180) / 360 * n, (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
def unpx(x, y, z, ts):
    n = ts * 2 ** z
    return math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n)))), x / n * 360 - 180
os.makedirs(f'{HERE}/raw', exist_ok=True)   # the tiles, kept between runs (not in the repository)
class Dem:
    def __init__(s, name, box):
        s.url, s.ts, s.z = SRC[name]; S, W, N, E = box
        x0, y0 = wpx(N, W, s.z, s.ts); x1, y1 = wpx(S, E, s.z, s.ts)
        s.tx, s.ty = int(x0 // s.ts), int(y0 // s.ts); nx, ny = int(x1 // s.ts) - s.tx + 1, int(y1 // s.ts) - s.ty + 1
        s.h = np.zeros((ny * s.ts, nx * s.ts))
        for j in range(ny):
            for i in range(nx):
                p = f'{HERE}/raw/{name}_{s.z}_{s.tx+i}_{s.ty+j}'
                if not os.path.exists(p):
                    r = urllib.request.Request(s.url.format(z=s.z, x=s.tx + i, y=s.ty + j), headers={'User-Agent': 'plotlay-showcase'})
                    open(p, 'wb').write(urllib.request.urlopen(r, timeout=60).read())
                a = np.asarray(Image.open(p).convert('RGB')).astype(float)
                s.h[j * s.ts:(j + 1) * s.ts, i * s.ts:(i + 1) * s.ts] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    def at(s, la, ln):
        x, y = wpx(la, ln, s.z, s.ts); x -= s.tx * s.ts + .5; y -= s.ty * s.ts + .5; i, j = int(x), int(y); a, b = x - i, y - j; h = s.h
        return h[j, i] * (1 - a) * (1 - b) + h[j, i + 1] * a * (1 - b) + h[j + 1, i] * (1 - a) * b + h[j + 1, i + 1] * a * b
    def top(s, la, ln, r):
        mpp = 156543.03392 * math.cos(math.radians(la)) / 2 ** s.z * 256 / s.ts; x, y = wpx(la, ln, s.z, s.ts); x -= s.tx * s.ts; y -= s.ty * s.ts; k = int(r / mpp)
        w = s.h[int(y) - k:int(y) + k + 1, int(x) - k:int(x) + k + 1]; j, i = np.unravel_index(w.argmax(), w.shape)
        return w.max(), unpx(int(x) - k + i + .5 + s.tx * s.ts, int(y) - k + j + .5 + s.ty * s.ts, s.z, s.ts)
BOX = (-31.72, 138.40, -31.40, 138.75)
if __name__ == '__main__':
    for n in SRC:
        d = Dem(n, BOX); print(n, d.h.shape, d.h.min(), d.h.max())
        for nm, la, ln in [('St Mary Peak', -31.506, 138.549), ('Point Bonney', -31.585, 138.632)]: print(nm, d.top(la, ln, 1500))
        for la, ln in [(-31.55, 138.57), (-31.56, 138.58), (-31.57, 138.59), (-31.53, 138.605), (-31.525, 138.61), (-31.50, 138.45)]: print(la, ln, round(d.at(la, ln)))
