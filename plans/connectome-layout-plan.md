# Connectome Layout (world layout)

> **Status:** brainstorm 2026-12-18: macro layout, words and tiers, sizes, start, resources, gates decided (CL-D1–D25), nothing built · **Parent:** [territory-mapgen-plan.md](territory-mapgen-plan.md), [ring-layout-plan.md](ring-layout-plan.md) · **Next:** CL1 built; user looks at the renders and picks neuron size (×1.0 vs ×1.6) · [Roadmap](roadmap.md)

## Goal

Make the world more interesting to explore, with places to live **between** dangerous sectors. Instead of rings of sectors all around spawn, the sectors form **spiral neurons** (spiral clusters), laid out in one **Connectome** across the world, with open land between the dendrites to live and build in. That gives colonies a clear structure at large scale: sector brain → neuron → Cerebrum.

## Words

| Word | Meaning |
|---|---|
| **Sector** | One territory: one grid cell (384 tiles), one point, one brain. Unchanged from now |
| **Dendrite** | One spiral arm of a neuron |
| **Neuron** | A spiral cluster of sectors around a core. Name of the core's brain: open (CL-Q8) |
| **Connectome** | The one super-cluster of neurons per world |
| **Cerebrum** | The world brain, at the core of the central (gargantuan) neuron |
| **Tier** | How strong a sector is: neuron ring + steps from the dendrite tip (CL-D16), replaces rings |
| **Kind** | What a sector is: a dendrite sector or a core (CL-D17) |

Chosen by the user 2026-12-18 (CL-D15).

## Decisions

| # | Topic | Decision |
|---|---|---|
| CL-D1 | Shape | Sectors form **spiral neurons** with open land between the dendrites. One **Cerebrum** at the centre of the Connectome (user, 2026-12-18) |
| CL-D2 | Sector grid | Sectors stay on the 384-tile point grid. A neuron layer on top (a coarser layout of neuron centres) decides which sectors exist and which neuron they belong to (user, 2026-12-18) |
| CL-D3 | Dendrite test | Logarithmic spiral around the neuron core, per-neuron random dendrite count, tightness, handedness and rotation. Tiles outside a dendrite get no territory (`-1`, as the safe zone) (user, 2026-12-18: "seems fine") |
| CL-D4 | Sector on or off | Mix: decide per point (whole sector on or off), soften the edges per tile. **To test** how it looks (user, 2026-12-18) |
| CL-D5 | Hierarchy in scripts | Lua computes each sector's neuron with the same formula as the noise, like `waves.ring_at` mirrors the ring noise (user, 2026-12-18: "seems fine") |
| CL-D6 | Tier | **Along the dendrite**: tip easiest, core hardest. It **replaces rings**. Across-the-dendrite tiers stay an option if dendrites are several sectors wide; for now along only (user, 2026-12-18) |
| CL-D7 | Neuron layout | **Rings of neurons around one centre** (procedural): small neurons at the edge, bigger towards the centre, one gargantuan neuron in the middle with the Cerebrum (user, 2026-12-18) |
| CL-D8 | One per world | **One Connectome per world**, one Cerebrum (user, 2026-12-18) |
| CL-D9 | Start | At the **edge** of the Connectome, next to the **tip of a small neuron** (user, 2026-12-18) |
| CL-D10 | Outside | **Fading fringe**: stray sectors and lone tiny neurons get rarer with distance, and **resources run dry further out** (user, 2026-12-18) |
| CL-D11 | Resources | **All resources exist outside neurons, but only in poor patches.** Rich patches are inside neurons. The player is never softlocked; richer resources mean attacking a neuron (user, 2026-12-18) |
| CL-D12 | Scale | A **map setting**, balanced around **Epic**: ~25 000 tiles from the start to the Cerebrum, 5–6 neuron rings. Only a few players reach the Cerebrum, and that's fine (user, 2026-12-18) |
| CL-D13 | First challenges | The current challenges move onto the **first dendrite tip**: tier 0 gets the ring-0 content, tier 1 the ring-1 swarm, and so on. Map gen guarantees a small neuron whose tip is near spawn (user, 2026-12-18) |
| CL-D14 | Dendrite and gap width | **Balanced**: dendrites 1–2 sectors wide (thicker in bigger neurons), gaps ~1–2 sectors at the tips, narrowing towards the core (user, 2026-12-18) |
| CL-D15 | Words | Neural theme: **dendrite, neuron, Connectome, Cerebrum** (see Words). Rejected: ganglion, nerve, nervous system (user, 2026-12-18) |
| CL-D16 | Tier count (CL-Q1) | **Tier = the neuron's ring in the Connectome (0 at the edge) + sectors from the dendrite tip.** One number for strength (units, HP, army size): tips of inner neurons start higher, bigger neurons climb further. Example at Epic: edge neuron 0 → ~3, middle neuron 3 → ~9, gargantuan tips ~6, Cerebrum ~15–20. Chosen over steps-from-tip only and over tier 0–4 per neuron + a rank (user, 2026-12-18) |
| CL-D17 | Dendrite vs core | **Dendrite sectors and cores are different kinds**: a core never repeats on a dendrite, whatever its tier number. **Core kind per neuron size**: each size has its own core design, and the gargantuan core (the Cerebrum) is something different for sure. What each core is: CL-Q8 (user, 2026-12-18) |
| CL-D18 | Size classes (CL-Q6) | **Four classes**, centre → edge: **gargantuan** (~6 500 tiles across, 1 ring: the Cerebrum's neuron), **large** (~3 600, 1 ring), **medium** (~2 500, 2 rings), **small** (~1 500, 2 rings). Rough count at Epic: ~8 large, ~40 medium, ~100 small. So four core designs (CL-D17). Chosen over 3 classes and over a size per ring (user, 2026-12-18) |
| CL-D19 | Variation | **Every neuron is at least slightly different**: size varies a little within its class (~±20 %), on top of the per-neuron dendrite count, tightness, handedness and rotation (CL-D3) (user, 2026-12-18) |
| CL-D20 | Start distance (CL-Q3) | **Next door**: the first dendrite tip sector touches the safe zone, as ring 0 does now (point ~200 tiles out). Pressure from the first minute. Suggested build (not decided): the Connectome centre ~25 000 tiles from spawn in a seeded direction, the small-neuron slot facing spawn forced to point its tip at spawn (user, 2026-12-18) |
| CL-D21 | Starting patches | **Vanilla starting patches stay** in the starting area; the poor patches of CL-D11 begin past the safe zone (user, 2026-12-18) |
| CL-D22 | Rich richness (CL-Q2) | **Richness grows with tier**: the deeper the sector, the richer its patches (e.g. ×2 at tier 0 up to ×20+ deep inside; numbers from a prototype and play). Chosen over a flat bonus (user, 2026-12-18) |
| CL-D23 | Rich location (CL-Q2) | **Inside the sectors**, not in the gaps: you win the sector to mine it. Maybe, as with ring-2 uranium under a district, **something of the hive on top of each patch** (what: CL-Q9) (user, 2026-12-18) |
| CL-D24 | Outside rule (CL-Q2) | **Many poor patches**: about the vanilla number of patches, low richness, so every type is easy to find but runs out fast; **poorer further out** in the fringe (CL-D10). Chosen over fewer patches with normal richness (user, 2026-12-18) |
| CL-D25 | Ring gates (CL-Q4) | **Drop the tech gates**: no "no oil in ring 0" / "uranium from ring 2" rules any more; poor oil and uranium exist outside like everything else (CL-D11, CL-D24). The early challenges unlock *rich* resources, not access. Every other ring check becomes a tier check (CL-D6, CL-D13). Chosen over gates by distance from spawn and over tier-only gates (user, 2026-12-18) |

## Confirmed facts

- The current layout ([nauvis-territory.lua](../mods/Hostile-territory/prototypes/planet/nauvis-territory.lua)): cells of G = 384 tiles, one jittered point each, a tile belongs to the nearest point (Manhattan, 3×3 cells), ring = grid layer from spawn. Territory `-1` = no territory (used by the safe zone).
- 2.1 noise has **`atan2`** (installed docs `doc-html/auxiliary/noise-expressions.html`, 2026-12-18, game 2.1.21): the dendrite test can use polar angle.
- Every autoplace control gives the noise **`control:<name>:frequency`, `:size` and `:richness`** (same docs; vanilla uses `control:enemy-base:size` in `data/base/prototypes/noise-expressions.lua`). A custom autoplace control is a per-world slider in the map generator, so it can carry the Connectome scale (CL-D12).
- Fits hive biology HB-D10 ("one or more brains above all territories") and HB-D5 / HB-D9 (sector size fixed).

## Issues

- **CL-I1** Much depends on `hostile_point_ring` today: oil from ring 1, uranium from ring 2, brain size, the challenges, `waves.ring_at`, `oil.lua`. Switching to tiers touches all of it (CL-Q4).
- **CL-I5** With the gates gone (CL-D25), the oil-ring challenge (pre-oil weapons, OR-*) no longer gates oil: a player may have poor oil before the tier-1 fight. Re-check its reward and balance, and what `oil.lua`'s guaranteed ring-1 oil becomes (rich oil in the first dendrite's tier-1 sector?).
- **CL-I2** The ring-0/1 challenges were tuned for enemies on all sides of spawn. At a dendrite tip they come from one side (CL-D13): re-check the balance.
- **CL-I3** On an infinite map, poor patches everywhere may be enough to never attack. The gaps and the resource numbers must keep the pull inward (CL-Q2).
- **CL-I4** Conflicts with hive biology **HB-D20** ("a few regions, very far out, each with a world brain; world brains talk to each other"). CL-D8 says one Connectome and one Cerebrum per world. Which one holds: CL-Q8.

## Steps

**Prototype** (planned 2026-12-18): see the layout before touching Hostile Territory. HT's map gen and scripts stay unchanged until CL4 is accepted; the migration (ring → tier code, resources, brain bases, scale slider; CL-I1, CL-I5) gets its own steps after that.

- [ ] **CL1. Python sketch of the layout.** The layout maths in a Python script (`tools/connectome-sketch.py`): neuron rings around the centre with the four size classes (CL-D18) and ±20 % variation (CL-D19), the log-spiral dendrite test with per-neuron dendrite count, tightness, handedness and rotation (CL-D3, CL-D14), sector on/off per point with softened edges (CL-D4), tier per sector (CL-D16), the forced first neuron next door to spawn (CL-D20), the fading fringe (CL-D10). Renders PNGs (pure Python writer, no PIL installed): the whole Connectome (one pixel per ~64 tiles, colour by tier, cores marked) and a close-up of spawn (one pixel per ~8 tiles, sector borders). Seconds per try, so shapes are tuned here, not in the game. Answers CL-Q7. **Done when** the user has looked at the images and picked the shape parameters.
  - *Built 2026-12-18:* `tools/connectome-sketch.py` (`--seed`, `--gap`, `--jitter`, `--size`, `--tag`), ~10 s per run. Per tile: nearest of 3×3 grid points (Manhattan, as HT), then the neuron at that point from 3 rings × 3 slots; dendrite = perpendicular distance to the nearest log-spiral centreline (fixed width per class, so gaps narrow towards the core, CL-D14); core = the cell holding the neuron centre (large and gargantuan: every point within 15 % of the radius). Random values from a hash, not `voronoi_cell_id`, so CL3 must feed the game's per-neuron values into the renderer to compare (changes CL3's pass check).
  - *Seed 12345, gap 1500, J 0.2:* **×1.0 sizes**: centre 22 350 tiles from spawn, 1 / 8 / 40 / 83 neurons (gargantuan / large / medium / small) + 48 tiny, 2050 sectors, tiers 0–26; first tip 151 tiles from spawn, tier 0 ✅. **Only the gargantuan neuron reads as a spiral**: small neurons are 4–8 sectors, blobs. **×1.6 sizes** (small 2400, medium 4000, large 5760, gargantuan 10 400): every neuron reads as a spiral, but the centre is 31 260 tiles out (CL-D12 says ~25 000), 3669 sectors, tiers 0–38, and the first tip is tier 1. Tier step (384 tiles) gives more tiers than the ~15–20 guessed in CL-D16.
- [ ] **CL2. Port to noise, in a test mod.** The CL1 maths as noise expressions in a test mod `tools/ht-connectome-test/` that overrides HT's territory noise (as `ht-layout-test` did; never loaded with HT's map gen in normal play). Exposes the neuron id, kind, tier and the territory id as named expressions. Scale from a custom autoplace control slider (CL-D12).
- [ ] **CL3. Headless render + timing.** Headless run that samples the CL2 expressions with `calculate_tile_properties` (no chunk generation needed) on the CL1 grids, writes them to `script-output/`, and renders them with the CL1 script. **Pass:** same picture as the CL1 sketch for the same seed (noise matches the maths). Also: chunk generation time for ~400 chunks around spawn with the test mod vs HT now (CL-Q5).
- [ ] **CL4. Look in game.** New map with the test mod: the first neuron's tip next to the safe zone (CL-D20), soft sector edges (CL-D4), the map view of a dendrite and a gap (chart a strip with `force.chart`). Feel notes from the user. **Done when** the user accepts the layout; then plan the migration steps.

## Open questions

- ~~**CL-Q1** How many tiers a neuron has (by its size)~~ Answered by CL-D16, CL-D17. Still open: how sector difficulty grows per tier (which tiers get new content, which only scale).
- **CL-Q2** Resource numbers: ~~rich inside~~ shape decided (CL-D22, CL-D23). Outside rule: CL-D24. Open: exact numbers (how poor, how rich, how fast the fringe runs dry), from a prototype and play.
- ~~**CL-Q3** Start guarantee~~ Answered by CL-D20, CL-D21; how map gen places the first neuron is worked out in the prototype step (CL-Q7).
- ~~**CL-Q4** What each ring gate becomes~~ Answered by CL-D25. The code migration itself (CL-I1) is a build step.
- **CL-Q5** Engine checks: ~~`atan2`~~ and ~~per-world scale slider~~ confirmed (Confirmed facts, 2026-12-18). Still open: chunk generation time with the extra maths (measure in the prototype step).
- ~~**CL-Q6** Neuron sizes and size classes~~ Answered by CL-D18, CL-D19.
- **CL-Q7** Neuron layout maths: nearest neuron centre in the rings-around-a-centre layout (CL-D7) means checking neighbouring rings and angle slots; to work out in the prototype step.
- **CL-Q9** What sits on top of a rich patch in a sector (CL-D23): a district-like hive structure as ring-2 uranium has, or something else? Ties into the core and brain brainstorm (CL-Q8).
- **CL-Q8** The Cerebrum and the hierarchy between brains (name and role of a neuron's core brain, what the Cerebrum does, HB-D20 vs CL-D8): **fog**, its own brainstorm later (user, 2026-12-18). Ties into [hive-biology-plan.md](hive-biology-plan.md).
