# Connectome Layout (world layout)

> **Status:** brainstorm 2026-12-18: macro layout, words and tiers decided (CL-D1–D17), nothing built · **Parent:** [territory-mapgen-plan.md](territory-mapgen-plan.md), [ring-layout-plan.md](ring-layout-plan.md) · **Next:** open questions with the user, one at a time (CL-Q6 next) · [Roadmap](roadmap.md)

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

## Confirmed facts

- The current layout ([nauvis-territory.lua](../mods/Hostile-territory/prototypes/planet/nauvis-territory.lua)): cells of G = 384 tiles, one jittered point each, a tile belongs to the nearest point (Manhattan, 3×3 cells), ring = grid layer from spawn. Territory `-1` = no territory (used by the safe zone).
- 2.1 noise has **`atan2`** (installed docs `doc-html/auxiliary/noise-expressions.html`, 2026-12-18, game 2.1.21): the dendrite test can use polar angle.
- Every autoplace control gives the noise **`control:<name>:frequency`, `:size` and `:richness`** (same docs; vanilla uses `control:enemy-base:size` in `data/base/prototypes/noise-expressions.lua`). A custom autoplace control is a per-world slider in the map generator, so it can carry the Connectome scale (CL-D12).
- Fits hive biology HB-D10 ("one or more brains above all territories") and HB-D5 / HB-D9 (sector size fixed).

## Issues

- **CL-I1** Much depends on `hostile_point_ring` today: oil from ring 1, uranium from ring 2, brain size, the challenges, `waves.ring_at`, `oil.lua`. Switching to tiers touches all of it (CL-Q4).
- **CL-I2** The ring-0/1 challenges were tuned for enemies on all sides of spawn. At a dendrite tip they come from one side (CL-D13): re-check the balance.
- **CL-I3** On an infinite map, poor patches everywhere may be enough to never attack. The gaps and the resource numbers must keep the pull inward (CL-Q2).
- **CL-I4** Conflicts with hive biology **HB-D20** ("a few regions, very far out, each with a world brain; world brains talk to each other"). CL-D8 says one Connectome and one Cerebrum per world. Which one holds: CL-Q8.

## Steps

Not planned yet. First the open questions, then a prototype step (noise for the neuron layer + a headless render of the territory map to an image).

## Open questions

- ~~**CL-Q1** How many tiers a neuron has (by its size)~~ Answered by CL-D16, CL-D17. Still open: how sector difficulty grows per tier (which tiers get new content, which only scale).
- **CL-Q2** Resource numbers: how poor outside, how rich inside, how fast the fringe runs dry.
- **CL-Q3** Start guarantee: distance from spawn to the first dendrite tip, and how map gen places that first neuron.
- **CL-Q4** Migration of the ring-based code (CL-I1): what each ring gate becomes.
- **CL-Q5** Engine checks: ~~`atan2`~~ and ~~per-world scale slider~~ confirmed (Confirmed facts, 2026-12-18). Still open: chunk generation time with the extra maths (measure in the prototype step).
- **CL-Q6** Neuron sizes: how small at the edge, how big in the middle (follows from CL-D12), and how many size classes (CL-D17 gives each its own core).
- **CL-Q7** Neuron layout maths: nearest neuron centre in the rings-around-a-centre layout (CL-D7) means checking neighbouring rings and angle slots; to work out in the prototype step.
- **CL-Q8** The Cerebrum and the hierarchy between brains (name and role of a neuron's core brain, what the Cerebrum does, HB-D20 vs CL-D8): **fog**, its own brainstorm later (user, 2026-12-18). Ties into [hive-biology-plan.md](hive-biology-plan.md).
