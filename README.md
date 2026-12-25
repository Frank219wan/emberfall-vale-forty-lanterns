# Emberfall Vale — Light the 40 Lanterns: 12 Landmarks, 9 Villagers, One Fox

**40 lanterns · 12 landmarks · 24 ember shards · 30 golden moths · 9 villagers ·
6 main quests · 6 errands · 3 beacons · 6 biomes · 5200×3800 world · 30+ cozy
interactions · 1 fox** — an open world where every lantern you pass catches your
light and stays lit, so the road you have travelled burns behind you.

[![make.fun · best-open-world-game-20261224-0000](https://make.fun/badge/best-open-world-game-20261224-0000.svg)](https://make.fun/bounty/best-open-world-game-20261224-0000?utm_source=github&utm_medium=readme&utm_campaign=best-open-world-game-20261224-0000)
[![rank](https://make.fun/badge/best-open-world-game-20261224-0000/Frank219wan/emberfall-vale-forty-lanterns/rank.svg)](https://make.fun/bounty/best-open-world-game-20261224-0000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-open-world-game-20261224-0000)
[![reward](https://make.fun/badge/best-open-world-game-20261224-0000/Frank219wan/emberfall-vale-forty-lanterns/reward.svg)](https://make.fun/bounty/best-open-world-game-20261224-0000?utm_source=github&utm_medium=readme&utm_campaign=best-open-world-game-20261224-0000)

An original open-world adventure that plays **fully offline** in a desktop browser.
One self-contained file (`game/index.html`), zero assets, zero network requests —
every tree, house, beacon and firefly is drawn in code on a canvas.

> Entry for the make.fun bounty **"Make the best open world game"**:
> https://make.fun/bounty/best-open-world-game-20261224-0000

## The story

The three beacons of Emberfall Vale have gone dark, and the old roads are black.
You are **Wren**, lantern-bearer of Emberwick Village. **Every road lantern you
pass catches your light and stays lit** — forty of them line the vale, and the
world visibly changes behind you. Elder Mira sends you across a living vale —
pine forest, wheat fields, a lake with its light, amber dunes and a snow-capped
spire — to gather ember shards, light the beacons and the eight summit lanterns,
and climb to the Sunspire Tower before dawn. Progress is saved in your browser:
lit lanterns stay lit between visits.

## How to play

Open `game/index.html` in any desktop browser (double-click works; it runs from
`file://`). Or build the bundle first:

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# validates the offline bundle, copies game/ + screenshots/ to out/ and
# writes out/dossier.json with the vendored make.fun library
# then open out/game/index.html
```

### Controls

| Input | Action |
|---|---|
| **WASD / arrow keys** | Move (on foot or driving the ember-cart) |
| **Shift** | Sprint (drains stamina; sand slows you down) |
| **E** | Context interact: talk · accept errands · ride the cart · light a beacon · pet Miso / the cat · feed ducks & rabbits · sit at a campfire or swing · fish · shake apple trees · pick flowers · ring wind chimes · build a snowman · fly a kite · stomp puddles · play bubbles with Pip · garden · collect honey · weave Miso a flower crown · dye your lantern · row the boat · soak in the ember spring · stand under Rainbow Falls · make a wish · use the telescope · join the market band · ring the village bell · dig up Miso’s treasure · hide-and-seek · throw snowballs · take photos · share the umbrella |
| **F** | Gift a villager (flowers / apples / soup / fish / pumpkins / strawberries / honey) · otherwise wave, then dance · whistle Miso back if she is far |
| **M** | Full parchment map with landmarks, lanterns, route and legend |
| **Mouse click on minimap** | Set a custom waypoint (teal route) |
| **N** | Toggle sound (WebAudio chimes) |
| **P / Esc** | Pause |
| **R** (start screen) | Reset the saved road |

## What's in the world

- **A 5200 × 3800 open world** with six biomes: meadow, pine forest, wheat fields,
  lake & river, amber desert with an oasis, and snowy Sunspire heights — joined by
  roads you can cross on foot or by vehicle.
- **40 road lanterns** — the signature mechanic. Passing one lights it permanently
  (banner, chime, +2 coins, saved progress); lit lanterns glow on the minimap and
  the full map, so the road you have travelled burns behind you. The **8 summit
  lanterns** on the dune road to the Sunspire are a quest of their own.
- **12 named landmarks**: Emberwick Village, Windmill Fields, the Old Mill, the Stone
  Circle, Crystal Cave, Lake Seral Light, Amber Oasis, Sunspire Tower, Emberwood
  Hollow, Riverbend Market, Dune Watchtower and the Harvest Fair. Discovering each
  one is announced and rewarded.
- **A 6-quest story chain** with a golden dotted route, destination flag, distance
  readout, compass strip, minimap and a full map — you always know where the road leads.
- **6 villager errands** (talk to accept, follow the teal route, deliver for coins):
  ember-buns for the Harvest Fair, river-glass, a lost kite, lake-water for the
  Crystal Cave, a signal mirror, and spice sacks for the oasis.
- **24 collectible ember shards**, three lightable **beacons** with real fire, and a
  **"Vale lit %"** score across lanterns, shards, beacons and landmarks.
- **A rideable ember-cart** with headlights and dust trails for crossing the vale fast.
- **9 villagers with daily routines** (Elder Mira, Bram, Sella, Old Fenwick, Pip,
  Maris, Zahra, Tamsin the Trader, Wold the Beekeeper): bakery and well in the
  morning, market / fields / lakeshore at midday, campfire songs at dusk. They
  greet you with speech bubbles, remember gifts with **friendship hearts**
  (everyone has a favourite gift), and give back coins and soup as you grow close.
- **Miso the fox**, your companion: she bounds after you with a wagging tail,
  rides in the ember-cart, digs up shiny coins, and melts when petted (E).
  Around her the vale is alive — a sunbathing **village cat** to pet, **ducks**
  to feed at Lake Seral, **rabbits** that startle and forgive, **butterflies**
  that follow your bouquet, and **birds** that burst from the trees when you sprint.
- **Warm little interactions everywhere**: toast marshmallows and make soup at
  **campfires**, a **fishing** timing game at two docks, **apple trees** to shake,
  **flower patches** to pick, a creaky **swing**, **wind chimes**, a **snowman**
  to build on the summit road, a **kite** at the Harvest Fair, **puddles** to
  stomp, **Pip's bubble game**, and **fireflies** to catch into a glowing jar at
  night. Footprints fade behind you and the grass bends under your feet.
  Your pockets (bouquets, apples, soup, fish, firefly jar) ride in the HUD.
- **Sixteen more ways to play** (round three): sow, water, hum to and harvest a
  **village garden** (pumpkins and strawberries, both giftable); collect **honey**
  from Wold’s hive; weave **Miso a flower crown** at the craft stump; **dye your
  lantern** rose, teal, violet or apple-green at the market dye pots; **row the
  little boat** across Lake Seral with Miso in the bow and a duck escort; soak in
  the **ember spring**; stand under **Rainbow Falls** (rainbows also follow rain);
  toss a coin in the **wishing well**; **stargaze** through the watchtower
  telescope; join the **market band** in a tap-on-the-beat rhythm game; **ring
  the village bell** and watch everyone wave; follow Miso’s nose to **three
  buried treasure tins**; play **hide-and-seek** with Pip (listen for giggles);
  **throw snowballs** for Miso to chase; **take photos** at the lake viewpoint
  while everyone poses; and carry the **big umbrella** — in the rain a villager
  will hurry under it and stay for a chat. Garden, crown, lantern colour,
  treasure, wishes and photos all save between visits.
- **A living sky**: 4-minute day cycle with golden hour, dusk tint, night fireflies,
  plus changing weather — rain, drifting amber leaves, and **ember storms** whose
  gusts shove you sideways once the beacons start to wake.
- **30 golden moths** drift over the vale; pass close to gather one (+3 coins,
  counted in the HUD next to your pockets).
- **Round-2 visual overhaul**: a closer 2.5D camera (big subjects, foreground
  silhouettes, long shadows), taller lanterns with light pools and sky beams so
  the Lantern Road reads at a glance, a 40-pip lantern track in the HUD, and a
  denser ground layer — clover, pebbles, mushrooms and fallen logs everywhere.
- **Hand-drawn characters, one notch more lifelike**: Wren and every villager
  have natural proportions, layered hair under shaded hats, eyes with iris and
  catchlight, brows, noses and blush; coats shade and fold as they move, arms
  swing opposite the legs with real elbows, boots land with soft contact
  shadows. Miso got fur shading, a chest-fluff zigzag, ear tufts and paws.
  Still warm storybook, never uncanny.
- **Painterly art pass**: watercolour washes and broken brush strokes over the
  vale floor, a three-layer parallax horizon (ridges, pine line, low sun, mist)
  dissolving into the ground, volumetric god-rays, drifting mist bands, dusk
  fireflies and a warm colour grade. Trees are layered canopies with shadow
  bellies and golden rim light; houses gained timber framing, shingled roofs,
  dormers, flower boxes and curling chimney smoke. HUD panels are parchment-
  grained wood with corner diamonds and drop shadows.
- **HUD**: quest card with objective progress bar, lantern/shard/beacon/landmark/
  errand/coin counters, event banners, stamina bar, clock with day-progress bar,
  weather, interact prompts and dialogue boxes. Hero start screen, pause, and a
  completion screen with your time, lanterns lit and discoveries.

Art direction (via the UI/UX Pro Max design skill): warm amber, cream parchment and
rust with deep-teal accents, bold blocky shapes and high contrast — deliberately
avoiding the generic blue-purple gradient look.

## Screenshots

`screenshots/` holds the 4 bounty shots, all real renders of the game:

1. `01-hero-cover.jpg` — golden hour in Emberwick: Wren, Miso and the ember-cart large in frame, timber houses and the lit Lantern Road behind them
2. `02-forty-lanterns-night.jpg` — night on the mill road: all 40 road lanterns lit, their trail running into the dark vale
3. `03-rowing-miso-lake.jpg` — rowing Miso across Lake Seral past the lighthouse, duck escort, rainbow
4. `04-map-lantern-road.jpg` — the full parchment map: 12 landmarks, quest route, lanterns lit so far

They can be re-captured any time with the built-in staging modes:
`game/index.html?demo=hero|night|boat|map` (plus `game|vehicle|quest|storm|market|hollow|harvest|watch|cozy|lantern`),
or by running `python capture-screenshots.py` (playwright + chromium).

## Project layout

```
main.ts                  Node 22 entry: validates + copies the bundle to out/
game/index.html          The whole game (inline CSS/JS, canvas, offline)
screenshots/             4 JPEGs (1280x720, each under the 256 KiB dossier cap) for the bounty listing
vendor/makefun-game.ts   From the official make.fun kit — added unchanged at submission
LICENSE                  MIT
```

## License

MIT — see `LICENSE`. All names, places and artwork are original.
