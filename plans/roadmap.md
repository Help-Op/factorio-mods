# Roadmap

> The big picture on one page. A summary of the plan files, which stay the source of truth. Last updated: 2026-10-24 (game 2.1.21).
> New ideas go to [inbox.md](inbox.md). How this works: the `planning` user skill; history in [planning-structure-plan.md](planning-structure-plan.md).

## Working towards

Not chosen yet (planning-structure PS-Q1): the user picks one milestone and the question it answers at the next thread boundary; each open thread then names the milestone it serves.

## Where we are

The core loop of Hostile Territory works as a POC: territories on Nauvis (map gen), challenges to take them, crusades to win them back (phases A–H of the vision). Now in **phase I, balancing**: making enemies feel right in the separate mod `Hostile-fauna`. Earth wyrms replaced the demolishers (EB3b) and can be controlled by script (EB3c). Since 2026-10-17 every territory has **one brain base**, and its **brain** (a standing-still segmented unit) is the guardian; bases regrow, water territories start claimed (territory-brain-plan.md). The first-ring challenge is **done for now** ([challenge-feel-plan.md](challenge-feel-plan.md), 2026-10-18): siege → wake → swarm → last stand, winnable with one stack of yellow ammo. **Current focus: ring layout** ([ring-layout-plan.md](ring-layout-plan.md)): rings as bands, oil only from ring 1 on.

## Map

```mermaid
flowchart TD
    V["<b>Vision</b><br/>vision-plan.md"]

    subgraph HT["Hostile Territory mod"]
        MG["Territory map gen<br/>territory-mapgen-plan.md<br/>steps 1–7 done"]
        AH["Phases A–H<br/>state, trigger, challenge, claim,<br/>attacks off, budget, target, assault"]
        REC["Recapture engine tests<br/>territory-recapture-plan.md"]
        AR["Arena + player punch<br/>AR2–AR3, PP1–PP2"]
        J["Phase J<br/>waypoint migration"]
        TPL["Later: army templates,<br/>smarter crusade AI"]
    end

    subgraph HF["Hostile-fauna mod"]
        EB["Phase I: enemy balancing<br/>enemy-balancing-plan.md<br/>EB1–EB3c done"]
        EB4["EB4 first niche units"]
        EB5["EB5 plug into the mod"]
        EB6["EB6 tune"]
    end

    CF["Challenge feel<br/>challenge-feel-plan.md<br/>first ring done"]
    RL["Ring layout<br/>ring-layout-plan.md<br/>R1 built"]
    OR["Oil ring challenge<br/>oil-ring-challenge-plan.md<br/>done for now (PT23 won); tutorial pass later"]
    HL["Hive layout in map gen<br/>hive-layout-plan.md<br/>L1–L4 done"]
    TB["Territory brain<br/>territory-brain-plan.md<br/>done"]
    CA["Counter-artillery<br/>counter-artillery-plan.md<br/>interview"]
    WS["Workspace migration<br/>steps 1–8 done"]
    PS["Planning structure"]
    TBASE["Test base for crusades<br/>test-base-plan.md<br/>interview"]
    CL["Connectome layout<br/>connectome-layout-plan.md<br/>brainstorm"]
    R2["Ring 2 challenge<br/>ring2-challenge-plan.md<br/>R2-E1 spec: districts, siege, creep"]

    V --> MG --> AH
    REC -. engine tests for .-> AH
    AH --> EB
    EB --> EB4 --> EB5 --> EB6
    EB5 --> TPL
    AH --> AR
    AR -. PP1 changes guns in .-> HF
    AH --> J
    MG -. exact shapes .-> HL
    HL --> TB
    AH -. challenge, crusade .-> TB
    TB --> CA
    AH --> CF
    CF --> RL
    CF --> OR
    RL -. ring 1 = oil ring .-> OR
    OR --> R2
    RL -. ring 2 gate .-> R2
    MG -. rings, oil .-> RL
    CF -. picks answers from .-> EB4
    CF -. picks answers from .-> AR
    TBASE -. base to defend in .-> AH
    MG -. world layout .-> CL
    CL -. replaces rings .-> RL

    classDef done fill:#d4edda,stroke:#2e7d32,color:#000
    classDef now fill:#fff3cd,stroke:#b8860b,stroke-width:3px,color:#000
    classDef next fill:#e3f2fd,stroke:#1565c0,color:#000
    classDef later fill:#f0f0f0,stroke:#999,color:#555
    class MG,AH,REC,WS,PS,HL,TB,CF,OR done
    class RL,R2 now
    class EB,EB4,AR,EB5,EB6 next
    class J,TPL,V,CA,TBASE,CL later
```

Green: done · Yellow: current focus · Blue: decided, up next · Grey: later or ongoing.

## Plans

| Plan | Topic | Status | Next step |
|------|-------|--------|-----------|
| [vision-plan.md](vision-plan.md) | Overall vision: territory states, challenges, crusades. Phases A–J | A–H done (POC), I in progress | Arena AR2 (decided, not built) |
| [challenge-feel-plan.md](challenge-feel-plan.md) | Phase I, problem-driven: feel target for challenges, playtests, gaps → experiments | Feel target + ring-1 decisions CF-D1–D6 (2026-10-18): ring 1 only, one-shot small biters, 1 stack of yellow ammo, enemies from nests. Found P3: ring-1 brain unbeatable (30 000 HP, 2400 HP/s regen) | **First ring done for now** (2026-10-18, PT9: won, 35 magazines left): siege → wake → swarm → last stand. Later: P2 arsenal, rings beyond the first |
| [enemy-balancing-plan.md](enemy-balancing-plan.md) | Phase I: enemy feel, speed, niches. Work goes into `mods/Hostile-fauna` | D1–D36 decided, EB1–EB3c done | EB4 niche units, picked per problem from challenge-feel-plan.md |
| [territory-mapgen-plan.md](territory-mapgen-plan.md) | Territories on Nauvis via map gen (the foundation) | Steps 1–7 done | 8 in-game validation |
| [territory-recapture-plan.md](territory-recapture-plan.md) | Engine tests: respawning guardians, territory colour | Tests done, mostly absorbed by phase H | Open questions only |
| [workspace-migration-plan.md](workspace-migration-plan.md) | Monorepo `E:\dev\factorio` | Steps 1–8 done | 9 delete backup (a few days after 2026-10-16), 10 packaging, 11 harness script |
| [territory-brain-plan.md](territory-brain-plan.md) | Move L4 into the mods: brain as guardian, one brain base per territory, water → claimed, regrowth | Done 2026-10-17 (B1–B6), confirmed in game. Open notes B-I10–B-I12 (brain seen before its base, brain too strong, crusades maybe slower) | None; brain strength → EB6 |
| [hive-layout-plan.md](hive-layout-plan.md) | Can map gen make exact base shapes (worm in the middle, ring of nests)? | L1–L4 done 2026-10-17: worm core + nest ring per base (L3), one base per territory from our own points (L4), both confirmed in game | Done; continues in territory-brain-plan.md |
| [counter-artillery-plan.md](counter-artillery-plan.md) | Hive counter units shoot player artillery shells mid-flight; 30 s recharge, count by challenge level. Artillery cheese on the brain is "sort of acceptable" until then | Interview: CA-D1–D8 decided 2026-10-17, nothing built | Open questions, then CA1 fire-event test |
| [oil-ring-challenge-plan.md](oil-ring-challenge-plan.md) | Challenge for ring 1 (the oil ring): pre-oil weapons, way more enemies, pressure director | PT1–PT5 (2026-10-23): numbers fine (director, 5000 HP brain, surges). **PT5: feel off**: surges alike, movement looks random (stale waypoints), end drags. OR-E6 specced: per-surge beats (Hold / Break out / Burst race), brain openings, squads, brain reactions, rocks. After PT6: OR-E8 queens (escorted spawner units) + anchor nest ring that shields ring-1+ brains. **OR-E6 built + headless ✅** (2026-10-23). PT6: surges + movement ✅; unlock unclear, kiting back, rocks irrelevant → **OR-E7 built + headless ✅**: shield bearers, regroup (pull back + lure + re-swarm), rocks that stay + arena. PT7: bearers clear; lure held 6 s now, wall rocks off, first nest wakes the brain. PT8: early wake ✅; 100 % pull back, arena 28. PT9: arena ✅; pull-back now a trap of 8 groups around you, death log in telemetry. PT10: a cliff choke spoiled the test → OR-E9 specced (the brain sees a chokepoint: stops feeding, goes the long way round). PT10.2: lure ✅, stages distinct ✅; lure held 10 s, no lure in the frenzy. **OR-E9 built + headless ✅** (2026-10-24): the brain sees a chokepoint. PT11: lure enticing, frenzy could be harder, balance still off; retro 2026-10-24. **OR-E8 specced** (OR-D66–D73): E8-A anchor ring (4 nests at 32 tiles around ring-1+ brains; while alive the open brain takes only 50–100 %), then E8-B queens, a PT after each. **E8-A built + headless ✅** (2026-10-24). PT12: anchors ✅, anchors + bearers felt like two mechanics → **E8-A2 built + headless ✅** (2026-10-24): anchors are the shield links, each releases a bearer that walks in (links = phase 1) PT12.2: links ✅, siege runs dry once the nests die → **E8-B queens built + headless ✅** (2026-10-24): any nest death releases queens (2 alive, escort, 3 biters per 4 s on top of the surges). PT13: queens on time, too easy to pick off → hold 40–50 tiles out, retreat when you come within 25 (built + headless ✅). PT13.2: queens mostly irrelevant, ~0 HP/s after the first 30 s → **OR-E10 built + headless ✅**: director from the wake, wake out of the brain once the nests are dead, continuous stream while calm (regression: a two-gap choke goes unseen, Q38). PT14: wake ✅, better feel, danger only a little up → **OR-E11 built + headless ✅**: 4 queens 50–70 tiles out are the stream, the director ramps their rate while you're calm. PT15: fine; queens mostly walking, trap packs huddle → OR-E12 (queens all around, spawn while walking) + OR-E13 (trap closes the circle) specced; **OR-E12 built + headless ✅**. PT16: queens all around a huge improvement, danger through the wake; trap still doesn't circle → OR-E13 built (ring tightens; far side filled by new biters). PT17: better; first fight with danger over the whole fight (ended at 30 HP); the bait spring doesn't land yet. **Balance pass specced** (2026-10-24, OR-D97–D103): ~150 s, spikes on purpose, 4 queens from the wake + cap 800, trap ring to 12 tiles, frenzy 250 / ×3, brain 4000 HP, one set per PT; **BP-1 built + headless ✅** (4 queens at the wake start, cap 800). PT18: died (worms, head crush), queens ✅, circle not felt → **BP-2 + no worms (rings 0–1) + no head crush built** (headless: ring still doesn't tighten, Q42). PT19: lost at 151 s, felt okay; circle closed in game, but trap + surge 2 stacked → **OR-D107 built** (surge waits 5 s after the spring). PT20: **won** (318 s, 93 HP), trap worked well, frenzy weak, too long → **BP-3 built**. PT21: lost at 220 s before the frenzy (102 touching after a spring, Q44) → **BP-4 built** (brain 4000 HP). PT22: shorter ✅, frenzy a wall, died to own grenades → **OR-D109–D111 built** (frenzy cap 400, brain 3000 HP, own damage logged). PT23 **won** (194 s, 128 HP left) → **done for now** (OR-D112, 2026-10-24) | Parked: tutorial pass (step 46) once every ring has its kit; was: Q44 (trap spike ceiling), Q43 (pull-backs); Q42 (trap circle needs a mechanic?); Q38 (straight-in biters vs the choke reaction); PT10.4 (a choke) open |
| [ring-feel-plan.md](ring-feel-plan.md) | What ring 2 and beyond should feel like, starting from a summary of rings 0 and 1 | **Interview done** 2026-10-25 (RF-D1–D43): ring 2 = power fantasy + war (war state, retake armies, RTS hive on one shared hive-AI module with an influence map, forward outposts, digestion pools later, nothing on the map) | Effect applied to ring2-challenge (R2-D27, 4e1 / 4e2; RF-D44–D53 → R2-D30–D32, 4e1b, 2026-10-26); later: ring-feel Q9 (order of the other RTS parts) |
| [ring-layout-plan.md](ring-layout-plan.md) | Rings as bands around the safe zone; oil only from ring 1 on | R1 built + headless ✅ (2026-10-18, 5 seeds): ring = grid layer (4 / 12 / 20 territories), no oil in ring 0 or the safe zone, 6 guaranteed wells in the closest ring-1 territory | **In-game check on a new map** |
| [ring2-challenge-plan.md](ring2-challenge-plan.md) | Ring 2: which tech it gates, a much bigger base with distance to fight through to the brain | Brainstorm done 2026-10-24 (R2-D1–D18): uranium gate, districts linked to the brain, siege campaign, radius 150 (ring 2 = hive belt), no worms, creep + egg pods, tank allowed, J 0.2, guaranteed uranium. Interview done (R2-D19–D26): water territories in **every ring** get their base on the biggest land spot (no land → claimed), uranium in the spawn-facing district of the 3 closest ring-2 territories, 4 districts (tanky-spawner hearts) at 115 tiles as the brain's shield links, fallen 20 min, creep blotches by map gen. **R2-E1 spec approved** 2026-10-24 (build steps 4a–4i). **4a ✅** (2026-10-25, in game): J 0.2 in ring 2+, uranium only from ring 2, no worms in any ring, anchors only in ring 1. **4b built + headless ✅**: water territories in every ring get their base on a land spot (0 claimed at map gen on 3 seeds, was 5–12); oil follows the moved brain. In game ✅; then **B-I10 fixed** (brains jump to their base at once, in game ✅). **4c ✅** (headless + in game 2026-10-25), **4d ✅** (in game 2026-10-25): a 1.5 M uranium patch under the spawn-facing district of the 3 closest ring-2 territories: 4 districts per ring-2+ base (violet tanky-spawner heart + 6 nests, 115 tiles out, on land), regrow with the base | Q40 / Q41 answered (R2-D30–D32 from RF-D44–D53). **4e1b PT2 done 2026-10-26**: works, far too easy (23–53 s per district, 0 HP lost), brutes don't read; next: **4e1c big biters in the garrison** (R2-D34), then PT3, then 4e2 retake army, 4f core fight, 4e3 founders, 4e4 roles |
| [connectome-layout-plan.md](connectome-layout-plan.md) | World layout: sectors form spiral neurons (dendrites = arms) in one Connectome, the Cerebrum at the centre; tier along the dendrite replaces rings; poor resources outside, rich inside | Brainstorm 2026-12-18: layout, tiers, sizes, start, resources decided (CL-D1–D25), nothing built | Prototype CL1–CL4 (Python sketch → noise test mod → headless render → in game) |
| [test-base-plan.md](test-base-plan.md) | `/cheat-base <tier>` in `cheating-mod`: stamp a stored blueprint base on any new map, so crusade work needs no hand-built base or old saves | Interview (2026-10-23), nothing built. Decided: keep it simple, real supply chain, normal crusade trigger (TS-D4–D6); stamp by hand in the next crusade target, blueprint = defence + ammo + power from pre-filled chests, miners by hand (TS-D7–D8); crusade-test launch config with power armor, bots and research per ring (TS-D9) | Open questions TS-Q3, Q5–Q8, Q12–Q14 (tiers, terrain, evolution, headless, launch config) |
| [planning-structure-plan.md](planning-structure-plan.md) | This roadmap, the inbox, plan headers | Shared with CampCore as user skills (2026-11-22) | Pick a milestone (PS-Q1) |
| [archive/](archive/) | Old map-gen approach, old overlay bugs | Archived 2026-10-17, don't use | |
| [docs/commands.md](../docs/commands.md) | In-game test commands | Living reference | |

## Open threads, roughly in order

| # | Thread | Plan | Blocked by |
|---|--------|------|------------|
| 1 | **Challenge feel**: first ring done; rings beyond the first continue in 1b (oil ring), which also covers P2 (arsenal) | challenge-feel | — |
| 1a | **Ring layout**: in-game check of R1 (new map) | ring-layout | — |
| 1b | **Oil ring challenge**: **done for now** (PT23 won, OR-D112, 2026-10-24). Parked for the tutorial pass (step 46): length (wake gap), frenzy cap vs queen biters, Q42–Q44, Q38, PT10.4 | oil-ring-challenge | Every ring has its kit |
| 1d | **Ring 2 challenge**: R2-E1 spec approved, 4a + 4b done, 4c + 4d done; ring 2 is now a war (ring-feel); 4e1 war state + district fight done (PT1: too easy, means nothing yet → R2-D29); Q40–Q41 answered by ring feel (R2-D30–D32); **4e1b PT2 done** (far too easy → 4e1c big biters, R2-D34), then 4e2 retake army, 4f core fight, 4e3 founders, 4e4 roles; then 4g–4i one at a time (4b also moves water brains onto land in rings 0–1) | ring2-challenge | — |
| 1c | **EB4** niche units, only when a problem calls for them (e.g. oil-ring Q3, enemy mix). Also decides which EB2 test units to promote or remove | enemy-balancing | challenge-feel / oil-ring problems |
| 2 | **Arena** AR2 build, AR3 feel test | vision (arena section) | — |
| 3 | **Player punch** PP1 gun damage ×3 for pistol + SMG (now E1-1 in challenge-feel), PP2 checkpoint table | vision (arena) + enemy-balancing D9/D23 | — |
| 4 | **EB5** use niche units in challenges and crusades, maybe spawners | enemy-balancing | EB4 |
| 5 | **EB6** tune HP, damage, numbers per ring | enemy-balancing | EB5 |
| 6 | Map-gen validation in game (seeds, tiers, terrain) | territory-mapgen step 8 | — |
| 7 | Workspace cleanup, packaging, harness script | workspace-migration 9–11 | 9: wait a few days |
| 8 | Phase J: waypoint migration | vision | Phase I |
| 9 | Later ideas: army templates, smarter crusade AI, play telemetry | vision, enemy-balancing Q1 | EB5 |
| 10 | **Test base** for crusade work: interview, then crusade-test launch config + `/cheat-base` | test-base | Starts when crusade work starts |

## Not yet specified (fog)

Things we know are coming but can't phrase as a clear question yet. When one becomes a question, move it into the open questions of the plan that owns it and delete it here.

| Topic | What we know so far | Likely plan |
|-------|---------------------|-------------|
| Rings 0–1 as a tutorial | Once every ring has its kit, revisit rings 0 and 1 so they teach what later rings need; they may change (user, 2026-10-24). Ring-1 candidates in oil-ring step 46 | challenge-feel, oil-ring-challenge |
| Destination of the POC | Phases A–I exist, but there is no line for "playable first version" or a mod portal release | vision |
| Recapture without a crusade | Should territories also turn hostile by timer, pollution or neighbours? Crusades already cover the main case | territory-recapture |
| What changes per challenge ring | More than wave size and tier: more spitters, extra mechanics, "more complicated" challenges (vision 1a) | vision, enemy-balancing |
| Guardian strength | Guardians and rallies are known to be far too strong (H-6), no direction yet. The head-only brain is much harder to kill than the wyrm was (territory-brain B4, 2026-10-17); medium and big brains out-regenerate railgun and nukes (B-I11): tweak later | enemy-balancing EB6 |
| Vanilla nests on Nauvis | Placement decided: our map-gen patterns replace vanilla nest and worm autoplace ([hive-layout-plan.md](hive-layout-plan.md) L-c, 2026-10-17). Still open: do bases expand, and what about expansion parties that still attack (vision 11a, 12)? | vision |
| Smarter crusade AI | The POC is easy to fool with decoys. Ideas and prior work (influence maps, combat outcome prediction, layered AI) listed, nothing decided ("Later: smarter crusade AI") | vision |
| Army and challenge templates | Unit mixes are hard-coded today. Templates by distance, evolution, territory ("Later: templates") | vision, after EB5 |
| Niches that need script | Skirmisher/kiting (D29 parked), healer/buffer (no data-only way) | enemy-balancing, after EB4 |
| Play telemetry | Collect fight data while playing, to tune effort bands (EB Q1). First concrete part: a per-second challenge CSV in [oil-ring-challenge-plan.md](oil-ring-challenge-plan.md) OR-E2 (Q13) | enemy-balancing, oil-ring-challenge |
| Territory brain (hive) | Build part → [territory-brain-plan.md](territory-brain-plan.md) (brain, bases, water, regrowth). Still fog here: new challenge trigger, "dumb" units after the brain dies. Every territory gets its own brain, and **the brain is the guardian**. One base per territory: the brain base, no other enemy bases ([hive-layout-plan.md](hive-layout-plan.md) L-b). Killing it wins the territory. The challenge starts when you get close to the brain or attack structures near it. Brain dead → no challenge AI and no crusade AI from that territory (the hard part is making challenge and crusade feel smart, not making "dumb" feel dumb). A crusade carries a small mobile brain unit, which grows into a stationary brain at the rally spot when the crusade wins. Shield units guard the static brain, or the brain unit while a crusade carries it. Wyrms were a POC guardian and may not stay guardians. Engine: a dormant `segmented-unit` (speeds 0) stands still in its territory and fights back (EB3c C1). Open: a head with 0–1 segments and a brain sprite (untested; docs only give max 63 segments). From inbox 2026-10-17 | vision |
| Hive base layout | Map-gen part → [hive-layout-plan.md](hive-layout-plan.md). One central building (the brain) with buildings around it. No walls (they'd block the enemy AI more than the player). The challenge starts when the player gets "close enough", and what that means depends on the layout. Engine levers (2.1.21 docs; (1) proven by L1–L3): (1) **map gen**: spawner/worm `autoplace` with a noise expression; `voronoi_spot_noise` with the same input, seed, grid and jitter as our territory `voronoi_cell_id` should give the distance to the territory centre, which allows rings; (2) **script layout**: `create_entity` + `can_place_entity` / `find_non_colliding_position` once the centre chunk is generated (`on_chunk_generated`, `request_to_generate_chunks`); (3) **growth over time**: script adds buildings one by one (fits the crusade's growing brain). **Decided: bases regrow over time** after a won crusade, since map gen builds a base only once (user, 2026-10-17, hive-layout L-i3); (4) **engine expansion**: `build_enemy_base` / `build_base` command, `on_biter_base_built` returns what got built so script can swap it; (5) **ground**: `set_tiles`, `create_decoratives`, spawner `spawn_decoration` for creep that thickens towards the core | vision, with territory brain |
| Brain aura instead of the pinging shockwave | PT5 (2026-10-23): the shockwave looks fine for now. Later: a **constant area effect** around the brain during the fight (psychic aura, moss / fungus spreading) instead of on/off pings. Needs new art ([oil-ring-challenge-plan.md](oil-ring-challenge-plan.md) OR-D39) | oil-ring-challenge, enemy-balancing |
| Free territories as crusade targets | Territories whose brain can't be placed (point on water) start **claimed** with no base ([hive-layout-plan.md](hive-layout-plan.md) L-i). Crusades target the **furthest** claimed territory and cost more with distance (`crusade.lua`), so far-out free territories become the first targets, a decoy far from the base. Unsure how to handle (user, 2026-10-17). Softened (B4, 2026-10-17): a water territory only turns claimed once the player explores the chunk with its point, so crusades only go after explored ones. User dislikes the "claimed only after exploring" behaviour but accepts it for now. **Mostly gone with ring-2 step 4b** (R2-D20, built 2026-10-25): water territories in every ring get their base on land; only territories with no land stay free (none on 3 test seeds). | vision, smarter crusade AI, ring2-challenge |

## Out of scope

Decided **not** to do. "For now" means it may come back with a new decision; "No" means settled.

| Item | Status | Source |
|------|--------|--------|
| Copying Vulcanus terrain or biomes | No, a separate terrain project | territory-mapgen Goal |
| Old-save support | No, players start a new game | EB D36 |
| Building a staging nest when none exists | No, no nest means no crusade | vision G-3 |
| Scripted regen for guardians and rallies | No | vision H-6 |
| Sea wyrm | For now, earth wyrm first | EB D15, E8 |
| Slow or knockback ammo for the player | For now (gun damage ×3 is in, PP1 / CF-D8) | EB D9 |
| Slowing the player in the arena | For now, maybe later | vision AR-a |
| Art for the rally | For now, a white rectangle placeholder | vision H (7c) |
| Remote building triggering a challenge | For now, plain vanilla in the POC | vision Q5a |
| Studying the Rampant mod for the smarter crusade AI | No, too close to copying someone's work since we'd adapt a lot. Use the general sources instead (2026-10-23) | vision "Later: smarter crusade AI" |

## Issues across plans

Found while building this roadmap (2026-10-17). Fixed ones are struck through.

| # | Issue | Where |
|---|-------|-------|
| R1 | ~~Two outdated plans next to active ones.~~ Moved to `plans/archive/` (2026-10-17). | |
| R2 | ~~`plan.md` too broad a name, outdated Decisions.~~ Renamed to `territory-mapgen-plan.md`, Decisions updated (2026-10-17). | |
| R3 | ~~Stale second `## Open questions` block (AR-a … PP-c).~~ Deleted (2026-10-17). | |
| R4 | ~~`test-plan.md` duplicates `docs/commands.md`.~~ Removed by user (2026-10-17). | |
| R5 | ~~EB2 unchecked though done.~~ Ticked (2026-10-17); test units stay until EB4. | |
| R6 | ~~Outdated "recapture needs control.lua" note.~~ Marked as answered (2026-10-17). | |
