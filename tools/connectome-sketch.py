"""Connectome layout sketch (connectome-layout-plan.md CL1).

The world layout maths in plain Python, rendered to PNG, so shapes can be tuned in seconds before they become
noise expressions (CL2). Written to port: every value per tile comes from a fixed number of candidates
(3x3 grid points, 3 rings x 3 slots of neurons), as noise needs.

  python tools/connectome-sketch.py [--seed N] [--out DIR] [--gap TILES] [--jitter J]

Writes connectome-<seed>-world.png (64 tiles per pixel) and connectome-<seed>-spawn.png (8 tiles per pixel)
and prints a summary. Random values here come from a hash; the game will use voronoi_cell_id (map_seed), so
CL3 compares against the game's own per-neuron values, not this hash.
"""

import argparse
import math
import os
import struct
import zlib

# ---- parameters (Epic, CL-D12) -------------------------------------------------------------------------------
G = 384                      # sector grid cell, tiles (unchanged from HT)
SAFE = 150                   # safe zone radius around spawn
PUSH = 200                   # points closer than this to spawn are pushed out to it (as HT)
TIER_STEP = G                # tiles along a dendrite per tier step
SOFT = 0.5 * G               # per-tile softening margin outside a dendrite (CL-D4)
TIP_GAP = 0                  # spawn to the forced neuron's dendrite tip: the safe zone cuts the tip sector
SIZE_VAR = 0.2               # +-20 % neuron size within its class (CL-D19)

# size classes, centre -> edge (CL-D18): name, diameter, dendrite width, dendrite counts to pick from
CLASSES = {
    "gargantuan": (6500, 768, (4,)),
    "large": (3600, 768, (3, 4)),
    "medium": (2500, 576, (2, 3)),
    "small": (1500, 384, (2,)),
    "tiny": (900, 384, (1, 2)),       # fringe only (CL-D10)
}
MAIN_RINGS = ["gargantuan", "large", "medium", "medium", "small", "small"]
FRINGE_RINGS = [("tiny", 0.5), ("tiny", 0.2), ("tiny", 0.08)]  # class, chance a slot has a neuron
FRINGE_SPAWN_CLEAR = 3500    # no fringe neurons this close to spawn


# ---- random ---------------------------------------------------------------------------------------------------
def rnd(seed, *keys):
    """Deterministic value in [0, 1) from integer keys (splitmix64 chain)."""
    h = (seed * 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    for k in keys:
        h = (h ^ (k & 0xFFFFFFFFFFFFFFFF)) & 0xFFFFFFFFFFFFFFFF
        h = (h + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        z = h
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        h = z ^ (z >> 31)
    return (h >> 11) / float(1 << 53)


def wrap(a):
    """Angle to [-pi, pi)."""
    return (a + math.pi) % (2 * math.pi) - math.pi


# ---- layout ---------------------------------------------------------------------------------------------------
class Neuron:
    __slots__ = ("id", "ring", "cls", "cx", "cy", "R", "W", "n", "k", "hand", "theta0", "r_core", "tier_base",
                 "core_cell")


class Layout:
    def __init__(self, seed, gap, jitter, size=1.0):
        self.size = size
        self.seed = seed
        self.gap = gap
        self.J = jitter
        rings = [(c, 1.0) for c in MAIN_RINGS] + list(FRINGE_RINGS)
        self.n_main = len(MAIN_RINGS)
        # nominal ring radii around the centre
        self.ring_cls, self.ring_p, self.ring_r, self.ring_n, self.ring_off = [], [], [], [], []
        r = 0.0
        prev_d = None
        for idx, (cls, p) in enumerate(rings):
            d = self.D(cls)
            if idx > 0:
                r += prev_d / 2 + gap + d / 2
            prev_d = d
            self.ring_cls.append(cls)
            self.ring_p.append(p)
            self.ring_r.append(r)
            self.ring_n.append(1 if idx == 0 else max(3, int(2 * math.pi * r / (d + gap))))
        # band boundaries: halfway between neighbouring rings' edges
        self.bounds = []
        for idx in range(len(rings) - 1):
            a = self.ring_r[idx] + self.D(self.ring_cls[idx]) / 2
            b = self.ring_r[idx + 1] - self.D(self.ring_cls[idx + 1]) / 2
            self.bounds.append((a + b) / 2)
        # the Connectome centre: a seeded direction phi from spawn; the outermost main ring's slot 0 is forced
        # to sit next to spawn with a dendrite tip pointing at it (CL-D20)
        last = self.n_main - 1
        small_R = self.D(self.ring_cls[last]) / 2
        self.phi = 2 * math.pi * rnd(seed, 1)
        fx = (small_R + TIP_GAP) * math.cos(self.phi)
        fy = (small_R + TIP_GAP) * math.sin(self.phi)
        self.cx = fx + self.ring_r[last] * math.cos(self.phi)
        self.cy = fy + self.ring_r[last] * math.sin(self.phi)
        self.forced = (last, 0)
        for idx in range(len(rings)):
            if idx == last:
                self.ring_off.append(math.atan2(fy - self.cy, fx - self.cx))
            else:
                self.ring_off.append(2 * math.pi * rnd(seed, 2, idx))
        self._neurons = {}
        self._cells = {}

    def D(self, cls):
        """Nominal diameter of a class; tiny fringe neurons don't scale."""
        return CLASSES[cls][0] * (1.0 if cls == "tiny" else self.size)

    # -- neurons --
    def ring_of(self, d):
        for idx, b in enumerate(self.bounds):
            if d < b:
                return idx
        return len(self.bounds)

    def neuron(self, ring, slot):
        n_slots = self.ring_n[ring]
        slot %= n_slots
        key = (ring, slot)
        if key in self._neurons:
            return self._neurons[key]
        s = self.seed
        cls = self.ring_cls[ring]
        if rnd(s, 3, ring, slot) >= self.ring_p[ring]:
            self._neurons[key] = None
            return None
        _, W, counts = CLASSES[cls]
        D = self.D(cls)
        forced = key == self.forced
        R = D / 2 * (1.0 if forced else 1 - SIZE_VAR + 2 * SIZE_VAR * rnd(s, 4, ring, slot))
        r = self.ring_r[ring]
        ang = self.ring_off[ring] + 2 * math.pi * slot / n_slots
        if not forced and ring > 0:
            # jitter: up to a fifth of the gap, radially and along the ring
            r += (rnd(s, 5, ring, slot) - 0.5) * 0.4 * self.gap
            ang += (rnd(s, 6, ring, slot) - 0.5) * 0.4 * self.gap / max(r, 1)
        N = Neuron()
        N.id = ring * 1000 + slot
        N.ring, N.cls = ring, cls
        N.cx = self.cx + r * math.cos(ang)
        N.cy = self.cy + r * math.sin(ang)
        if ring >= self.n_main:
            far = math.hypot(N.cx, N.cy)
            if far < FRINGE_SPAWN_CLEAR:
                self._neurons[key] = None
                return None
        N.R, N.W = R, W
        N.n = counts[int(rnd(s, 7, ring, slot) * len(counts))]
        N.k = 1.2 + 1.2 * rnd(s, 8, ring, slot)           # twist: 1.2 .. 2.4 (CL-D3)
        N.hand = 1 if rnd(s, 9, ring, slot) < 0.5 else -1
        N.r_core = max(0.15 * R, 260)
        if forced:
            # point dendrite 0's tip at spawn
            to_spawn = math.atan2(-N.cy, -N.cx)
            N.theta0 = to_spawn - N.hand * N.k * math.log(R / N.r_core)
        else:
            N.theta0 = 2 * math.pi * rnd(s, 10, ring, slot)
        N.tier_base = (self.n_main - 1 - ring) if ring < self.n_main else 0
        N.core_cell = (math.floor(N.cx / G), math.floor(N.cy / G))
        self._neurons[key] = N
        return N

    def neuron_at(self, x, y):
        """Neuron whose disk holds (x, y), closest relative to its size; 3 rings x 3 slots."""
        dx, dy = x - self.cx, y - self.cy
        d = math.hypot(dx, dy)
        th = math.atan2(dy, dx)
        k0 = self.ring_of(d)
        best, best_q = None, 1.0
        for ring in (k0 - 1, k0, k0 + 1):
            if ring < 0 or ring >= len(self.ring_r):
                continue
            n_slots = self.ring_n[ring]
            j0 = round(wrap(th - self.ring_off[ring]) * n_slots / (2 * math.pi))
            for slot in {(j0 - 1) % n_slots, j0 % n_slots, (j0 + 1) % n_slots}:
                N = self.neuron(ring, slot)
                if N is None:
                    continue
                q = math.hypot(x - N.cx, y - N.cy) / N.R
                if q < best_q:
                    best, best_q = N, q
        return best

    @staticmethod
    def dendrite(N, x, y):
        """(rho, perpendicular distance to the nearest dendrite centreline)."""
        dx, dy = x - N.cx, y - N.cy
        rho = math.hypot(dx, dy)
        if rho <= N.r_core:
            return rho, 0.0
        a = math.atan2(dy, dx)
        centre = N.theta0 + N.hand * N.k * math.log(rho / N.r_core)
        period = 2 * math.pi / N.n
        da = (a - centre) % period
        if da > period / 2:
            da -= period
        return rho, rho * abs(da) / math.sqrt(1 + N.k * N.k)

    # -- sectors (grid points, as HT) --
    def cell(self, i, j):
        """Per cell: point (px, py) and sector info (kind, tier, neuron) decided at the point."""
        key = (i, j)
        c = self._cells.get(key)
        if c is not None:
            return c
        s = self.seed
        ccx, ccy = (i + 0.5) * G, (j + 0.5) * G
        px = math.floor(ccx + (rnd(s, 102, i, j) - 0.5) * self.J * G)
        py = math.floor(ccy + (rnd(s, 103, i, j) - 0.5) * self.J * G)
        r = math.hypot(px, py)
        if r < PUSH:
            px = math.floor(px * PUSH / max(r, 1) + 0.5)
            py = math.floor(py * PUSH / max(r, 1) + 0.5)
        kind, tier, N = None, None, self.neuron_at(px, py)
        if N is not None:
            rho, perp = self.dendrite(N, px, py)
            steps = math.sqrt(1 + N.k * N.k) / TIER_STEP
            # core: the cell holding the neuron centre; large and gargantuan cores also take every point in r_core
            if (i, j) == N.core_cell or (rho <= N.r_core and N.cls in ("large", "gargantuan")):
                kind = "core"
                tier = N.tier_base + int((N.R - N.r_core) * steps) + 1
            elif perp < N.W / 2:
                kind = "dendrite"
                tier = N.tier_base + int(max(N.R - rho, 0) * steps)
        c = (px, py, kind, tier, N)
        self._cells[key] = c
        return c

    def territory(self, x, y):
        """(cell key, kind, tier, neuron) of the tile, or None: nearest point (Manhattan, 3x3), then softening."""
        if x * x + y * y < SAFE * SAFE:
            return "safe"
        ci, cj = math.floor(x / G), math.floor(y / G)
        best, best_d = None, None
        for i in (ci - 1, ci, ci + 1):
            for j in (cj - 1, cj, cj + 1):
                c = self.cell(i, j)
                d = abs(x - c[0]) + abs(y - c[1])
                if best_d is None or d < best_d:
                    best, best_d = (i, j), d
        px, py, kind, tier, N = self.cell(*best)
        if kind is None:
            return None
        if kind == "dendrite":
            rho, perp = self.dendrite(N, x, y)
            if perp > N.W / 2 + SOFT or rho > N.R + SOFT:
                return None
        return (best, kind, tier, N)


# ---- rendering ------------------------------------------------------------------------------------------------
def write_png(path, w, h, rows):
    raw = b"".join(b"\x00" + bytes(row) for row in rows)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def hsv(h, s, v):
    h = (h % 360) / 60.0
    i = int(h)
    f = h - i
    p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    r, g, b = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)][i % 6]
    return int(r * 255), int(g * 255), int(b * 255)


CORE_COLOURS = {"tiny": (0, 200, 220), "small": (0, 200, 220), "medium": (40, 110, 255),
                "large": (220, 0, 220), "gargantuan": (255, 255, 255)}
LAND = (38, 44, 34)
SAFE_COLOUR = (150, 150, 150)


def colour(t, max_tier):
    if t is None:
        return LAND
    if t == "safe":
        return SAFE_COLOUR
    _, kind, tier, N = t
    if kind == "core":
        return CORE_COLOURS[N.cls]
    f = min(tier / max(max_tier, 1), 1.0)
    return hsv(120 - 170 * f, 0.85, 0.9)   # green -> yellow -> red -> purple-ish


def render(lay, path, x0, y0, w, h, tpp, max_tier, borders):
    grid = [[lay.territory(x0 + (u + 0.5) * tpp, y0 + (v + 0.5) * tpp) for u in range(w)] for v in range(h)]

    def tid(t):
        return t if t is None or t == "safe" else t[0]

    rows = []
    for v in range(h):
        row = bytearray()
        for u in range(w):
            t = grid[v][u]
            r, g, b = colour(t, max_tier)
            if borders and t is not None and t != "safe":
                here = tid(t)
                if (u + 1 < w and tid(grid[v][u + 1]) != here) or (v + 1 < h and tid(grid[v + 1][u]) != here):
                    r, g, b = r * 5 // 10, g * 5 // 10, b * 5 // 10
            row += bytes((r, g, b))
        rows.append(row)
    # spawn: a white cross; Connectome centre: a black cross
    for (mx, my), c in (((0, 0), (255, 255, 255)), ((lay.cx, lay.cy), (0, 0, 0))):
        u, v = int((mx - x0) / tpp), int((my - y0) / tpp)
        for d in range(-6, 7):
            for (uu, vv) in ((u + d, v), (u, v + d)):
                if 0 <= uu < w and 0 <= vv < h:
                    rows[vv][uu * 3:uu * 3 + 3] = bytes(c)
    write_png(path, w, h, rows)
    return grid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--out", default=".")
    ap.add_argument("--gap", type=float, default=1500, help="open land between neuron rings and slots, tiles")
    ap.add_argument("--jitter", type=float, default=0.2, help="point offset inside a cell, share of G (HT J_FAR)")
    ap.add_argument("--size", type=float, default=1.0, help="scale on every class diameter except tiny")
    ap.add_argument("--tag", default="", help="suffix for the file names")
    a = ap.parse_args()
    lay = Layout(a.seed, a.gap, a.jitter, a.size)

    print(f"seed {a.seed}, gap {a.gap:.0f}, jitter {a.jitter}, size x{a.size}")
    print(f"Connectome centre {lay.cx:.0f}, {lay.cy:.0f}: {math.hypot(lay.cx, lay.cy):.0f} tiles from spawn")
    for idx in range(len(lay.ring_r)):
        print(f"  ring {idx}: {lay.ring_cls[idx]:10s} r {lay.ring_r[idx]:7.0f}  slots {lay.ring_n[idx]:3d}"
              f"  chance {lay.ring_p[idx]}")
    max_tier = 0
    for ring in range(lay.n_main):
        N = lay.neuron(ring, 0)
        if N:
            max_tier = max(max_tier, N.tier_base + int((N.R - N.r_core) * math.sqrt(1 + N.k ** 2) / TIER_STEP) + 1)
    max_tier = max(max_tier, 1)

    os.makedirs(a.out, exist_ok=True)
    reach = lay.ring_r[-1] + lay.D(lay.ring_cls[-1]) / 2 + 500
    x0, y0 = min(lay.cx - reach, -3000), min(lay.cy - reach, -3000)
    x1, y1 = max(lay.cx + reach, 3000), max(lay.cy + reach, 3000)
    tpp = 64
    w, h = int((x1 - x0) / tpp), int((y1 - y0) / tpp)
    world = os.path.join(a.out, f"connectome-{a.seed}{a.tag}-world.png")
    grid = render(lay, world, x0, y0, w, h, tpp, max_tier, borders=False)
    print(f"wrote {world} ({w}x{h}, {tpp} tiles per pixel)")

    # summary: neurons and sectors seen in the world view
    sectors = {}
    for row in grid:
        for t in row:
            if t is not None and t != "safe":
                sectors[t[0]] = t
    by_tier, by_cls, neurons = {}, {}, {}
    for key, t in sectors.items():
        _, kind, tier, N = t
        by_tier[tier] = by_tier.get(tier, 0) + 1
        neurons[N.id] = N
    for N in neurons.values():
        by_cls[N.cls] = by_cls.get(N.cls, 0) + 1
    print("neurons by class:", ", ".join(f"{c} {by_cls.get(c, 0)}" for c in CLASSES))
    print("sectors by tier:", ", ".join(f"{t}: {by_tier[t]}" for t in sorted(by_tier)))
    print(f"sectors in total: {len(sectors)}, highest tier {max(by_tier) if by_tier else '-'}")

    tpp = 8
    half = 4000
    spawn = os.path.join(a.out, f"connectome-{a.seed}{a.tag}-spawn.png")
    render(lay, spawn, -half, -half, 2 * half // tpp, 2 * half // tpp, tpp, max_tier, borders=True)
    print(f"wrote {spawn} ({2 * half // tpp}x{2 * half // tpp}, {tpp} tiles per pixel)")
    # nearest territory tile to spawn
    best = None
    for v in range(0, 2 * half, 16):
        for u in range(0, 2 * half, 16):
            x, y = -half + u, -half + v
            t = lay.territory(x, y)
            if t is not None and t != "safe":
                d = math.hypot(x, y)
                if best is None or d < best[0]:
                    best = (d, t[1], t[2])
    if best:
        print(f"nearest territory to spawn: {best[0]:.0f} tiles ({best[1]}, tier {best[2]})")


if __name__ == "__main__":
    main()
