# x-explorax-minimax-m4-vs-opus55-halftone-rally

Author / 作者 / 作者 / 作者 / 제작자: @exploraX_（m0h）

[Original source / 原帖 / 原帖 / 原投稿 / 원문](https://x.com/exploraX_/status/2129472318925652425)

[English](#en) · [简体中文](#zh-cn) · [繁體中文](#zh-tw) · [日本語](#ja) · [한국어](#ko)

## Original / 原文

```text
MiniMax M4 vs Opus 5.5 — same-prompt Three.js comic-ink rally racer
```

### Model evidence / 模型依据

```text
Author claim: MiniMax M4 vs Claude Opus 5.5, same prompt, zero external 3D assets. Not independently re-run.
```

### Original prompt / 原始提示词

```text
Build: HALFTONE RALLY, a comic-ink arcade car racer (three.js), self-evaluating loop
You are building a small, complete browser racing game: six chunky retro rally cars race three laps of an invented coastal cliff circuit, rendered as a moving comic book. Flat two-tone cel shading, navy ink lines, halftone dots in the shadows, print misregistration, anime speed lines, comic burst stars, impact frames and a cut-away crash beat. Gameplay is small but complete. The point of the project is how it looks and how it moves. Work in autonomous loops: build, capture, judge against the rubric, fix, repeat. Do not stop until the stopping condition fires.

The bar: someone scrolling X sees a clip and thinks it is a trailer for an indie cartoon racer from a small studio. Then they learn it is plain JavaScript with no model, texture or font files.

Reference (style only)
../vib3coded-animation-study/STUDY.md and its frames/ hold a frame-by-frame study of a hover-ship racer with this look. Copy its rendering techniques and its FX timing, never its content. Do not use a floating track over clouds, kites, a pinwheel, a stacked tower, hover ships or the name on its start gantry. Do not name or imitate any existing game.

Stack and rules
Work in this folder (halftone-rally/). git init it if it is not a repo yet. Commit after every iteration.
three.js r185 as ES modules from a vendored copy in vendor/ (copy ../games/desert-rats-3d/vendor/), loaded with an import map. No bundler, no npm, no other dependencies.
https://t.co/H56Y9tkCZm is a no-store static server on port 9161 (launch.json name halftone-rally).
Modules:
src/main.js (boot, loop, modes), src/game.js (race flow, laps, positions, results), src/input.js, src/camera.js, src/hud.js, src/audio.js, src/debug.js
src/render/toon.js (toon material with halftone), src/render/post.js (ink edge pass, grain, overlay), src/render/decal.js (misregistered ink decals)
src/world/track.js (spline, road, kerbs, walls, dashes, pads), src/world/terrain.js, src/world/sea.js, src/world/sky.js, src/world/props.js (landmarks, gantry, boom gates, signs, palms, huts, boats, balloons, gulls)
src/car/build.js (parametric car builder + 6 presets), src/car/physics.js, src/car/ai.js
src/fx/burst.js (bursts, sparkles, impact frame), src/fx/speed.js (speed lines, boost cones, tyre smoke), src/fx/crash.js (crash beat), src/items.js (pickups, rocket, oil bomb)
src/lib/ (palette, seeded RNG, noise, canvas helpers, geometry helpers)
No downloaded models, textures or fonts. Everything is built from primitives, extrusions, lathes and custom BufferGeometry; every texture is drawn on a canvas at load. UI type uses system fonts (heavy italic, e.g. "Arial Black", Impact) with a navy stroke.
Original design only. Invented car makers and models, invented track and series name. No real brands, badges or sponsors.
Metres, y up. Seeded RNG everywhere. FX and AI run on a game clock that debugAPI can freeze, so every capture is reproducible.
Target 60 fps at 1080p on an M1-class laptop. If something costs frames, optimise it, do not delete the look.
Keep PROGRESS.md as the iteration log.
The game (do not expand this scope)
Track: "Saltcliff Circuit", one closed loop of about 3 km on a single spline, lap about 60 to 70 s at race pace. In order:
Start/finish straight on a harbour quay: start gantry with a "SALTCLIFF RALLY" banner and lights, bollards, fishing boats bobbing in the harbour.
A fast banked sweeper climbing the cliff side: rock face on the inside, low lavender wall and a long drop to the sea on the outside.
The headland hairpin around a red-and-cream striped lighthouse.
A rock tunnel through the headland with ring lights; the exit blows out to bright light for a moment.
The clifftop straight: two boost pads, palms, beach huts on the sand far below, hot-air balloons in the sky.
The cove jump: a ramp crest, a gap with sea under it, a landing on the far cliff.
A descending switchback back down to the harbour.
The harbour boom gates: two striped booms that lower across alternate halves of the road on a 6 s cycle. Then the quay again.
Cars (6): chunky 70s/80s rally cars with oversized wheels, roof light pods, mud flaps, bonnet stripes and door roundels. Each has its own silhouette and one strong colour:
player "Bramble 77" boxy hatch, coral with cream roof and teal stripe, #7
"Marlin GT" low wedge coupe with a big wing, yellow with navy stripes, #3
"Puffin Van" tall rally van with roof rack, mint with pink band, #12
"Dorado Bubble" round 60s coupe, lavender and cream, #5
"Kestrel Ute" pickup with roll bar, teal with coral, #9
"Oyster Estate" wagon with roof box, cream and pink, #21
Flow: loading lines ("Inking the cliffs", "Painting the sea", "Warming the tyres"), a title screen with the attract mode running behind it, a 3-2-1-GO countdown drawn as comic bursts, three laps, a results card (positions, best lap), best time kept in localStorage. R restarts, Esc returns to title.
Handling (arcade, track-relative): the car's state is distance along the spline, lateral offset, yaw relative to the track, speed and height. This makes walls impossible to tunnel through.
Top speed about 190 km/h, boost x1.4 for 1.2 s. The player must steer through curves; a mild auto-align keeps it friendly.
Space is a handbrake drift: faster yaw, small speed loss, tyre smoke puffs.
Walls clamp the car, cut speed by the impact angle and spray sparkles (a scrape, not a stop).
The jump is ballistic with a squash on landing; a launch pad before the lip guarantees the gap is cleared.
Exaggerated cartoon body motion: lean into corners, squat under throttle, dive under braking, squash and stretch on landing.
AI (5 rivals): speed from curvature lookahead, a racing line with personal offsets, overtakes and blocking, item use (rocket when a car is ahead in range, oil when a car is close behind), light rubber-banding. They bump each other and the player.
Items: spinning yellow star tokens in rows of four at three spots. A token gives either:
Rocket: a fat coral rocket with fins and comic puff smoke, homes gently on the car ahead within 60 m.
Oil bomb: a round navy bomb with a sparking fuse and a white glint, dropped behind.
A hit makes a burst, the car spins one full turn and drops to 35% speed.
Crash: hitting a lowered boom gate above 60 km/h, or a wall nearly head-on above 120 km/h, plays the crash beat (below), then respawns the car on the centre line with 1.5 s of ghosting.
Attract mode (?attract): the player car is driven by AI, no HUD, a scripted lap of the clip beats: grid pull-away under the gantry, an early rocket hit right by the lens (impact frame), overtakes in the sweeper, the tunnel exit flash, boost pads, the jump, and a final crash into the boom gate, then fade to black. This is the X clip.
Controls: WASD or arrows, Space drift, Shift/E fire item, C camera (chase, bumper, TV), H hide HUD, M mute, R restart, Esc title.
Audio (M mutes): procedural WebAudio only: engine tone from rpm and load, a pop for bursts, a whoosh for rockets, a crunch for crashes. Starts on first input.
The look (the whole point)
Palette. Use only these, plus the two-tone lighting of each:

Ink navy #1d1b3a (never pure black anywhere)
Sky #7fd8cc top to #d6f3e8 horizon, a pale sun haze #fff2b8 in one top corner
Road #f7dfc4 / shadow #e3bfa6; kerbs coral #ff6f59 and cream #fff3e3
Walls lavender #a08bdc / shadow #6f5bb0, with a teal rim #3fd6c0
Cliff rock #e0a172 / shadow #a7675e; grass #a8dba0 / shadow #6fa59a; sand #f8e3b0 / shadow #d6b49a
Sea #4cb8c9, shallows #7fd6d2, foam #fff6e6
Accents yellow #ffcf4a, coral #ff6f59, pink #ff5d8f, mint #8fe3c0, teal #2fb5a6, lavender #b9a6ee, cream #fff3e3
Shadow tones shift toward purple, they are never the lit colour made darker.
Toon shading (render/toon.js). One custom material for everything solid:

Two hard tones from N.L (step at about 0.15), smooth normals so shadows fall in big clean shapes, no specular, no PBR, no shadow maps.
Halftone in shadow only: a screen-space dot grid rotated 45 degrees, 6 px cells at 1080p (scale with resolution), dot radius growing with shadow depth, dots in the shadow tone darkened about 12%. Lit areas have no dots.
Soft purple ellipse blob shadows under cars and props instead of cast shadows.
Optional per-face tint jitter of 2 to 3% on terrain so the big shapes are not dead flat.
Ink (render/post.js). A post pass draws navy lines from depth and normal discontinuities (a separate normal pass with FX on their own layer, excluded). Lines are about 2 px at 1080p, thinner with distance, on every silhouette and on creases sharper than about 40 degrees. No black halos on the sky, no line flicker on the road. The same pass adds very light paper grain.

Print misregistration (render/decal.js). Ink decals (lane dashes, chevron arrows, numbers, boost-pad arrows) draw twice: a teal #35cdb8 copy offset 3 px right and 2 px down in screen space, under the navy one. Fixed direction, every decal.

Painted world.

The sea is a flat painted plane: colour bands by depth from a terrain height texture, a cream foam line with a wobbly cut-paper edge that breathes along the coast, small white wave dashes drifting.
Brush-stroke clouds are flat billboards: white, with a lavender underside stroke.
Distant sea stacks and a far coastline are pale lavender silhouettes, fading into the horizon colour.
Faint pencil construction strokes on the road surface, very low alpha.
Terrain. A low-poly headland heightfield: flattened under the road, a real cliff face beside it, carved down to the sea under the cove gap, left high above the tunnel (a portal facade hides the join). Slope picks the colour: steep is rock, flat is grass, low and near water is sand.

Speed.

Thin white anime speed lines radiate from the screen centre across the upper frame, from 70% of top speed and on boost.
Twin exhaust boost cones are white-hot with a lavender edge; they stretch with speed.
Lane dashes stream under the lens.
A soft additive glow on lamps and exhausts (sprites, no bloom pass).
Comic FX (fx/burst.js), with exact timing:

Burst star: 12 to 16 jagged points in 4 layers: navy outer, yellow #ffc94a, coral #ff6a4f, cream core #fff1d6. Random point lengths and rotation; 6 canvas variants drawn at load.

0 ms: scale 0.35
50 ms: overshoot to 1.15
110 ms: settle at 1.0, hold
220 to 300 ms: pop to 1.3 while fading out
Sparkles: 4-point stars (white, plus tan and pink variants), 3 to 6 per hit, scattered. Each grows 0 to 1 in 60 ms, holds 80 ms, shrinks in 120 ms.

Impact frame: if a burst spawns within 7 m of the camera, a full-screen burst covers the frame for 70 ms. Then a pink sparkle blinks at the hit point and the camera shakes for 150 ms. The game clock does not stop.

Crash beat (fx/crash.js):

phaselengthwhat happens
A330 msa burst grows from car size to fill the screen, with sparkles
B150 msflat ink-navy frame with tan 4-point sparkles
C2.6 shard cut to a wider, slower side-on crash cam; the car tumbles end over end along the wall, smearing a white glow trail, sparkles popping
D500 msfade to black
Erespawn (race) or end the clip (attract)
Camera (camera.js). A low chase cam (about 1.5 m up, 5 m back) on a loose spring, so rivals sweep right past the lens. FOV 74 degrees, rising to 90 on boost. It rolls with the track banking (about 0.8 of the bank) plus a little steering lean, and shakes on hits. The TV cam cuts between fixed trackside spots.

HUD. Comic lettering: position ("2ND") huge and italic, lap "LAP 2/3", an item slot in a round badge, small km/h. All in a navy stroke with the same teal misregistration offset. H hides it.

Debug API and tools
window.debugAPI:

setView(name), freezeClock(t), step(ms)
placeCar(i, metresAlongTrack, lateral, kmh), setInput({throttle, brake, steer, drift, fire})
spawnBurst(worldPos), triggerImpact(), triggerCrash(i)
hideHUD(bool)
stats(), which returns fps, frame-time p95, draw calls and triangles.
Named views:

viewwhat it shows
gridstart grid, six cars under the gantry, low behind the player
chase_fastfull speed on the clifftop straight, boost on, speed lines
burst_peaka rocket hit 15 m ahead, frozen at 50 ms
impactthe impact frame
crash_camphase C, mid-tumble
lighthousewide shot of the headland hairpin, the lighthouse and the sea below
tunnel_exita car leaving the tunnel into the light
jumpa car mid-air over the cove
lineupall six cars side by side on the quay, front three-quarter
halftone_macroclose on a shadowed cliff face and wall, to judge the dots
Tools (Python, /usr/bin/python3 with Playwright; real GPU only: WebKit, or Chromium with --use-angle=metal --enable-gpu --ignore-gpu-blocklist; never judge a SwiftShader render):

tools/shots.py: every named view at 1920x1080 into shots/iter_N/.
tools/fxclip.py: steps the frozen clock at 1/30 s and saves frame strips of one burst, one impact frame and the full crash beat. These are judged frame by frame against the timing table, exactly as the reference was studied.
tools/race.py: an AI-only 3-lap race at 4x clock. It writes race.json with: fps p5/p50, lap times per car, item uses and hits, crashes, the maximum wall penetration, any car stuck under 20 km/h for over 3 s, and any car that left the track bounds.
tools/clip.py: records the attract lap at 60 fps, frame-exact, to video/attract.mp4 (silent).
The loop
Numbered iterations. Each iteration:

Implement the current fix list.
Run the server, https://t.co/G7eGM2C5Fo, https://t.co/slwmcQacC6 and https://t.co/0nzqRZvVTp.
Open every image and look at it. Read race.json.
Score every rubric item pass/fail in PROGRESS.md with a short fix list. Be harsh; a maybe is a fail.
Loop.
Do not ask me anything mid-loop.

Stopping condition
Every rubric item passes on two consecutive iterations, or 12 iterations, whichever comes first. Then record video/attract.mp4 and write a final summary in PROGRESS.md: what passed, what is weak, what five more iterations would fix.

Rubric (pass/fail, from the captures and race.json)
Reads as drawn, not rendered. Every solid surface is two flat tones. No gradients on geometry, no specular, no grey default anywhere.
Ink. Navy lines on every car, prop and landmark silhouette and on hard creases. Steady width, no flicker on the road, no halos on the sky, no pure black.
Halftone. Dots only in shadow, steady screen-space cells, no moire or crawl in motion (check two consecutive frames).
Misregistration. Every ink decal has the teal offset copy, same direction and distance everywhere.
Palette. Only the listed colours and their two tones, consistent across all ten views.
Speed reads. At speed: speed lines, stretched boost cones, streaming dashes, camera roll. At rest: none of them.
Burst anatomy and timing. Four layers, 12 to 16 jagged points, the grow/overshoot/settle/pop curve matches the table to within one frame at 30 fps.
Impact frame. It covers the screen for exactly 2 frames at 30 fps, then the sparkle and shake follow.
Crash beat. Phases A to D match the table to within one frame; the cut is hard; the tumble reads end over end.
Camera feel. Spring lag visible (rivals pass close to the lens), roll with banking, FOV kick on boost, no jitter.
Cars. Six distinct silhouettes: at 64 px wide in lineup you can tell each one apart. Wheels spin and steer, bodies lean and squash.
World. Every track section has its landmark, no large bare surface in any view, the sea and the cliffs read as painted.
It races. In race.json all cars finish, no car is stuck, no wall penetration over 0.3 m, items are used and hit, and lap times are within 8% of each other.
It works. Title, countdown, laps, positions, items, boost, drift, crash and respawn, results, best time, restart, attract, camera cycle, hide HUD, mute, with no console errors.
Tech. fps p5 of 60 or better in the race, no z-fighting on decals, no outline gaps or spikes, no popping.
Cold-look test. Shown chase_fast and burst_peak with zero context, a person would say "screenshot from an indie cartoon racer", not "three.js demo". If you hesitate, it fails.
Scope is frozen. Every iteration spends its whole budget on the failed rubric items, worst first.
```

### Source rights / 来源许可

```text
许可未知 · 仅出处链接（不本地再托管）· MIT 只覆盖源码
```

<a id="en"></a>
## English

AI translation, not human-reviewed. Read the original alongside it; translation does not verify the source or grant reuse rights.

```text
MiniMax M4 vs Opus 5.5 — same-prompt Three.js comic-ink rally racer
```

### Method

Three.js comic-ink arcade rally · self-evaluating build loop · comparison video

### Verification

Opened https://x.com/exploraX_/status/2129472318925652425 on 2026-12-07 (Beijing). HTTP 200. Prompt reply opened. Not independently re-run.

### Model evidence (translation)

```text
Author claim: MiniMax M4 vs Claude Opus 5.5, same prompt, zero external 3D assets. Not independently re-run.
```

### Published prompt (translation)

```text
Build: HALFTONE RALLY, a comic-ink arcade car racer (three.js), self-evaluating loop
You are building a small, complete browser racing game: six chunky retro rally cars race three laps of an invented coastal cliff circuit, rendered as a moving comic book. Flat two-tone cel shading, navy ink lines, halftone dots in the shadows, print misregistration, anime speed lines, comic burst stars, impact frames and a cut-away crash beat. Gameplay is small but complete. The point of the project is how it looks and how it moves. Work in autonomous loops: build, capture, judge against the rubric, fix, repeat. Do not stop until the stopping condition fires.

The bar: someone scrolling X sees a clip and thinks it is a trailer for an indie cartoon racer from a small studio. Then they learn it is plain JavaScript with no model, texture or font files.

Reference (style only)
../vib3coded-animation-study/STUDY.md and its frames/ hold a frame-by-frame study of a hover-ship racer with this look. Copy its rendering techniques and its FX timing, never its content. Do not use a floating track over clouds, kites, a pinwheel, a stacked tower, hover ships or the name on its start gantry. Do not name or imitate any existing game.

Stack and rules
Work in this folder (halftone-rally/). git init it if it is not a repo yet. Commit after every iteration.
three.js r185 as ES modules from a vendored copy in vendor/ (copy ../games/desert-rats-3d/vendor/), loaded with an import map. No bundler, no npm, no other dependencies.
https://t.co/H56Y9tkCZm is a no-store static server on port 9161 (launch.json name halftone-rally).
Modules:
src/main.js (boot, loop, modes), src/game.js (race flow, laps, positions, results), src/input.js, src/camera.js, src/hud.js, src/audio.js, src/debug.js
src/render/toon.js (toon material with halftone), src/render/post.js (ink edge pass, grain, overlay), src/render/decal.js (misregistered ink decals)
src/world/track.js (spline, road, kerbs, walls, dashes, pads), src/world/terrain.js, src/world/sea.js, src/world/sky.js, src/world/props.js (landmarks, gantry, boom gates, signs, palms, huts, boats, balloons, gulls)
src/car/build.js (parametric car builder + 6 presets), src/car/physics.js, src/car/ai.js
src/fx/burst.js (bursts, sparkles, impact frame), src/fx/speed.js (speed lines, boost cones, tyre smoke), src/fx/crash.js (crash beat), src/items.js (pickups, rocket, oil bomb)
src/lib/ (palette, seeded RNG, noise, canvas helpers, geometry helpers)
No downloaded models, textures or fonts. Everything is built from primitives, extrusions, lathes and custom BufferGeometry; every texture is drawn on a canvas at load. UI type uses system fonts (heavy italic, e.g. "Arial Black", Impact) with a navy stroke.
Original design only. Invented car makers and models, invented track and series name. No real brands, badges or sponsors.
Metres, y up. Seeded RNG everywhere. FX and AI run on a game clock that debugAPI can freeze, so every capture is reproducible.
Target 60 fps at 1080p on an M1-class laptop. If something costs frames, optimise it, do not delete the look.
Keep PROGRESS.md as the iteration log.
The game (do not expand this scope)
Track: "Saltcliff Circuit", one closed loop of about 3 km on a single spline, lap about 60 to 70 s at race pace. In order:
Start/finish straight on a harbour quay: start gantry with a "SALTCLIFF RALLY" banner and lights, bollards, fishing boats bobbing in the harbour.
A fast banked sweeper climbing the cliff side: rock face on the inside, low lavender wall and a long drop to the sea on the outside.
The headland hairpin around a red-and-cream striped lighthouse.
A rock tunnel through the headland with ring lights; the exit blows out to bright light for a moment.
The clifftop straight: two boost pads, palms, beach huts on the sand far below, hot-air balloons in the sky.
The cove jump: a ramp crest, a gap with sea under it, a landing on the far cliff.
A descending switchback back down to the harbour.
The harbour boom gates: two striped booms that lower across alternate halves of the road on a 6 s cycle. Then the quay again.
Cars (6): chunky 70s/80s rally cars with oversized wheels, roof light pods, mud flaps, bonnet stripes and door roundels. Each has its own silhouette and one strong colour:
player "Bramble 77" boxy hatch, coral with cream roof and teal stripe, #7
"Marlin GT" low wedge coupe with a big wing, yellow with navy stripes, #3
"Puffin Van" tall rally van with roof rack, mint with pink band, #12
"Dorado Bubble" round 60s coupe, lavender and cream, #5
"Kestrel Ute" pickup with roll bar, teal with coral, #9
"Oyster Estate" wagon with roof box, cream and pink, #21
Flow: loading lines ("Inking the cliffs", "Painting the sea", "Warming the tyres"), a title screen with the attract mode running behind it, a 3-2-1-GO countdown drawn as comic bursts, three laps, a results card (positions, best lap), best time kept in localStorage. R restarts, Esc returns to title.
Handling (arcade, track-relative): the car's state is distance along the spline, lateral offset, yaw relative to the track, speed and height. This makes walls impossible to tunnel through.
Top speed about 190 km/h, boost x1.4 for 1.2 s. The player must steer through curves; a mild auto-align keeps it friendly.
Space is a handbrake drift: faster yaw, small speed loss, tyre smoke puffs.
Walls clamp the car, cut speed by the impact angle and spray sparkles (a scrape, not a stop).
The jump is ballistic with a squash on landing; a launch pad before the lip guarantees the gap is cleared.
Exaggerated cartoon body motion: lean into corners, squat under throttle, dive under braking, squash and stretch on landing.
AI (5 rivals): speed from curvature lookahead, a racing line with personal offsets, overtakes and blocking, item use (rocket when a car is ahead in range, oil when a car is close behind), light rubber-banding. They bump each other and the player.
Items: spinning yellow star tokens in rows of four at three spots. A token gives either:
Rocket: a fat coral rocket with fins and comic puff smoke, homes gently on the car ahead within 60 m.
Oil bomb: a round navy bomb with a sparking fuse and a white glint, dropped behind.
A hit makes a burst, the car spins one full turn and drops to 35% speed.
Crash: hitting a lowered boom gate above 60 km/h, or a wall nearly head-on above 120 km/h, plays the crash beat (below), then respawns the car on the centre line with 1.5 s of ghosting.
Attract mode (?attract): the player car is driven by AI, no HUD, a scripted lap of the clip beats: grid pull-away under the gantry, an early rocket hit right by the lens (impact frame), overtakes in the sweeper, the tunnel exit flash, boost pads, the jump, and a final crash into the boom gate, then fade to black. This is the X clip.
Controls: WASD or arrows, Space drift, Shift/E fire item, C camera (chase, bumper, TV), H hide HUD, M mute, R restart, Esc title.
Audio (M mutes): procedural WebAudio only: engine tone from rpm and load, a pop for bursts, a whoosh for rockets, a crunch for crashes. Starts on first input.
The look (the whole point)
Palette. Use only these, plus the two-tone lighting of each:

Ink navy #1d1b3a (never pure black anywhere)
Sky #7fd8cc top to #d6f3e8 horizon, a pale sun haze #fff2b8 in one top corner
Road #f7dfc4 / shadow #e3bfa6; kerbs coral #ff6f59 and cream #fff3e3
Walls lavender #a08bdc / shadow #6f5bb0, with a teal rim #3fd6c0
Cliff rock #e0a172 / shadow #a7675e; grass #a8dba0 / shadow #6fa59a; sand #f8e3b0 / shadow #d6b49a
Sea #4cb8c9, shallows #7fd6d2, foam #fff6e6
Accents yellow #ffcf4a, coral #ff6f59, pink #ff5d8f, mint #8fe3c0, teal #2fb5a6, lavender #b9a6ee, cream #fff3e3
Shadow tones shift toward purple, they are never the lit colour made darker.
Toon shading (render/toon.js). One custom material for everything solid:

Two hard tones from N.L (step at about 0.15), smooth normals so shadows fall in big clean shapes, no specular, no PBR, no shadow maps.
Halftone in shadow only: a screen-space dot grid rotated 45 degrees, 6 px cells at 1080p (scale with resolution), dot radius growing with shadow depth, dots in the shadow tone darkened about 12%. Lit areas have no dots.
Soft purple ellipse blob shadows under cars and props instead of cast shadows.
Optional per-face tint jitter of 2 to 3% on terrain so the big shapes are not dead flat.
Ink (render/post.js). A post pass draws navy lines from depth and normal discontinuities (a separate normal pass with FX on their own layer, excluded). Lines are about 2 px at 1080p, thinner with distance, on every silhouette and on creases sharper than about 40 degrees. No black halos on the sky, no line flicker on the road. The same pass adds very light paper grain.

Print misregistration (render/decal.js). Ink decals (lane dashes, chevron arrows, numbers, boost-pad arrows) draw twice: a teal #35cdb8 copy offset 3 px right and 2 px down in screen space, under the navy one. Fixed direction, every decal.

Painted world.

The sea is a flat painted plane: colour bands by depth from a terrain height texture, a cream foam line with a wobbly cut-paper edge that breathes along the coast, small white wave dashes drifting.
Brush-stroke clouds are flat billboards: white, with a lavender underside stroke.
Distant sea stacks and a far coastline are pale lavender silhouettes, fading into the horizon colour.
Faint pencil construction strokes on the road surface, very low alpha.
Terrain. A low-poly headland heightfield: flattened under the road, a real cliff face beside it, carved down to the sea under the cove gap, left high above the tunnel (a portal facade hides the join). Slope picks the colour: steep is rock, flat is grass, low and near water is sand.

Speed.

Thin white anime speed lines radiate from the screen centre across the upper frame, from 70% of top speed and on boost.
Twin exhaust boost cones are white-hot with a lavender edge; they stretch with speed.
Lane dashes stream under the lens.
A soft additive glow on lamps and exhausts (sprites, no bloom pass).
Comic FX (fx/burst.js), with exact timing:

Burst star: 12 to 16 jagged points in 4 layers: navy outer, yellow #ffc94a, coral #ff6a4f, cream core #fff1d6. Random point lengths and rotation; 6 canvas variants drawn at load.

0 ms: scale 0.35
50 ms: overshoot to 1.15
110 ms: settle at 1.0, hold
220 to 300 ms: pop to 1.3 while fading out
Sparkles: 4-point stars (white, plus tan and pink variants), 3 to 6 per hit, scattered. Each grows 0 to 1 in 60 ms, holds 80 ms, shrinks in 120 ms.

Impact frame: if a burst spawns within 7 m of the camera, a full-screen burst covers the frame for 70 ms. Then a pink sparkle blinks at the hit point and the camera shakes for 150 ms. The game clock does not stop.

Crash beat (fx/crash.js):

phaselengthwhat happens
A330 msa burst grows from car size to fill the screen, with sparkles
B150 msflat ink-navy frame with tan 4-point sparkles
C2.6 shard cut to a wider, slower side-on crash cam; the car tumbles end over end along the wall, smearing a white glow trail, sparkles popping
D500 msfade to black
Erespawn (race) or end the clip (attract)
Camera (camera.js). A low chase cam (about 1.5 m up, 5 m back) on a loose spring, so rivals sweep right past the lens. FOV 74 degrees, rising to 90 on boost. It rolls with the track banking (about 0.8 of the bank) plus a little steering lean, and shakes on hits. The TV cam cuts between fixed trackside spots.

HUD. Comic lettering: position ("2ND") huge and italic, lap "LAP 2/3", an item slot in a round badge, small km/h. All in a navy stroke with the same teal misregistration offset. H hides it.

Debug API and tools
window.debugAPI:

setView(name), freezeClock(t), step(ms)
placeCar(i, metresAlongTrack, lateral, kmh), setInput({throttle, brake, steer, drift, fire})
spawnBurst(worldPos), triggerImpact(), triggerCrash(i)
hideHUD(bool)
stats(), which returns fps, frame-time p95, draw calls and triangles.
Named views:

viewwhat it shows
gridstart grid, six cars under the gantry, low behind the player
chase_fastfull speed on the clifftop straight, boost on, speed lines
burst_peaka rocket hit 15 m ahead, frozen at 50 ms
impactthe impact frame
crash_camphase C, mid-tumble
lighthousewide shot of the headland hairpin, the lighthouse and the sea below
tunnel_exita car leaving the tunnel into the light
jumpa car mid-air over the cove
lineupall six cars side by side on the quay, front three-quarter
halftone_macroclose on a shadowed cliff face and wall, to judge the dots
Tools (Python, /usr/bin/python3 with Playwright; real GPU only: WebKit, or Chromium with --use-angle=metal --enable-gpu --ignore-gpu-blocklist; never judge a SwiftShader render):

tools/shots.py: every named view at 1920x1080 into shots/iter_N/.
tools/fxclip.py: steps the frozen clock at 1/30 s and saves frame strips of one burst, one impact frame and the full crash beat. These are judged frame by frame against the timing table, exactly as the reference was studied.
tools/race.py: an AI-only 3-lap race at 4x clock. It writes race.json with: fps p5/p50, lap times per car, item uses and hits, crashes, the maximum wall penetration, any car stuck under 20 km/h for over 3 s, and any car that left the track bounds.
tools/clip.py: records the attract lap at 60 fps, frame-exact, to video/attract.mp4 (silent).
The loop
Numbered iterations. Each iteration:

Implement the current fix list.
Run the server, https://t.co/G7eGM2C5Fo, https://t.co/slwmcQacC6 and https://t.co/0nzqRZvVTp.
Open every image and look at it. Read race.json.
Score every rubric item pass/fail in PROGRESS.md with a short fix list. Be harsh; a maybe is a fail.
Loop.
Do not ask me anything mid-loop.

Stopping condition
Every rubric item passes on two consecutive iterations, or 12 iterations, whichever comes first. Then record video/attract.mp4 and write a final summary in PROGRESS.md: what passed, what is weak, what five more iterations would fix.

Rubric (pass/fail, from the captures and race.json)
Reads as drawn, not rendered. Every solid surface is two flat tones. No gradients on geometry, no specular, no grey default anywhere.
Ink. Navy lines on every car, prop and landmark silhouette and on hard creases. Steady width, no flicker on the road, no halos on the sky, no pure black.
Halftone. Dots only in shadow, steady screen-space cells, no moire or crawl in motion (check two consecutive frames).
Misregistration. Every ink decal has the teal offset copy, same direction and distance everywhere.
Palette. Only the listed colours and their two tones, consistent across all ten views.
Speed reads. At speed: speed lines, stretched boost cones, streaming dashes, camera roll. At rest: none of them.
Burst anatomy and timing. Four layers, 12 to 16 jagged points, the grow/overshoot/settle/pop curve matches the table to within one frame at 30 fps.
Impact frame. It covers the screen for exactly 2 frames at 30 fps, then the sparkle and shake follow.
Crash beat. Phases A to D match the table to within one frame; the cut is hard; the tumble reads end over end.
Camera feel. Spring lag visible (rivals pass close to the lens), roll with banking, FOV kick on boost, no jitter.
Cars. Six distinct silhouettes: at 64 px wide in lineup you can tell each one apart. Wheels spin and steer, bodies lean and squash.
World. Every track section has its landmark, no large bare surface in any view, the sea and the cliffs read as painted.
It races. In race.json all cars finish, no car is stuck, no wall penetration over 0.3 m, items are used and hit, and lap times are within 8% of each other.
It works. Title, countdown, laps, positions, items, boost, drift, crash and respawn, results, best time, restart, attract, camera cycle, hide HUD, mute, with no console errors.
Tech. fps p5 of 60 or better in the race, no z-fighting on decals, no outline gaps or spikes, no popping.
Cold-look test. Shown chase_fast and burst_peak with zero context, a person would say "screenshot from an indie cartoon racer", not "three.js demo". If you hesitate, it fails.
Scope is frozen. Every iteration spends its whole budget on the failed rubric items, worst first.
```

<a id="zh-cn"></a>
## 简体中文

AI 译文，未经人工审校。请对照原文阅读；翻译不等于核实来源，也不授予再利用许可。

```text
MiniMax M4 vs Opus 5.5 — 同提示词 Three.js 漫画网点拉力赛
```

### 做法

Three.js 漫画网点街机拉力 · 自评构建循环 · 对比视频

### 核验状态

已于 2026-12-07（北京）打开 https://x.com/exploraX_/status/2129472318925652425。HTTP 200。提示词回复已打开。未独立复现。

### 模型依据（译文）

```text
作者声明：MiniMax M4 对 Claude Opus 5.5，同提示词，零外部 3D 资源。未独立复现。
```

### 公开提示词（译文）

```text
构建：HALFTONE RALLY，一部漫画网点街机拉力赛（three.js），带自评循环
你在做一个小而完整的浏览器赛车游戏：六辆块状复古拉力车，在虚构的海崖赛道上跑三圈，画面像在动的漫画。平面双色赛璐璐着色、藏青墨线、阴影里的网点、套印错位、动画速度线、漫画爆炸星、冲击定格和切开的撞车节拍。玩法小但完整。项目的重点是看起来怎样、动起来怎样。用自主循环工作：构建、截图、按评分表评判、修复、重复。停机条件触发前不要停。

标准：有人刷 X 时看到片段，会以为是小工作室独立卡通赛车的预告片。然后才知道这是纯 JavaScript，没有模型、贴图或字体文件。

参考（只学风格）
../vib3coded-animation-study/STUDY.md 及其 frames/ 是一部悬停飞船赛车的逐帧研究，外观接近。只抄它的渲染手法和特效时间，不要抄内容。不要用云上的悬浮赛道、风筝、纸风车、叠起来的塔、悬停飞船或它起点龙门上的名字。不要命名或模仿任何现有游戏。

技术栈与规则
在这个文件夹里工作（halftone-rally/）。还不是仓库就 git init。每次迭代后提交。
three.js r185 以 ES modules 从 vendor/ 的内置副本加载（从 ../games/desert-rats-3d/vendor/ 复制），用 import map。不要打包器、不要 npm、不要其他依赖。
https://t.co/H56Y9tkCZm 是端口 9161 上的 no-store 静态服务器（launch.json 名称 halftone-rally）。
模块：
src/main.js（启动、循环、模式），src/game.js（比赛流程、圈数、名次、成绩），src/input.js，src/camera.js，src/hud.js，src/audio.js，src/debug.js
src/render/toon.js（带网点的卡通材质），src/render/post.js（墨线边缘、纸纹、叠加），src/render/decal.js（套印错位的墨线贴花）
src/world/track.js（样条、路面、路缘、墙、虚线、垫），src/world/terrain.js，src/world/sea.js，src/world/sky.js，src/world/props.js（地标、龙门、挡杆、标志、棕榈、小屋、船、热气球、海鸥）
src/car/build.js（参数化造车 + 6 套预设），src/car/physics.js，src/car/ai.js
src/fx/burst.js（爆炸、火花、冲击定格），src/fx/speed.js（速度线、加速锥、胎烟），src/fx/crash.js（撞车节拍），src/items.js（道具、火箭、油弹）
src/lib/（色板、带种子 RNG、噪声、canvas 辅助、几何辅助）
不要下载模型、贴图或字体。一切用图元、挤出、车削和自定义 BufferGeometry 搭；每张贴图在加载时画在 canvas 上。UI 字体用系统字体（粗斜体，例如 "Arial Black"、Impact），藏青描边。
只允许原创设计。虚构车厂和车型、虚构赛道和系列名。不要真实品牌、徽标或赞助。
单位米，y 向上。到处用带种子 RNG。特效和 AI 跑在 debugAPI 能冻结的游戏时钟上，这样每次截图可复现。
目标：M1 级笔记本 1080p 60 fps。吃帧就优化，不要删掉外观。
用 PROGRESS.md 当迭代日志。
游戏（不要扩大范围）
赛道："Saltcliff Circuit"，单条样条约 3 km 闭环，比赛配速一圈约 60 到 70 秒。顺序：
起终点直线在港口码头：起点龙门挂 "SALTCLIFF RALLY" 横幅和灯、系船柱、港里晃的渔船。
一段爬崖的快速倾斜扫弯：内侧岩壁，外侧矮薰衣草墙和长跌落到海。
绕红奶油条纹灯塔的岬角发夹弯。
穿岬角的岩石隧道，环形灯；出口会短暂爆成亮光。
崖顶直线：两块加速垫、棕榈、远处沙滩小屋、天上热气球。
海湾跳跃：坡顶、下面是海的缺口、对岸崖壁着陆。
下山回头弯回到港口。
港口挡杆：两根条纹杆按 6 秒周期轮流落下挡住半幅路面。然后又是码头。
车辆（6）：块状 70/80 年代拉力车，超大轮、车顶灯组、挡泥板、引擎盖条纹和车门圆标。各有自己的剪影和一种强色：
玩家 "Bramble 77" 方盒子掀背，珊瑚配奶油顶和青绿条，#7
"Marlin GT" 低楔形双门带大尾翼，黄底藏青条，#3
"Puffin Van" 高拉力厢车带行李架，薄荷绿配粉带，#12
"Dorado Bubble" 圆润 60 年代双门，薰衣草和奶油，#5
"Kestrel Ute" 带防滚架皮卡，青绿配珊瑚，#9
"Oyster Estate" 带车顶箱旅行车，奶油和粉，#21
流程：加载文案（"Inking the cliffs"、"Painting the sea"、"Warming the tyres"），标题屏后面跑吸引模式，3-2-1-GO 用漫画爆炸画倒计时，三圈，成绩卡（名次、最快圈），最佳时间存在 localStorage。R 重开，Esc 回标题。
手感（街机、相对赛道）：车辆状态是沿样条距离、横向偏移、相对赛道偏航、速度和高度。墙因此无法穿模。
最高约 190 km/h，加速 x1.4 持续 1.2 秒。玩家必须过弯转向；轻微自动回正保持友好。
空格是手刹漂移：偏航更快、速度略掉、喷胎烟。
墙夹住车，按撞击角削速度并喷火花（刮擦，不是急停）。
跳跃是弹道，落地压扁；唇前有跳台保证能过缺口。
夸张卡通车身：入弯侧倾、给油下蹲、刹车前栽、落地压扁拉长。
AI（5 名对手）：按曲率前瞻控速、各有偏移的赛线、超车和阻挡、用道具（前方射程内用火箭，后方贴着时丢油）、轻度橡胶带。它们会互相撞、也会撞玩家。
道具：三处各一排四颗旋转黄星。一颗给下面之一：
火箭：肥珊瑚火箭带翼和漫画烟，60 m 内轻轻追踪前车。
油弹：圆藏青炸弹带火花引信和白闪光，丢在身后。
命中出爆炸，车转一整圈，速度掉到 35%。
撞车：高于 60 km/h 撞下落的挡杆，或高于 120 km/h 几乎正对撞墙，播放下面的撞车节拍，然后在中线重生并幽灵 1.5 秒。
吸引模式（?attract）：玩家车由 AI 开，无 HUD，脚本圈打片段节拍：龙门下发车、镜头旁早早火箭命中（冲击定格）、扫弯超车、隧道出口闪光、加速垫、跳跃、最后撞挡杆，然后淡黑。这就是 X 片段。
操作：WASD 或方向键，空格漂移，Shift/E 放道具，C 镜头（追逐、保险杠、TV），H 隐藏 HUD，M 静音，R 重开，Esc 标题。
音频（M 静音）：只有程序化 WebAudio：按转速和负荷的引擎音、爆炸的 pop、火箭的 whoosh、撞车的 crunch。第一次输入才开始。
外观（全部意义所在）
色板。只用这些，外加各自的双色光照：

墨藏青 #1d1b3a（任何地方都不要纯黑）
天空顶 #7fd8cc 到地平 #d6f3e8，一角淡日晕 #fff2b8
路面 #f7dfc4 / 阴影 #e3bfa6；路缘珊瑚 #ff6f59 和奶油 #fff3e3
墙薰衣草 #a08bdc / 阴影 #6f5bb0，青绿描边 #3fd6c0
崖岩 #e0a172 / 阴影 #a7675e；草 #a8dba0 / 阴影 #6fa59a；沙 #f8e3b0 / 阴影 #d6b49a
海 #4cb8c9，浅滩 #7fd6d2，泡沫 #fff6e6
点缀黄 #ffcf4a、珊瑚 #ff6f59、粉 #ff5d8f、薄荷 #8fe3c0、青绿 #2fb5a6、薰衣草 #b9a6ee、奶油 #fff3e3
阴影色往紫偏，绝不是把受光色直接调暗。
卡通着色（render/toon.js）。所有实体共用一种自定义材质：

由 N.L 得到两档硬色（约 0.15 处分阶），平滑法线让阴影成大块干净形状，无高光、无 PBR、无阴影贴图。
网点只在阴影：屏幕空间点阵转 45 度，1080p 下 6 px 格（随分辨率缩放），点半径随阴影深度增大，点用阴影色再暗约 12%。受光区没有点。
车和道具下用软紫椭圆斑影，不用投射阴影。
地形可选每面 2% 到 3% 色调抖动，让大色块不死平。
墨线（render/post.js）。后处理从深度和法线不连续画藏青线（单独法线通道，特效在自己的层，排除）。1080p 约 2 px，随距离变细，所有剪影和大约超过 40 度的折痕。天空不要黑晕，路面不要线闪。同一通道加很轻的纸纹。

套印错位（render/decal.js）。墨贴花（车道虚线、人字箭头、数字、加速垫箭头）画两次：青绿 #35cdb8 副本在屏幕空间右偏 3 px、下偏 2 px，压在藏青下面。方向固定，每张贴花都这样。

画出来的世界。

海是平涂平面：按地形高度纹理分深度色带，奶油泡沫线带会呼吸的剪纸毛边沿海岸走，小白浪虚线漂。
笔触云是平广告牌：白，底面一笔薰衣草。
远处海蚀柱和远岸线是淡薰衣草剪影，溶进地平色。
路面有极低透明度的铅笔结构线。
地形。低面数岬角高度场：路面下压平，旁边真崖壁，海湾缺口下挖到海，隧道上方留高（门面挡住接缝）。坡度选色：陡是岩、平是草、低近水是沙。

速度。

细白动画速度线从画面中心辐射到上半框，从最高速 70% 起以及加速时。
双排气管加速锥白热带薰衣草边；随速度拉长。
车道虚线从镜头下淌过。
灯和排气有软叠加辉光（精灵，不要 bloom 通道）。
漫画特效（fx/burst.js），时间要精确：

爆炸星：12 到 16 个锯齿尖，4 层：外藏青、黄 #ffc94a、珊瑚 #ff6a4f、奶油芯 #fff1d6。随机尖长和旋转；加载时画 6 个 canvas 变体。

0 ms：缩放 0.35
50 ms：过冲到 1.15
110 ms：落到 1.0，停住
220 到 300 ms：弹到 1.3 同时淡出
火花：四点星（白，加棕和粉变体），每次命中 3 到 6 颗散开。各在 60 ms 从 0 长到 1，停 80 ms，120 ms 缩回去。

冲击定格：若爆炸在镜头 7 m 内生成，全屏爆炸盖住画面 70 ms。然后命中点粉火花一闪，镜头抖 150 ms。游戏时钟不停。

撞车节拍（fx/crash.js）：

阶段长度发生什么
A330 ms爆炸从车大小长到铺满屏幕，带火花
B150 ms平涂墨藏青帧，棕色四点火花
C2.6 s硬切到更宽更慢的侧面撞车镜头；车沿墙头朝下翻滚，拖白光尾，火花爆开
D500 ms淡黑
E重生（比赛）或结束片段（吸引）
镜头（camera.js）。低追逐镜（大约高 1.5 m、后 5 m）松弹簧，对手会从镜头旁扫过。FOV 74 度，加速升到 90。随赛道倾斜滚（约 0.8 倍倾斜）加一点转向侧倾，命中时抖。TV 镜头在固定路边机位切换。

HUD。漫画字：名次（"2ND"）巨大斜体，圈 "LAP 2/3"，圆形徽章道具格，小 km/h。全是藏青描边加同样的青绿套印偏移。H 隐藏。

调试 API 与工具
window.debugAPI：

setView(name), freezeClock(t), step(ms)
placeCar(i, metresAlongTrack, lateral, kmh), setInput({throttle, brake, steer, drift, fire})
spawnBurst(worldPos), triggerImpact(), triggerCrash(i)
hideHUD(bool)
stats()，返回 fps、帧时 p95、draw calls 和三角形数。
命名机位：

机位看到什么
grid起点格，六车在龙门下，低机位在玩家后
chase_fastfull崖顶直线全速，加速开，速度线
burst_peaka前方 15 m 火箭命中，冻在 50 ms
impact冲击定格
crash_camphaseC 阶段，翻滚中
lighthouse岬角发夹、灯塔和下面的海的大景
tunnel_exita车出隧道进光
jump海湾上空中的车
lineup码头上六车并排，前四分之三
halftone_macroclose近看阴影崖壁和墙，评判网点
工具（Python，/usr/bin/python3 加 Playwright；只要真 GPU：WebKit，或 Chromium 带 --use-angle=metal --enable-gpu --ignore-gpu-blocklist；绝不要用 SwiftShader 渲染来评判）：

tools/shots.py：每个命名机位 1920x1080 存到 shots/iter_N/。
tools/fxclip.py：以 1/30 秒步进冻结时钟，保存一次爆炸、一次冲击定格和完整撞车节拍的帧条。按时间表逐帧评判，和研究参考的方式一样。
tools/race.py：AI 独跑 3 圈，时钟 4 倍。写出 race.json：fps p5/p50、每车圈时、道具使用和命中、撞车、最大穿墙、任何低于 20 km/h 卡住超过 3 秒的车、任何离开赛道边界的车。
tools/clip.py：60 fps、逐帧精确录吸引圈到 video/attract.mp4（无声）。
循环
编号迭代。每次：

实现当前修复清单。
跑服务器、https://t.co/G7eGM2C5Fo、https://t.co/slwmcQacC6 和 https://t.co/0nzqRZvVTp。
打开每张图并看。读 race.json。
在 PROGRESS.md 给每条评分表打 pass/fail，附短修复清单。要狠；maybe 就是 fail。
循环。
循环中途不要问我任何事。

停机条件
所有评分项在连续两次迭代都通过，或到 12 次迭代，以先到为准。然后录 video/attract.mp4，在 PROGRESS.md 写最终摘要：过了什么、弱在哪、再五次迭代会修什么。

评分表（pass/fail，根据截图和 race.json）
读起来像画的，不是渲的。每块实体表面两档平色。几何上不要渐变、不要高光、任何地方不要默认灰。
墨。每辆车、道具和地标剪影以及硬折痕上有藏青线。宽度稳，路面不闪，天空无晕，不要纯黑。
网点。只在阴影，屏幕空间格子稳，运动中无摩尔或爬行（查连续两帧）。
套印。每张墨贴花都有青绿偏移副本，方向和距离处处相同。
色板。只用列出的颜色及其两档，十个机位一致。
速度可读。高速时：速度线、拉长加速锥、淌过的虚线、镜头滚转。静止时这些都没有。
爆炸解剖和时间。四层，12 到 16 个锯齿尖，生长/过冲/落下/弹出曲线与表相差不超过 30 fps 的一帧。
冲击定格。30 fps 正好盖住 2 帧，然后火花和抖动跟上。
撞车节拍。A 到 D 与表相差不超过一帧；切换是硬切；翻滚读得头朝下。
镜头手感。弹簧滞后可见（对手贴镜头过），随倾斜滚，加速 FOV 踢，无抖动。
车。六个不同剪影：并排 64 px 宽仍能分开。轮转会转向，车身侧倾和压扁。
世界。每段赛道有地标，任何机位没有大块裸表面，海和崖读起来像画的。
它在赛。race.json 里所有车完赛，没有卡住，穿墙不超过 0.3 m，道具有用有中，圈时彼此差在 8% 内。
它能玩。标题、倒计时、圈、名次、道具、加速、漂移、撞车和重生、成绩、最佳时间、重开、吸引、镜头循环、隐藏 HUD、静音，控制台无错。
技术。比赛 fps p5 至少 60，贴花无 z-fighting，轮廓无缺口或尖刺，无弹出。
冷眼测试。零上下文给 chase_fast 和 burst_peak，人会说「独立卡通赛车截图」，不是「three.js demo」。你犹豫就是 fail。
范围冻结。每次迭代把全部预算花在失败的评分项上，最差的先修。
```

<a id="zh-tw"></a>
## 繁體中文

AI 譯文，未經人工審校。請對照原文閱讀；翻譯不等於核實來源，也不授予再利用許可。

```text
MiniMax M4 vs Opus 5.5 — 同提示詞 Three.js 漫畫網點拉力賽
```

### 做法

Three.js 漫畫網點街機拉力 · 自評構建循環 · 對比影片

### 核驗狀態

已於 2026-12-07（北京）打開 https://x.com/exploraX_/status/2129472318925652425。HTTP 200。提示詞回覆已打開。未獨立重現。

### 模型依據（譯文）

```text
作者聲明：MiniMax M4 對 Claude Opus 5.5，同提示詞，零外部 3D 資源。未獨立重現。
```

### 公開提示詞（譯文）

```text
構建：HALFTONE RALLY，一部漫畫網點街機拉力赛（three.js），帶自评循環
你在做一个小而完整的浏览器赛车遊戲：六輛块状復古拉力车，在虛構的海崖賽道上跑三圈，畫面像在动的漫畫。平面雙色赛璐璐著色、藏青青墨線、陰影裡的網點、套印錯位、动畫速度線、漫畫爆炸星、衝擊定格和切開的撞車節拍。玩法小但完整。項目的重点是看起來怎样、動起來怎样。用自主循環工作：構建、截圖、按評分表評判、修復、重複。停機條件觸發前不要停。

標準：有人刷 X 时看到片段，會以为是小工作室獨立卡通赛车的預告片。然後才知道这是純 JavaScript，沒有模型、貼圖或字體文件。

參考（只學风格）
../vib3coded-animation-study/STUDY.md 及其 frames/ 是一部懸停飛船赛车的逐幀研究，外觀接近。只抄它的渲染手法和特效時間，不要抄內容。不要用云上的懸浮賽道、風箏、紙風車、叠起來的塔、懸停飛船或它起點龍門上的名字。不要命名或模仿任何現有遊戲。

技術棧与規則
在这个資料夾裡工作（halftone-rally/）。還不是倉庫就 git init。每次迭代後提交。
three.js r185 以 ES modules 從 vendor/ 的內建副本載入（從 ../games/desert-rats-3d/vendor/ 複製），用 import map。不要打包器、不要 npm、不要其他依賴。
https://t.co/H56Y9tkCZm 是連接埠 9161 上的 no-store 静态服务器（launch.json 名稱 halftone-rally）。
模組：
src/main.js（啟動、循環、模式），src/game.js（比賽流程、圈數、名次、成績），src/input.js，src/camera.js，src/hud.js，src/audio.js，src/debug.js
src/render/toon.js（帶網點的卡通材質），src/render/post.js（墨線邊緣、紙紋、疊加），src/render/decal.js（套印錯位的墨線貼花）
src/world/track.js（樣條、路面、路緣、墙、虛線、垫），src/world/terrain.js，src/world/sea.js，src/world/sky.js，src/world/props.js（地標、龍門、擋桿、標誌、棕櫚、小屋、船、熱氣球、海鷗）
src/car/build.js（參數化造車 + 6 套預設），src/car/physics.js，src/car/ai.js
src/fx/burst.js（爆炸、火花、衝擊定格），src/fx/speed.js（速度線、加速錐、胎煙），src/fx/crash.js（撞車節拍），src/items.js（道具、火箭、油彈）
src/lib/（色板、帶種子 RNG、噪聲、canvas 輔助、幾何輔助）
不要下載模型、貼圖或字體。一切用圖元、擠出、車削和自訂 BufferGeometry 搭；每張貼圖在載入时畫在 canvas 上。UI 字體用系统字體（粗斜體，例如 "Arial Black"、Impact），藏青青描邊。
只允許原創设计。虛構車廠和車型、虛構賽道和系列名。不要真實品牌、徽標或贊助。
單位米，y 向上。到處用帶種子 RNG。特效和 AI 跑在 debugAPI 能凍結的遊戲時鐘上，这样每次截圖可重現。
目標：M1 級筆電 1080p 60 fps。吃幀就最佳化，不要刪掉外觀。
用 PROGRESS.md 當迭代日誌。
遊戲（不要擴大範圍）
賽道："Saltcliff Circuit"，单条樣條约 3 km 閉環，比賽配速一圈约 60 到 70 秒。順序：
起終點直線在港口碼頭：起點龍門挂 "SALTCLIFF RALLY" 橫幅和燈、繫船柱、港裡晃的漁船。
一段爬崖的快速傾斜掃彎：內側岩壁，外側矮薰衣草墙和长跌落到海。
繞红奶油條紋燈塔的岬角髮夾彎。
穿岬角的岩石隧道，環形燈；出口會短暫爆成亮光。
崖頂直線：两块加速垫、棕櫚、遠處沙灘小屋、天上熱氣球。
海灣跳躍：坡頂、下面是海的缺口、對岸崖壁著陸。
下山回頭彎回到港口。
港口擋桿：两根條紋杆按 6 秒週期輪流落下擋住半幅路面。然後又是碼頭。
车輛（6）：块状 70/80 年代拉力车，超大輪、車頂燈組、擋泥板、引擎蓋條紋和車門圓標。各有自己的剪影和一種強色：
玩家 "Bramble 77" 方盒子掀背，珊瑚配奶油顶和青綠条，#7
"Marlin GT" 低楔形雙門帶大尾翼，黃底藏青青条，#3
"Puffin Van" 高拉力廂車帶行李架，薄荷綠配粉帶，#12
"Dorado Bubble" 圓潤 60 年代雙門，薰衣草和奶油，#5
"Kestrel Ute" 帶防滾架皮卡，青綠配珊瑚，#9
"Oyster Estate" 帶車頂箱旅行車，奶油和粉，#21
流程：載入文案（"Inking the cliffs"、"Painting the sea"、"Warming the tyres"），標題屏後面跑吸引模式，3-2-1-GO 用漫畫爆炸畫倒數，三圈，成績卡（名次、最快圈），最佳時間存在 localStorage。R 重開，Esc 回標題。
手感（街機、相對賽道）：车輛狀態是沿樣條距離、橫向偏移、相對賽道偏航、速度和高度。墙因此無法穿模。
最高约 190 km/h，加速 x1.4 持續 1.2 秒。玩家必须過彎轉向；輕微自動回正保持友好。
空白鍵是手煞車漂移：偏航更快、速度略掉、噴胎煙。
墙夾住车，按撞擊角削速度并噴火花（刮擦，不是急停）。
跳躍是彈道，落地壓扁；唇前有跳臺保證能过缺口。
誇張卡通車身：入彎側傾、給油下蹲、煞車前栽、落地壓扁拉長。
AI（5 名對手）：按曲率前瞻控速、各有偏移的賽線、超車和阻擋、用道具（前方射程內用火箭，後方貼著时丢油）、輕度橡膠帶。它们會互相撞、也會撞玩家。
道具：三处各一排四顆旋轉黃星。一顆給下面之一：
火箭：肥珊瑚火箭帶翼和漫畫烟，60 m 內輕輕追蹤前車。
油彈：圓藏青青炸彈帶火花引信和白閃光，丟在身後。
命中出爆炸，车轉一整圈，速度掉到 35%。
撞車：高於 60 km/h 撞下落的擋桿，或高於 120 km/h 幾乎正對撞牆，播放下面的撞車節拍，然後在中線重生并幽靈 1.5 秒。
吸引模式（?attract）：玩家车由 AI 開，無 HUD，腳本圈打片段節拍：龍門下發車、鏡頭旁早早火箭命中（衝擊定格）、掃彎超車、隧道出口閃光、加速垫、跳躍、最後撞擋桿，然後淡黑。这就是 X 片段。
操作：WASD 或方向鍵，空白鍵漂移，Shift/E 放道具，C 鏡頭（追逐、保險桿、TV），H 隱藏青 HUD，M 靜音，R 重開，Esc 標題。
音訊（M 靜音）：只有程序化 WebAudio：按轉速和負荷的引擎音、爆炸的 pop、火箭的 whoosh、撞車的 crunch。第一次輸入才開始。
外觀（全部意義所在）
色板。只用這些，外加各自的雙色光照：

墨藏青青 #1d1b3a（任何地方都不要純黑）
天空顶 #7fd8cc 到地平 #d6f3e8，一角淡日暈 #fff2b8
路面 #f7dfc4 / 陰影 #e3bfa6；路緣珊瑚 #ff6f59 和奶油 #fff3e3
墙薰衣草 #a08bdc / 陰影 #6f5bb0，青綠描邊 #3fd6c0
崖岩 #e0a172 / 陰影 #a7675e；草 #a8dba0 / 陰影 #6fa59a；沙 #f8e3b0 / 陰影 #d6b49a
海 #4cb8c9，浅滩 #7fd6d2，泡沫 #fff6e6
點綴黄 #ffcf4a、珊瑚 #ff6f59、粉 #ff5d8f、薄荷 #8fe3c0、青綠 #2fb5a6、薰衣草 #b9a6ee、奶油 #fff3e3
陰影色往紫偏，絕不是把受光色直接調暗。
卡通著色（render/toon.js）。所有實體共用一種自訂材質：

由 N.L 得到兩檔硬色（约 0.15 處分階），平滑法線讓陰影成大塊乾淨形狀，無高光、無 PBR、無陰影貼圖。
網點只在陰影：螢幕空間點陣轉 45 度，1080p 下 6 px 格（隨解析度縮放），點半徑隨陰影深度增大，点用陰影色再暗约 12%。受光區沒有点。
车和道具下用軟紫橢圓斑影，不用投射陰影。
地形可選每面 2% 到 3% 色調抖動，讓大色塊不死平。
墨線（render/post.js）。後處理從深度和法線不連續畫藏青青線（單獨法線通道，特效在自己的層，排除）。1080p 约 2 px，隨距離變細，所有剪影和大約超過 40 度的摺痕。天空不要黑暈，路面不要線閃。同一通道加很輕的紙紋。

套印錯位（render/decal.js）。墨貼花（車道虛線、人字箭頭、數字、加速垫箭頭）畫兩次：青綠 #35cdb8 副本在螢幕空間右偏 3 px、下偏 2 px，壓在藏青青下面。方向固定，每張貼花都這樣。

畫出来的世界。

海是平塗平面：按地形高度纹理分深度色帶，奶油泡沫線帶會呼吸的剪紙毛邊沿海岸走，小白浪虛線漂。
筆觸云是平廣告牌：白，底面一筆薰衣草。
遠處海蝕柱和遠岸線是淡薰衣草剪影，溶進地平色。
路面有極低透明度的鉛筆結構線。
地形。低面數岬角高度場：路面下壓平，旁邊真崖壁，海灣缺口下挖到海，隧道上方留高（門面擋住接縫）。坡度選色：陡是岩、平是草、低近水是沙。

速度。

細白动畫速度線從畫面中心輻射到上半框，從最高速 70% 起以及加速时。
雙排氣管加速錐白熱帶薰衣草邊；隨速度拉長。
車道虛線從鏡頭下淌過。
燈和排氣有軟疊加輝光（精靈，不要 bloom 通道）。
漫畫特效（fx/burst.js），時間要精確：

爆炸星：12 到 16 个鋸齒尖，4 層：外藏青青、黄 #ffc94a、珊瑚 #ff6a4f、奶油芯 #fff1d6。隨機尖長和旋轉；載入时畫 6 个 canvas 變體。

0 ms：縮放 0.35
50 ms：過衝到 1.15
110 ms：落到 1.0，停住
220 到 300 ms：彈到 1.3 同時淡出
火花：四點星（白，加棕和粉變體），每次命中 3 到 6 顆散開。各在 60 ms 從 0 長到 1，停 80 ms，120 ms 縮回去。

衝擊定格：若爆炸在鏡頭 7 m 內生成，全螢幕爆炸蓋住畫面 70 ms。然後命中点粉火花一閃，鏡頭抖 150 ms。遊戲時鐘不停。

撞車節拍（fx/crash.js）：

階段長度發生什麼
A330 ms爆炸從車大小長到鋪滿屏幕，帶火花
B150 ms平塗墨藏青青帧，棕色四点火花
C2.6 s硬切到更寬更慢的側面撞車鏡頭；车沿墙頭朝下翻滾，拖白光尾，火花爆開
D500 ms淡黑
E重生（比賽）或结束片段（吸引）
鏡頭（camera.js）。低追逐鏡（大約高 1.5 m、後 5 m）鬆彈簧，對手會從鏡頭旁掃過。FOV 74 度，加速升到 90。隨賽道傾斜滚（约 0.8 倍傾斜）加一點轉向側傾，命中時抖。TV 鏡頭在固定路邊機位切換。

HUD。漫畫字：名次（"2ND"）巨大斜體，圈 "LAP 2/3"，圓形徽章道具格，小 km/h。全是藏青青描邊加同样的青綠套印偏移。H 隱藏青。

除錯 API 与工具
window.debugAPI：

setView(name), freezeClock(t), step(ms)
placeCar(i, metresAlongTrack, lateral, kmh), setInput({throttle, brake, steer, drift, fire})
spawnBurst(worldPos), triggerImpact(), triggerCrash(i)
hideHUD(bool)
stats()，返回 fps、幀時 p95、draw calls 和三角形數。
命名機位：

機位看到什麼
grid起點格，六車在龍門下，低機位在玩家後
chase_fastfull崖頂直線全速，加速開，速度線
burst_peaka前方 15 m 火箭命中，凍在 50 ms
impact衝擊定格
crash_camphaseC 階段，翻滾中
lighthouse岬角发夹、燈塔和下面的海的大景
tunnel_exita车出隧道進光
jump海灣上空中的车
lineup碼頭上六車並排，前四分之三
halftone_macroclose近看陰影崖壁和墙，評判網點
工具（Python，/usr/bin/python3 加 Playwright；只要真 GPU：WebKit，或 Chromium 帶 --use-angle=metal --enable-gpu --ignore-gpu-blocklist；絕不要用 SwiftShader 渲染來評判）：

tools/shots.py：每个命名機位 1920x1080 存到 shots/iter_N/。
tools/fxclip.py：以 1/30 秒步進凍結時鐘，保存一次爆炸、一次衝擊定格和完整撞車節拍的幀條。按時間表逐幀評判，和硏究參考的方式一樣。
tools/race.py：AI 獨跑 3 圈，時鐘 4 倍。寫出 race.json：fps p5/p50、每車圈時、道具使用和命中、撞車、最大穿牆、任何低於 20 km/h 卡住超過 3 秒的车、任何離開賽道邊界的车。
tools/clip.py：60 fps、逐幀精確錄吸引圈到 video/attract.mp4（無聲）。
循環
編號迭代。每次：

實現當前修復清單。
跑服务器、https://t.co/G7eGM2C5Fo、https://t.co/slwmcQacC6 和 https://t.co/0nzqRZvVTp。
打開每張圖並看。讀 race.json。
在 PROGRESS.md 給每條評分表打 pass/fail，附短修復清單。要狠；maybe 就是 fail。
循環。
循環中途不要問我任何事。

停機條件
所有評分項在連續兩次迭代都通過，或到 12 次迭代，以先到為準。然後錄 video/attract.mp4，在 PROGRESS.md 寫最終摘要：過了什麼、弱在哪、再五次迭代會修什麼。

評分表（pass/fail，根據截圖和 race.json）
讀起來像畫的，不是渲的。每塊實體表面兩檔平色。幾何上不要漸變、不要高光、任何地方不要預設灰。
墨。每輛车、道具和地標剪影以及硬摺痕上有藏青青線。寬度穩，路面不閃，天空無暈，不要純黑。
網點。只在陰影，螢幕空間格子穩，運動中無摩爾或爬行（查連續兩幀）。
套印。每張墨貼花都有青綠偏移副本，方向和距離處處相同。
色板。只用列出的顏色及其兩檔，十個機位一致。
速度可讀。高速時：速度線、拉長加速錐、淌過的虛線、鏡頭滚轉。靜止時這些都沒有。
爆炸解剖和時間。四層，12 到 16 个鋸齒尖，生長/過衝/落下/彈出曲線與表相差不超過 30 fps 的一幀。
衝擊定格。30 fps 正好蓋住 2 帧，然後火花和抖動跟上。
撞車節拍。A 到 D 與表相差不超過一帧；切換是硬切；翻滾讀得頭朝下。
鏡頭手感。弹簧滯後可見（對手貼鏡頭過），隨傾斜滚，加速 FOV 踢，無抖動。
车。六個不同剪影：並排 64 px 寬仍能分開。輪轉會轉向，車身側傾和壓扁。
世界。每段賽道有地標，任何機位沒有大塊裸表面，海和崖讀起來像畫的。
它在賽。race.json 裡所有车完賽，沒有卡住，穿牆不超過 0.3 m，道具有用有中，圈時彼此差在 8% 內。
它能玩。標題、倒數、圈、名次、道具、加速、漂移、撞車和重生、成績、最佳時間、重開、吸引、鏡頭循環、隱藏青 HUD、靜音，控制臺無錯。
技术。比賽 fps p5 至少 60，貼花無 z-fighting，轮廓無缺口或尖刺，無彈出。
冷眼測試。零上下文給 chase_fast 和 burst_peak，人會說「獨立卡通赛车截圖」，不是「three.js demo」。你猶豫就是 fail。
範圍凍結。每次迭代把全部預算花在失敗的評分項上，最差的先修。
```

<a id="ja"></a>
## 日本語

AI 翻訳であり、人による校閲は未実施です。原文と併せてお読みください。翻訳は出典の検証や再利用の許諾を意味しません。

```text
MiniMax M4 vs Opus 5.5 — 同一プロンプトの Three.js コミックインク・ラリー
```

### 制作方法

Three.js コミックインクのアーケードラリー · 自己評価ビルドループ · 比較動画

### 検証状況

2026-12-07（北京）に https://x.com/exploraX_/status/2129472318925652425 を開いた。HTTP 200。プロンプト返信も開いた。再実行はしていない。

### モデルの根拠（翻訳）

```text
作者の主張：MiniMax M4 対 Claude Opus 5.5。同一プロンプト、外部 3D アセットなし。再実行はしていない。
```

### 公開プロンプト（翻訳）

```text
構築：HALFTONE RALLY。漫画インクのアーケードラリー（three.js）、自己評価ループ付き
小さな完成したブラウザレーシングを作る。塊のあるレトロなラリー車 6 台が、架空の海岸崖コースを 3 周する。動く漫画として描く。平面の 2 トーンセルシェーディング、紺のインク線、影のハーフトーン点、印刷ズレ、アニメのスピード線、漫画のバースト星、インパクトフレーム、カットアウェイのクラッシュ拍。プレイは小さいが完成している。要点は見た目と動き。自律ループで進める：構築、キャプチャ、ルーブリック判定、修正、繰り返し。停止条件まで止めない。

基準：X を流して見る人が、小さなスタジオのインディーカートゥーンレーサーの予告だと思う。それから素の JavaScript で、モデルもテクスチャもフォントファイルもないと知る。

参考（スタイルのみ）
../vib3coded-animation-study/STUDY.md とその frames/ は、この見た目のホバーシップレーサーのフレーム研究。描画手法と FX タイミングだけ写し、内容は写さない。雲の上の浮くトラック、凧、風車、積み塔、ホバーシップ、スタート門の名前は使わない。既存ゲームの名前や模倣も禁止。

スタックと規則
このフォルダ（halftone-rally/）で作業。未初期化なら git init。各反復の後にコミット。
three.js r185 を vendor/ のコピーから ES modules で（../games/desert-rats-3d/vendor/ をコピー）、import map。バンドラ、npm、他依存なし。
https://t.co/H56Y9tkCZm はポート 9161 の no-store 静的サーバ（launch.json 名 halftone-rally）。
モジュール：
src/main.js（起動、ループ、モード）、src/game.js（レース流れ、周、順位、結果）、src/input.js、src/camera.js、src/hud.js、src/audio.js、src/debug.js
src/render/toon.js（ハーフトーン付きトゥーン）、src/render/post.js（インク縁、粒、オーバーレイ）、src/render/decal.js（ズレたインクデカール）
src/world/track.js（スプライン、路面、縁石、壁、破線、パッド）、src/world/terrain.js、src/world/sea.js、src/world/sky.js、src/world/props.js（ランドマーク、門、遮断機、標識、ヤシ、小屋、船、気球、カモメ）
src/car/build.js（パラメトリック車 + 6 プリセット）、src/car/physics.js、src/car/ai.js
src/fx/burst.js（バースト、火花、インパクトフレーム）、src/fx/speed.js（スピード線、ブースト錐、タイヤ煙）、src/fx/crash.js（クラッシュ拍）、src/items.js（アイテム、ロケット、オイル爆弾）
src/lib/（パレット、シード RNG、ノイズ、canvas 補助、幾何補助）
ダウンロードしたモデル、テクスチャ、フォントは禁止。すべてプリミティブ、押し出し、旋盤、カスタム BufferGeometry。テクスチャは読み込み時に canvas へ。UI 字はシステムフォント（太い斜体、例 "Arial Black", Impact）、紺のストローク。
オリジナルのみ。架空のメーカーと車種、架空のコースとシリーズ名。実在ブランド、バッジ、スポンサーなし。
メートル、y 上。どこでもシード RNG。FX と AI は debugAPI が止められるゲーム時計。キャプチャは再現可能。
目標は M1 級ノートの 1080p 60fps。フレームを食うなら最適化し、見た目は削らない。
PROGRESS.md を反復ログにする。
ゲーム（範囲を広げない）
コース："Saltcliff Circuit"。1 本のスプライン約 3 km 閉ループ。レースペースで 1 周 60〜70 秒。順：
スタート/ゴール直線は港の岸壁。門に "SALTCLIFF RALLY" 横断幕と灯、ボラード、港で揺れる漁船。
崖を登る速いバンクのスイーパー。内側は岩、外側は低いラベンダー壁と海への長い落ち。
赤とクリーム縞の灯台を回る岬ヘアピン。
岬を貫く岩トンネル、リング灯。出口は一瞬まぶしい光。
崖上直線：ブーストパッド 2、ヤシ、遥かな砂の小屋、空の気球。
入り江ジャンプ：ランプ頂、下は海の隙間、向かい崖へ着地。
港へ下るスイッチバック。
港の遮断機：縞の 2 本が 6 秒周期で交互に半面を下ろす。また岸壁。
車 6：塊のある 70/80 年代ラリー車。過大な車輪、屋根灯、マッドフラップ、ボンネット縞、ドア円章。各々シルエットと強い色：
プレイヤー "Bramble 77" 箱型ハッチ、コーラルにクリーム屋根とティール縞、#7
"Marlin GT" 低い楔クーペ大ウイング、黄に紺縞、#3
"Puffin Van" 高いラリーバン屋根ラック、ミントに桃帯、#12
"Dorado Bubble" 丸い 60 年代クーペ、ラベンダーとクリーム、#5
"Kestrel Ute" ロールバー付きピックアップ、ティールにコーラル、#9
"Oyster Estate" ルーフボックス付きワゴン、クリームと桃、#21
流れ：読み込み文（"Inking the cliffs"、"Painting the sea"、"Warming the tyres"）、タイトル裏でアトラクト、漫画バーストの 3-2-1-GO、3 周、結果カード（順位、ベストラップ）、ベストは localStorage。R 再開、Esc タイトル。
操作感（アーケード、トラック相対）：状態はスプライン距離、横ずれ、トラック相対ヨー、速度、高さ。壁貫通は不可能。
最高約 190 km/h、ブースト x1.4 を 1.2 秒。曲線は自分で切る。軽い自動整列で優しく。
Space はサイドブレーキドリフト：ヨー増、速度微減、タイヤ煙。
壁は車を挟み、衝突角で速度を削り火花（擦過であり停止ではない）。
ジャンプは弾道、着地で潰す。唇前の発射台で隙間は必ず越える。
誇張した漫画ボディ：コーナーで傾き、加速で沈み、ブレーキで前のめり、着地で潰して伸ばす。
AI（ライバル 5）：曲率先読みの速度、個人オフセットのライン、追い越しとブロック、アイテム（前方射程でロケット、直後ならオイル）、軽いラバーバンド。互いに、プレイヤーにもぶつかる。
アイテム：3 箇所に 4 連の回る黄星。1 個で次のいずれか：
ロケット：鰭つき太コーラル、漫画煙、60 m 内の前車へ緩く誘導。
オイル爆弾：丸い紺爆弾、火花ヒューズと白い輝き、後ろへ落とす。
命中でバースト、1 回転、速度 35%。
クラッシュ：60 km/h 超で下がった遮断機、または 120 km/h 超のほぼ正面壁。下記クラッシュ拍の後、中央線へリスポーンし 1.5 秒ゴースト。
アトラクト（?attract）：プレイヤーは AI 運転、HUD なし、クリップ拍の脚本周：門下スタート、レンズ際の早いロケット（インパクトフレーム）、スイーパー追い越し、トンネル出口フラッシュ、ブースト、ジャンプ、遮断機クラッシュ、フェード黒。これが X クリップ。
操作：WASD か矢印、Space ドリフト、Shift/E 発射、C カメラ（チェイス、バンパー、TV）、H HUD 隠す、M ミュート、R 再開、Esc タイトル。
音（M でミュート）：手続き WebAudio のみ。rpm と負荷のエンジン、バーストの pop、ロケットの whoosh、クラッシュの crunch。最初の入力で開始。
見た目（すべてここ）
パレット。これだけ、各々の 2 トーン照明付き：

インク紺 #1d1b3a（純粋な黒はどこにも出さない）
空 上 #7fd8cc から地平 #d6f3e8、一角に淡い日暈 #fff2b8
道 #f7dfc4 / 影 #e3bfa6；縁石コーラル #ff6f59 とクリーム #fff3e3
壁ラベンダー #a08bdc / 影 #6f5bb0、ティール縁 #3fd6c0
崖岩 #e0a172 / 影 #a7675e；草 #a8dba0 / 影 #6fa59a；砂 #f8e3b0 / 影 #d6b49a
海 #4cb8c9、浅瀬 #7fd6d2、泡 #fff6e6
アクセント黄 #ffcf4a、コーラル #ff6f59、桃 #ff5d8f、ミント #8fe3c0、ティール #2fb5a6、ラベンダー #b9a6ee、クリーム #fff3e3
影色は紫へ寄る。照らした色を暗くしただけにしない。
トゥーン（render/toon.js）。固体すべてに 1 カスタム材：

N.L から 2 段硬調（段は約 0.15）、滑らか法線で影は大きなきれいな形。スペキュラ、PBR、シャドウマップなし。
ハーフトーンは影のみ。画面空間の点格子を 45 度。1080p で 6 px セル（解像度に比例）。点半径は影の深さで増え、点は影色を約 12% さらに暗く。明るい所に点なし。
車と小物の下は柔らかい紫楕円ブロブ。投影影は使わない。
地形は面ごとに 2〜3% の色ゆらぎ可。大きな面が死んだ平らに見えないように。
インク（render/post.js）。後処理で深度と法線の不連続から紺線（別法線パス、FX は自層で除外）。1080p で約 2 px、距離で細く。すべてのシルエットと約 40 度超の折り。空に黒ハローなし、路面の線ちらつきなし。同パスでごく薄い紙粒。

印刷ズレ（render/decal.js）。インクデカール（車線破線、シェブロン、数字、ブースト矢印）を 2 回：ティール #35cdb8 を画面右 3 px・下 2 px、紺の下。方向固定、すべてのデカール。

描いた世界。

海は平らな塗り平面。地形高さテクスチャで深さ色帯、クリーム泡線は海岸に沿って呼吸する切り紙縁、小さな白波破線が漂う。
筆雲は平ビルボード。白、下面にラベンダー一筆。
遠い海食柱と遠岸は淡ラベンダーシルエット、地平色へ溶ける。
路面にごく低いアルファの鉛筆構築線。
地形。低ポリ岬の高さ場。路面下は平ら、横に本物の崖、入り江隙間の下は海まで削り、トンネル上は高く残す（ポータル面で継ぎを隠す）。斜面で色：急は岩、平は草、低く水際は砂。

速度。

細い白アニメ速度線が画面中心から上枠へ放射。最高速の 70% から、およびブースト時。
双排気ブースト錐は白熱にラベンダー縁。速度で伸びる。
車線破線がレンズ下を流れる。
灯と排気に柔らかい加算グロー（スプライト、ブルームパスなし）。
漫画 FX（fx/burst.js）、タイミング厳密：

バースト星：ギザ 12〜16、4 層。外紺、黄 #ffc94a、コーラル #ff6a4f、クリーム核 #fff1d6。尖の長さと回転は乱数。読み込み時に canvas 変種 6。

0 ms：スケール 0.35
50 ms：オーバーシュート 1.15
110 ms：1.0 に落ち着き保持
220〜300 ms：1.3 へポップしつつフェード
火花：4 尖星（白、タンと桃の変種）、命中ごとに 3〜6 散らす。各 60 ms で 0→1、80 ms 保持、120 ms で縮む。

インパクトフレーム：バーストがカメラ 7 m 内なら全画面バースト 70 ms。その後命中点に桃火花、カメラ揺れ 150 ms。ゲーム時計は止まらない。

クラッシュ拍（fx/crash.js）：

段階長さ内容
A330 msバーストが車サイズから画面を埋め、火花
B150 ms平らなインク紺フレーム、タン 4 尖火花
C2.6 sより広く遅い横クラッシュカムへハードカット。車が壁沿いエンドオーバーで転がり白光跡、火花
D500 ms黒へフェード
Eリスポーン（レース）またはクリップ終了（アトラクト）
カメラ（camera.js）。低いチェイス（約 1.5 m 上、5 m 後）、緩いばね。ライバルがレンズ際を掃く。FOV 74、ブーストで 90。バンクの約 0.8 と操舵傾きでロール、命中で揺れ。TV カムは固定路側を切替。

HUD。漫画文字。順位（"2ND"）巨大斜体、周 "LAP 2/3"、丸バッジのアイテム枠、小さな km/h。紺ストロークと同ティールズレ。H で隠す。

デバッグ API と道具
window.debugAPI：

setView(name), freezeClock(t), step(ms)
placeCar(i, metresAlongTrack, lateral, kmh), setInput({throttle, brake, steer, drift, fire})
spawnBurst(worldPos), triggerImpact(), triggerCrash(i)
hideHUD(bool)
stats()。fps、フレーム時間 p95、ドローコール、三角形を返す。
名前付き視点：

視点見えるもの
gridスタートグリッド、門下 6 台、プレイヤー後方低
chase_fastfull崖上直線の全速、ブーストオン、スピード線
burst_peaka前方 15 m ロケット、50 ms で凍結
impactインパクトフレーム
crash_camphaseC 段階、転倒中
lighthouse岬ヘアピン、灯台と下の海の広角
tunnel_exitaトンネルを出て光へ
jump入り江上空の車
lineup岸壁で 6 台横並び、前四分の三
halftone_macroclose影の崖と壁のクローズ、点の判定
道具（Python、/usr/bin/python3 と Playwright。実 GPU のみ：WebKit、または Chromium に --use-angle=metal --enable-gpu --ignore-gpu-blocklist。SwiftShader 描画で判定しない）：

tools/shots.py：各名前視点を 1920x1080 で shots/iter_N/ へ。
tools/fxclip.py：止めた時計を 1/30 秒で進め、1 バースト、1 インパクト、フルクラッシュ拍のフレーム帯を保存。時間表とフレーム単位で判定。参考研究と同じ。
tools/race.py：AI のみ 3 周、時計 4 倍。race.json に fps p5/p50、各車ラップ、アイテム使用と命中、クラッシュ、最大壁侵入、20 km/h 未満 3 秒超の停止、コース外。
tools/clip.py：アトラクト周を 60 fps フレーム正確に video/attract.mp4（無音）。
ループ
番号付き反復。毎回：

現在の修正リストを実装。
サーバ、https://t.co/G7eGM2C5Fo、https://t.co/slwmcQacC6、https://t.co/0nzqRZvVTp を実行。
すべての画像を開いて見る。race.json を読む。
PROGRESS.md で各ルーブリックを pass/fail、短い修正リスト。厳しく。maybe は fail。
ループ。
途中で何も聞かない。

停止条件
全項目が連続 2 回パス、または 12 回、先に来た方。その後 video/attract.mp4 を録り、PROGRESS.md に最終要約：通ったもの、弱い所、あと 5 回で直すこと。

ルーブリック（pass/fail、キャプチャと race.json）
描いたものに見える。レンダではない。固体面はすべて 2 平トーン。幾何にグラデなし、スペキュラなし、灰色デフォルトなし。
インク。車、小物、ランドマークのシルエットと硬い折りに紺線。幅は安定。路面ちらつきなし、空ハローなし、純黒なし。
ハーフトーン。点は影のみ。画面空間セル安定。動きにモアレや這いなし（連続 2 フレーム確認）。
ズレ。すべてのインクデカールにティールオフセット。方向と距離はどこでも同じ。
パレット。列記色とその 2 トーンのみ。10 視点で一貫。
速度が読める。高速時：スピード線、伸びたブースト錐、流れる破線、カメラロール。静止時はどれもない。
バースト解剖と時間。4 層、ギザ 12〜16、成長/オーバーシュート/落ち着き/ポップが表と 30 fps 1 フレーム以内。
インパクトフレーム。30 fps ちょうど 2 フレーム画面を覆い、火花と揺れが続く。
クラッシュ拍。A〜D が表と 1 フレーム以内。カットはハード。転倒はエンドオーバーに読める。
カメラ感。ばね遅れが見える（ライバルがレンズ近くを通る）、バンクでロール、ブーストで FOV キック、ジッタなし。
車。6 つの異なるシルエット。並び 64 px 幅でも区別。車輪は回り操舵、ボディは傾き潰れる。
世界。各区間にランドマーク。どの視点も大きな裸面なし。海と崖は描いたものに見える。
レースする。race.json ですべて完走、スタックなし、壁侵入 0.3 m 超なし、アイテム使用と命中あり、ラップ差 8% 以内。
動く。タイトル、カウント、周、順位、アイテム、ブースト、ドリフト、クラッシュとリスポーン、結果、ベスト、再開、アトラクト、カメラ切替、HUD 隠し、ミュート、コンソールエラーなし。
技術。レース fps p5 は 60 以上。デカール z-fighting なし、輪郭の欠けや棘なし、ポップなし。
冷たい目。文脈なしで chase_fast と burst_peak を見せ、「インディーカートゥーンレーサーのスクショ」と言い、「three.js デモ」と言わない。迷えば fail。
範囲凍結。各反復の予算はすべて失敗項目へ、最悪から。
```

<a id="ko"></a>
## 한국어

사람의 검수를 거치지 않은 AI 번역입니다. 원문과 함께 읽어 주세요. 번역은 출처 검증이나 재사용 허가를 의미하지 않습니다.

```text
MiniMax M4 vs Opus 5.5 — 동일 프롬프트 Three.js 만화 잉크 랠리
```

### 제작 방법

Three.js 만화 잉크 아케이드 랠리 · 자가 평가 빌드 루프 · 비교 영상

### 검증 상태

2026-12-07(베이징)에 https://x.com/exploraX_/status/2129472318925652425 를 열었습니다. HTTP 200. 프롬프트 답글도 열었습니다. 재현하지 않았습니다.

### 모델 근거 (번역)

```text
작성자 주장: MiniMax M4 대 Claude Opus 5.5, 동일 프롬프트, 외부 3D 에셋 없음. 독립적으로 재현하지 않음.
```

### 공개 프롬프트 (번역)

```text
구축: HALFTONE RALLY, 만화 잉크 아케이드 랠리(three.js), 자가 평가 루프
작고 완성된 브라우저 레이싱을 만듭니다. 덩어리진 레트로 랠리카 6대가 가상 해안 절벽 서킷을 3바퀴 돌며, 움직이는 만화처럼 그립니다. 평면 2톤 셀 셰이딩, 남색 잉크 선, 그림자의 하프톤 점, 인쇄 어긋남, 애니메 속도선, 만화 버스트 별, 임팩트 프레임, 잘라 낸 충돌 박자. 플레이는 작지만 완전합니다. 핵심은 보이는 방식과 움직임입니다. 자율 루프로 작업: 구축, 캡처, 루브릭 판정, 수정, 반복. 정지 조건까지 멈추지 마세요.

기준: X를 스크롤하는 사람이 작은 스튜디오 인디 카툰 레이서 예고편이라고 생각해야 합니다. 그다음 모델·텍스처·글꼴 파일 없는 순수 JavaScript임을 알게 됩니다.

참고(스타일만)
../vib3coded-animation-study/STUDY.md와 frames/는 이 룩의 호버십 레이서 프레임 연구입니다. 렌더 기법과 FX 타이밍만 베끼고 내용은 베끼지 마세요. 구름 위 떠 있는 트랙, 연, 바람개비, 쌓인 탑, 호버십, 출발 게이트 이름은 쓰지 마세요. 기존 게임 이름이나 흉내도 금지입니다.

스택과 규칙
이 폴더(halftone-rally/)에서 작업하세요. 저장소가 아니면 git init. 매 반복 후 커밋.
three.js r185를 vendor/ 사본에서 ES modules로(../games/desert-rats-3d/vendor/ 복사), import map. 번들러, npm, 다른 의존성 없음.
https://t.co/H56Y9tkCZm는 포트 9161의 no-store 정적 서버(launch.json 이름 halftone-rally).
모듈:
src/main.js(부팅, 루프, 모드), src/game.js(레이스 흐름, 랩, 순위, 결과), src/input.js, src/camera.js, src/hud.js, src/audio.js, src/debug.js
src/render/toon.js(하프톤 툰), src/render/post.js(잉크 가장자리, 그레인, 오버레이), src/render/decal.js(어긋난 잉크 데칼)
src/world/track.js(스플라인, 도로, 연석, 벽, 점선, 패드), src/world/terrain.js, src/world/sea.js, src/world/sky.js, src/world/props.js(랜드마크, 게이트, 차단봉, 표지, 야자, 오두막, 배, 열기구, 갈매기)
src/car/build.js(파라메트릭 차 + 프리셋 6), src/car/physics.js, src/car/ai.js
src/fx/burst.js(버스트, 스파클, 임팩트 프레임), src/fx/speed.js(속도선, 부스트 원뿔, 타이어 연기), src/fx/crash.js(충돌 박자), src/items.js(아이템, 로켓, 오일 폭탄)
src/lib/(팔레트, 시드 RNG, 노이즈, canvas 도우미, 기하 도우미)
다운로드한 모델·텍스처·글꼴 금지. 전부 프리미티브, 압출, 선반, 커스텀 BufferGeometry. 텍스처는 로드 시 canvas에 그림. UI 글자는 시스템 폰트(굵은 이탤릭, 예 "Arial Black", Impact), 남색 스트로크.
오리지널만. 가상 제조사와 모델, 가상 트랙과 시리즈 이름. 실제 브랜드, 뱃지, 스폰서 없음.
미터, y 위. 어디에나 시드 RNG. FX와 AI는 debugAPI가 멈출 수 있는 게임 시계. 캡처는 재현 가능해야 함.
목표는 M1급 노트북 1080p 60fps. 프레임을 먹으면 최적화하고 룩은 지우지 마세요.
PROGRESS.md를 반복 로그로 쓰세요.
게임(범위를 넓히지 말 것)
트랙: "Saltcliff Circuit". 스플라인 하나 약 3km 폐루프. 레이스 페이스 한 바퀴 60~70초. 순서:
스타트/피니시 직선은 항구 부두. 게이트에 "SALTCLIFF RALLY" 배너와 등, 볼라드, 항구에서 흔들리는 어선.
절벽을 오르는 빠른 뱅크 스위퍼. 안쪽 암벽, 바깥쪽 낮은 라벤더 벽과 바다로 긴 낙하.
빨강·크림 줄무늬 등대를 도는 곶 헤어핀.
곶을 뚫는 바위 터널, 링 조명. 출구는 잠깐 밝은 빛.
절벽 위 직선: 부스트 패드 둘, 야자, 먼 모래 오두막, 하늘의 열기구.
만 점프: 램프 꼭대기, 아래가 바다인 틈, 맞은편 절벽 착지.
항구로 내려가는 스위치백.
항구 차단봉: 줄무늬 둘이 6초 주기로 도로 반쪽을 번갈아 내림. 다시 부두.
차 6대: 덩어리진 70/80년대 랠리카. 과한 바퀴, 지붕 등, 머드플랩, 보닛 줄무늬, 문 원형 마크. 각자 실루엣과 강한 색:
플레이어 "Bramble 77" 상자형 해치, 코럴에 크림 지붕과 틸 줄, #7
"Marlin GT" 낮은 쐐기 쿠페 큰 윙, 노랑에 남색 줄, #3
"Puffin Van" 높은 랠리 밴 루프랙, 민트에 분홍 띠, #12
"Dorado Bubble" 둥근 60년대 쿠페, 라벤더와 크림, #5
"Kestrel Ute" 롤바 픽업, 틸에 코럴, #9
"Oyster Estate" 루프박스 왜건, 크림과 분홍, #21
흐름: 로딩 문구("Inking the cliffs", "Painting the sea", "Warming the tyres"), 뒤에 어트랙트가 도는 타이틀, 만화 버스트 3-2-1-GO, 3랩, 결과 카드(순위, 베스트 랩), 베스트는 localStorage. R 재시작, Esc 타이틀.
조작감(아케이드, 트랙 상대): 상태는 스플라인 거리, 횡방향 오프셋, 트랙 상대 요, 속도, 높이. 벽 관통 불가.
최고 약 190km/h, 부스트 x1.4 1.2초. 커브는 직접 조향. 약한 자동 정렬로 친절하게.
Space는 핸드브레이크 드리프트: 요가 빨라지고 속도가 조금 줄며 타이어 연기.
벽은 차를 막고 충돌 각으로 속도를 깎으며 스파클(긁힘이지 정지가 아님).
점프는 탄도, 착지 시 찌그러짐. 립 앞 런치 패드로 틈을 반드시 넘김.
과장된 카툰 바디: 코너 기울기, 가속 앉음, 제동 숙임, 착지 찌그러졌다 늘어남.
AI(라이벌 5): 곡률 선읽기 속도, 개인 오프셋 라인, 추월과 블로킹, 아이템(앞 사거리면 로켓, 바로 뒤면 오일), 약한 러버밴딩. 서로와 플레이어를 부딪힘.
아이템: 세 곳에 네 개씩 도는 노란 별. 하나는 다음 중 하나:
로켓: 지느러미 있는 두꺼운 코럴, 만화 연기, 60m 안 앞차를 살짝 유도.
오일 폭탄: 둥근 남색 폭탄, 불꽃 퓨즈와 흰 반짝임, 뒤에 떨어뜨림.
히트 시 버스트, 한 바퀴 회전, 속도 35%.
충돌: 60km/h 초과로 내려온 차단봉, 또는 120km/h 초과 거의 정면 벽. 아래 충돌 박자 후 중앙선 리스폰, 1.5초 고스트.
어트랙트(?attract): 플레이어는 AI 운전, HUD 없음, 클립 박자 스크립트 랩: 게이트 아래 출발, 렌즈 옆 이른 로켓(임팩트 프레임), 스위퍼 추월, 터널 출구 플래시, 부스트, 점프, 차단봉 충돌, 페이드 블랙. 이것이 X 클립.
조작: WASD 또는 화살표, Space 드리프트, Shift/E 발사, C 카메라(추격, 범퍼, TV), H HUD 숨김, M 음소거, R 재시작, Esc 타이틀.
오디오(M 음소거): 절차적 WebAudio만. rpm과 부하 엔진, 버스트 pop, 로켓 whoosh, 충돌 crunch. 첫 입력에 시작.
룩(전부 여기)
팔레트. 이것만, 각자의 2톤 조명 포함:

잉크 남색 #1d1b3a(순흑은 어디에도 없음)
하늘 위 #7fd8cc에서 지평 #d6f3e8, 한 구석 옅은 햇무리 #fff2b8
도로 #f7dfc4 / 그림자 #e3bfa6; 연석 코럴 #ff6f59와 크림 #fff3e3
벽 라벤더 #a08bdc / 그림자 #6f5bb0, 틸 테두리 #3fd6c0
절벽 바위 #e0a172 / 그림자 #a7675e; 풀 #a8dba0 / 그림자 #6fa59a; 모래 #f8e3b0 / 그림자 #d6b49a
바다 #4cb8c9, 얕은 곳 #7fd6d2, 거품 #fff6e6
액센트 노랑 #ffcf4a, 코럴 #ff6f59, 분홍 #ff5d8f, 민트 #8fe3c0, 틸 #2fb5a6, 라벤더 #b9a6ee, 크림 #fff3e3
그림자 색은 보라 쪽으로. 밝은 색을 그냥 어둡게 만들지 마세요.
툰 셰이딩(render/toon.js). 모든 솔리드에 커스텀 재질 하나:

N.L에서 단단한 두 톤(단은 약 0.15), 부드러운 노멀로 그림자가 크고 깨끗한 형태. 스펙큘러, PBR, 섀도맵 없음.
하프톤은 그림자에만. 화면 공간 점 격자 45도. 1080p에서 6px 셀(해상도에 비례). 점 반지름은 그림자 깊이로 커지고, 점은 그림자 색을 약 12% 더 어둡게. 밝은 곳에는 점 없음.
차와 소품 아래는 부드러운 보라 타원 얼룩. 투사 그림자 없음.
지형은 면마다 2~3% 색 흔들림 가능. 큰 면이 죽은 평면처럼 보이지 않게.
잉크(render/post.js). 후처리가 깊이와 노멀 불연속에서 남색 선(별도 노멀 패스, FX는 자기 레이어에서 제외). 1080p 약 2px, 거리로 가늘어짐. 모든 실루엣과 약 40도 넘는 주름. 하늘에 검은 헤일로 없음, 도로 선 깜빡임 없음. 같은 패스에 아주 약한 종이 그레인.

인쇄 어긋남(render/decal.js). 잉크 데칼(차선 점선, 셰브론, 숫자, 부스트 화살)을 두 번: 틸 #35cdb8를 화면 오른쪽 3px·아래 2px, 남색 아래. 방향 고정, 모든 데칼.

그린 세계.

바다는 평평한 칠 평면. 지형 높이 텍스처로 깊이 색띠, 크림 거품 선은 해안을 따라 숨 쉬는 오려낸 가장자리, 작은 흰 파도 점선이 흐름.
붓 구름은 평 빌보드. 흰색, 아랫면에 라벤더 한 획.
먼 해식 기둥과 먼 해안은 옅은 라벤더 실루엣, 지평 색으로 녹음.
도로에 아주 낮은 알파의 연필 구축선.
지형. 로우폴리 곶 하이트필드. 도로 아래는 평평, 옆에 진짜 절벽, 만 틈 아래는 바다까지 파고, 터널 위는 높게 남김(포털 면이 이음을 가림). 경사로 색: 가파르면 바위, 평평하면 풀, 낮고 물가면 모래.

속도.

가는 흰 애니메 속도선이 화면 중심에서 위 프레임으로 방사. 최고속 70%부터, 그리고 부스트 때.
쌍 배기 부스트 원뿔은 백열에 라벤더 가장자리. 속도로 늘어남.
차선 점선이 렌즈 아래로 흐름.
등과 배기에 부드러운 가산 글로우(스프라이트, 블룸 패스 없음).
만화 FX(fx/burst.js), 타이밍 정확:

버스트 별: 톱니 12~16, 4층. 바깥 남색, 노랑 #ffc94a, 코럴 #ff6a4f, 크림 핵 #fff1d6. 점 길이와 회전은 난수. 로드 시 canvas 변형 6.

0ms: 스케일 0.35
50ms: 오버슈트 1.15
110ms: 1.0에 정착, 유지
220~300ms: 1.3으로 팝하며 페이드
스파클: 4점 별(흰색, 탠·분홍 변형), 히트마다 3~6 흩뿌림. 각 60ms에 0→1, 80ms 유지, 120ms에 줄어듦.

임팩트 프레임: 버스트가 카메라 7m 안이면 전체 화면 버스트 70ms. 그다음 히트 지점에 분홍 스파클, 카메라 흔들림 150ms. 게임 시계는 멈추지 않음.

충돌 박자(fx/crash.js):

단계길이내용
A330ms버스트가 차 크기에서 화면을 채움, 스파클
B150ms평평한 잉크 남색 프레임, 탠 4점 스파클
C2.6s더 넓고 느린 측면 충돌 캠으로 하드 컷. 차가 벽을 따라 뒤집히며 흰 빛 궤적, 스파클
D500ms검은색으로 페이드
E리스폰(레이스) 또는 클립 종료(어트랙트)
카메라(camera.js). 낮은 추격(약 1.5m 위, 5m 뒤), 느슨한 스프링. 라이벌이 렌즈 옆을 스침. FOV 74, 부스트 시 90. 뱅크의 약 0.8과 조향 기울기로 롤, 히트 시 흔들림. TV 캠은 고정 트랙사이드 전환.

HUD. 만화 글자. 순위("2ND") 거대 이탤릭, 랩 "LAP 2/3", 둥근 뱃지 아이템 칸, 작은 km/h. 남색 스트로크와 같은 틸 어긋남. H로 숨김.

디버그 API와 도구
window.debugAPI:

setView(name), freezeClock(t), step(ms)
placeCar(i, metresAlongTrack, lateral, kmh), setInput({throttle, brake, steer, drift, fire})
spawnBurst(worldPos), triggerImpact(), triggerCrash(i)
hideHUD(bool)
stats(). fps, 프레임 시간 p95, 드로우 콜, 삼각형 반환.
이름 있는 시점:

시점보이는 것
grid스타트 그리드, 게이트 아래 6대, 플레이어 뒤 낮게
chase_fastfull절벽 위 직선 전속, 부스트 켜짐, 속도선
burst_peaka앞 15m 로켓, 50ms에 고정
impact임팩트 프레임
crash_camphaseC 단계, 구르는 중
lighthouse곶 헤어핀, 등대와 아래 바다 와이드
tunnel_exita터널을 나와 빛으로
jump만 위 공중의 차
lineup부두에서 6대 나란히, 앞 4분의 3
halftone_macroclose그림자 절벽과 벽 클로즈, 점 판정
도구(Python, /usr/bin/python3와 Playwright. 실제 GPU만: WebKit, 또는 Chromium에 --use-angle=metal --enable-gpu --ignore-gpu-blocklist. SwiftShader 렌더로 판정하지 말 것):

tools/shots.py: 각 이름 시점을 1920x1080으로 shots/iter_N/.
tools/fxclip.py: 멈춘 시계를 1/30초로 진행, 버스트 하나, 임팩트 하나, 전체 충돌 박자 프레임 띠 저장. 타이밍 표와 프레임 단위로 판정. 참고 연구와 같음.
tools/race.py: AI만 3랩, 시계 4배. race.json에 fps p5/p50, 차별 랩, 아이템 사용과 히트, 충돌, 최대 벽 침투, 20km/h 미만 3초 초과 정체, 트랙 밖.
tools/clip.py: 어트랙트 랩을 60fps 프레임 정확으로 video/attract.mp4(무음).
루프
번호 반복. 매번:

현재 수정 목록 구현.
서버, https://t.co/G7eGM2C5Fo, https://t.co/slwmcQacC6, https://t.co/0nzqRZvVTp 실행.
모든 이미지를 열어 봄. race.json 읽음.
PROGRESS.md에서 각 루브릭 pass/fail, 짧은 수정 목록. 엄하게. maybe는 fail.
루프.
중간에 아무것도 묻지 말 것.

정지 조건
모든 항목이 연속 2회 통과, 또는 12회, 먼저 온 쪽. 그다음 video/attract.mp4를 찍고 PROGRESS.md에 최종 요약: 통과한 것, 약한 곳, 다섯 번 더하면 고칠 것.

루브릭(pass/fail, 캡처와 race.json)
그린 것처럼 읽힘. 렌더가 아님. 모든 솔리드 면은 두 평톤. 기하에 그라데이션 없음, 스펙큘러 없음, 회색 기본값 없음.
잉크. 차, 소품, 랜드마크 실루엣과 단단한 주름에 남색 선. 폭 안정. 도로 깜빡임 없음, 하늘 헤일로 없음, 순흑 없음.
하프톤. 점은 그림자에만. 화면 공간 셀 안정. 움직임에 모아레나 기어감 없음(연속 두 프레임 확인).
어긋남. 모든 잉크 데칼에 틸 오프셋. 방향과 거리는 어디서나 같음.
팔레트. 나열된 색과 두 톤만. 열 시점에서 일관.
속도가 읽힘. 고속: 속도선, 늘어난 부스트 원뿔, 흐르는 점선, 카메라 롤. 정지 시에는 없음.
버스트 해부와 타이밍. 4층, 톱니 12~16, 성장/오버슈트/정착/팝이 표와 30fps 1프레임 이내.
임팩트 프레임. 30fps에서 정확히 2프레임 화면을 덮고 스파클과 흔들림이 따름.
충돌 박자. A~D가 표와 1프레임 이내. 컷은 하드. 구르기는 뒤집혀 읽힘.
카메라 감. 스프링 지연이 보임(라이벌이 렌즈 가까이 지나감), 뱅크로 롤, 부스트 FOV 킥, 지터 없음.
차. 여섯 다른 실루엣. 나란히 64px 폭에서도 구분. 바퀴 회전·조향, 바디 기울고 찌그러짐.
세계. 각 구간에 랜드마크. 어떤 시점에도 큰 맨 면 없음. 바다와 절벽은 그린 것처럼 읽힘.
레이스함. race.json에서 모두 완주, 정체 없음, 벽 침투 0.3m 초과 없음, 아이템 사용과 히트, 랩 차 8% 이내.
작동함. 타이틀, 카운트다운, 랩, 순위, 아이템, 부스트, 드리프트, 충돌과 리스폰, 결과, 베스트, 재시작, 어트랙트, 카메라 순환, HUD 숨김, 음소거, 콘솔 오류 없음.
기술. 레이스 fps p5 60 이상. 데칼 z-fighting 없음, 외곽선 구멍이나 가시 없음, 팝 없음.
차가운 눈. 맥락 없이 chase_fast와 burst_peak를 보여 주면 "인디 카툰 레이서 스크린샷"이지 "three.js 데모"가 아님. 망설이면 fail.
범위 동결. 매 반복의 예산은 실패한 루브릭에, 최악부터.
```
