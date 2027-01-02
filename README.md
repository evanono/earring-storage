# Rotating jewellery stand

A sturdier remix of a MakerWorld earring stand, built layer by layer. All the layers are designed, and most parts are printed.

![The whole organiser](preview_organiser.png)

From the shelf up, 32.2 cm in all (grip pads not included):

- **Foot:** with wells for coins, so it doesn't tip easily.
- **Drawers:** three quarters have a fixed necklace tray (baby blue) over a ring drawer that slides out (pink), and one has a tall drawer (latte brown). They turn under a clear cover that stays still, and its front quarter lifts out.
- **Two earring layers:** wheels with notches round the rim and along the arms. The upper layer is 7 cm tall, for short and medium earrings.
- **Top layer:** a wheel with long and short hooks in turn. Big hoops hang in front, and smaller hoops, rings and bracelets behind.

## Status (2 January 2027)

- **Tested with a real print:** the screw joint, the turning, and the drawer's click and stop.
- **Changed after that test:** the slider could be lifted off its rail too easily, so the rail is now 2.6 mm high instead of 1.8.
- **Tested again with a new rail and slider:** the taller rail works well.
- **Printed:** the housing.
- **Tested with a real print:** one double quarter (below), without its cover. It works. The engraved symbols on the fronts printed poorly, so they are gone.
- **Printed:** the foot. It is in place.
- **Tested with a real print:** the first earring layer, with 10 cm from the notches to the covers. It works well.
- **Printed:** the second earring layer, the pink ring drawers and the blue necklace trays.
- **Decided:** the necklace trays stay fixed, the ring drawers slide out, and one still cover goes over everything (below). The cover and the taller tall drawer are designed but not printed yet.
- **Next:** the other quarters, and the cover in transparent filament. The list under [Still to print](#still-to-print) has every part, with times.

## Layer 1

![Foot, housing and four tall drawers](preview.png)

This is the first version, with four tall drawers and a lid. The planned layout below replaces those, on the same foot and housing.

- **Size:** 210 mm across the foot, 200 mm across the housing, 44 mm high to the lid's rim, 71 mm with the cap.
- **Drawers:** 27 mm deep inside, with the same four compartments and handle as the ring drawer below. They click shut, stop after 52 mm and come right out with a firm pull.
- **Turning:** the housing turns on a smooth 24 mm collar. The next part screws down onto the end of the collar, 0.5 mm above the housing, so tightening it can't clamp the housing.
- **Lid:** the top is a shallow tray with a 2 mm rim.

## Planned layout

![The drawer layer](preview_whole.png)

Three quarters with a fixed necklace tray (baby blue) over a ring drawer that slides out (pink), and one quarter with a tall drawer for rings that need more height. **For each double quarter:** `double_frame.stl`, `double_low.stl` and `double_tray.stl`, one each. The tall drawer is `tall_drawer.stl`, with the same four compartments as the ring drawers.

### Still cover

The cover stays still and the drawers turn underneath it. Three quarters are one piece, `still_cover.stl`. The front quarter, `still_front.stl`, lifts out, and you turn the housing to bring the drawer you want to the opening.

- **How it is held:** a ring at its centre sits between the end of the post and the column, or the cap. Screw that down firmly. The housing isn't clamped. Everything above sits 2 mm higher.
- **Gaps:** 0.7 mm over the housing's walls, the necklace trays and the tall drawer, whose tops are all level. Trays printed before 2 January 2027 have lower walls (2.1 mm gap) with four small raised studs (0.5 mm gap). They fit too. If a stud rubs, sand off about half a millimetre and leave the rest: the studs stop an untaped tray from lifting and letting the lower drawer jump its rail. Anything taller than about 14 mm in a tray catches on the cover, so look before you turn.
- **Bending:** by calculation it sags about 0.3 mm with the front quarter and 150 g of jewellery on it.
- **Front quarter:** it rests on the sloped edges of the opening, and small stops keep it from sliding forward. Raise it about 2.5 mm and pull it towards you.
- **After printing:** pull out the small loose ring under the centre of `still_cover.stl`. It is a support.
- **Tall drawer:** it is 2 mm taller than `drawer.stl`, so it can't jump its rail under this cover. Open it with the cover over it: without the cover it tips once it is open about 35 mm. It has no tray on top, so its click is firmer than the ring drawers' (`TALL_CLICK_W`). By calculation it takes about 2.5 times the pull to open, about 370 g. This is the two-dot strip of `TEST_click.stl` (4.95). The one-dot strip (5.05) felt the same in print, so small changes here get lost in printing.

## Double drawer

![Double drawer](preview_double.png)

Two shallow drawers in place of one tall one. They drop into the housing as it is, so it needs no reprint, and each quarter can have either kind.

- **Lower drawer, for rings:** 13.2 mm deep inside, four compartments. It opens 50 mm.
- **Upper drawer, for necklaces:** 10 mm deep inside, with a grid of eight cells so chains don't tangle. It opens 52 mm.
- **Frame and shelf:** the frame stands on the housing's floor and the shelf locks onto it. The shelf has the same rail as the housing.
- **Handles:** a small fin on each front to pinch. The lower one is in the middle and the upper one 12 mm to the side, so you don't grab both.

To fit it, put a strip of thin double-sided tape on the outside of the frame's two side walls and lower it in. Tape the shelf's sides too, then press it onto the frame. Slide in the drawers. The upper drawer needs the lid on, or it can tip when it is open.

| File in `print/` | Copies for each quarter |
|---|---|
| `double_frame.stl` | 1, with a brim |
| `double_shelf.stl` | 1 |
| `double_low.stl` | 1 |
| `double_high.stl` | 1 |

### Fixed tray instead of the upper drawer

![Fixed tray](preview_fixed.png)

The same frame and lower drawer can carry a fixed necklace tray instead of the shelf and upper drawer. Printed and works. It goes under the still cover above.

- **Tray:** 13.8 mm deep inside (12.4 mm in those printed before 2 January 2027), with the same eight cells and a flat floor with rounded edges.
- **Files:** `double_frame.stl`, `double_low.stl` and `double_tray.stl`, one each. Tape the tray's sides to the housing, because it holds the lower drawer down when that is open.

## Weight in the foot

Upper layers will make the stand tall, so the foot has six wells, 5 mm deep, for coins or steel washers. They are hidden under the housing.

- **What fits:** two layers of three coins, up to 28 mm across and 2.4 mm thick, in each well. 36 coins of 7 g add about 250 g.
- **How:** share them evenly, fix them with a dab of glue or tape, and keep everything below the top of the arms so the housing can turn.
- **When:** any time, but it is easiest before more layers go on. Take off everything above the housing and lift the housing off. The stand works without weight too.

Without jewellery, the estimated sideways push at the top that tips the stand is about 200 g with two earring layers, and about 275 g with the coins. With the top layer it is about 170 g, and about 230 g with the coins.

## First earring layer

![First earring layer](preview_layer.png)

- **Column:** `column_1_100mm.stl` screws onto the foot's post in place of the cap. It stays still.
- **Wheel:** `wheel_1.stl` drops over the top of the column and turns on it. It has 72 notches round the rim and 7 on each of its six arms, for earring hooks and stud posts. The cap screws on above it.
- **Room:** earrings up to 5 cm hang with about 5 cm under them for a hand. Longer ones, up to about 9 cm, can hang on the arms. `COLUMN_H` changes the height.
- **Trying out the height:** `TEST_column_100mm.stl` is a lighter column in two halves that screw together. Like the final one, it puts the notches 10 cm above the covers and takes the real wheel and cap.
- **Notch width:** 2.6 mm (`SLOT_W`), chosen by trying real earrings on `TEST_notches.stl`, which has notches of 2.0, 2.6 and 3.2 mm.

## Second earring layer

![Second earring layer](preview_layer2.png)

`column_2_70mm.stl` screws onto the first column in place of the cap, and a second `wheel_1.stl` turns on top of it. The layer is 7 cm tall, for short and medium earrings: 5 cm ones end 1.6 cm above the first wheel. The stand is then 25 cm tall. `COLUMN_2_H` changes the height. Printed.

Put the coins in the foot before you add this layer; see [Weight in the foot](#weight-in-the-foot).

## Top layer

![Top layer](preview_layer3.png)

A wheel with 24 upturned hooks, short and long in turn, for two rows of hoops, rings and bracelets. `column_3.stl` screws onto the second column, and `hook_wheel.stl` turns on top of it. Not printed yet.

- **Room:** hoops of 5 cm end 2 cm above the second wheel, and stiff bracelets up to 7 cm across just clear it. Hang a long chain bracelet over two hooks.
- **Height:** the whole stand is then 32.2 cm tall. `COLUMN_3_H` changes it.
- **Hook width:** 3 mm (`HOOK_W`), chosen by trying real earrings on `TEST_hooks.stl`, which has hooks 3, 4 and 5 mm wide. Narrow loops fit over it.
- **Hook length:** the long hooks stick out 17 mm and the short ones 12 mm, with 10.5 and 5.3 mm of room between the rim and the tip (`HOOK_ROWS`). Big hoops hang on the long ones, in front of smaller things on the short ones. The tips stay inside the edge of the foot.
- **Dip:** the long hooks have a hollow before the tip, 1 mm deep and 6 mm long (`HOOK_DIP`, `HOOK_DIP_L`). It keeps a pair of hoops from sliding back into the row behind. Pairs up to about 2.5 mm thick each clear that row; at 3 mm they can just touch it. `TEST_hook_dip.stl` has one hook of each kind to try.
- **Spacing:** the hooks are 24 mm apart, chosen on `TEST_hook_rows.stl` over 19 mm. By calculation, hoops up to about 4.9 cm fit next to each other on the long hooks, and up to 4.5 cm on the short ones. Pairs of bigger hoops overlap, so put a smaller pair between them.
- **Balance:** by calculation, 200 g of jewellery all on one side makes the stand only about 5% easier to tip. Spreading it round is still better.

## Grip pads

Six stick-on pads, 25 mm round, go under the foot where each arm meets the outer ring. `foot.stl` has a shallow circle engraved round each place.

## Printing

Bambu Lab P2S, 0.4 mm nozzle, 0.20 mm Standard, PETG, **supports off**. The files are already the right way up.

### Still to print

Updated 2 January 2027. Times are estimates for these settings, including the printer's warm-up. Small parts have come out within a few minutes of them; large flat parts can finish up to 20% sooner. Bambu Studio shows the exact time after slicing.

**Ready to print now,** in the suggested order:

| | File | What it is | Copies | Time | Filament | Settings and notes |
|---|---|---|---|---|---|---|
| 1 | `print/TEST_hook_dip.stl` | Test of the dip on the long hooks | 1 | 20 min | 1 g | Any colour. Try it with your thickest pair of hoops before number 5 |
| 2 | `print/plates/white_2_frames_USE_BRIM.3mf` | Two drawer frames | 1 plate | 35 min | 11 g | White, **5 mm brim**. Each blue tray sits on one of these |
| 3 | `print/tall_drawer.stl` | The tall drawer | 1 | 1 h 25 min | 42 g | Latte brown. Changed on 2 January 2027: firmer click, and the handle in the middle |
| 4 | `print/column_3.stl` | Column for the top layer | 1 | 1 h 50 min | 27 g | White, **5 walls and a 5 mm brim** |
| 5 | `print/hook_wheel.stl` | Hook wheel for the top layer | 1 | 1 h 35 min | 28 g | White. Changed on 2 January 2027: long and short hooks in turn, with the dip |

Together that is about 5 h 45 min and 110 g.

**Waiting for transparent filament:**

| File | What it is | Copies | Time | Filament | Settings and notes |
|---|---|---|---|---|---|
| `print/still_cover.stl` | Three-quarter cover | 1 | 2 h 20 min | 86 g | Transparent, **100% infill** so no pattern shows |
| `print/still_front.stl` | Front quarter of the cover | 1 | 50 min | 27 g | Transparent, **100% infill** |

Together that is about 3 h 10 min and 115 g.

**About the plates.** Each `.3mf` file holds the copies you still need in that colour, as separate objects, so you don't also need the single files (`double_frame.stl`, `double_tray.stl`, `double_low.stl`).

![Plates](preview_plates.png)

Bambu Studio may say that a file is not from Bambu Lab and load only the shapes. That is fine, but turn the brim on yourself for the frames. `plates.py` makes these files; run it again after changing a part.

### Already printed

| File in `print/` | Copies | Time each | Filament each |
|---|---|---|---|
| `foot.stl` | 1 | 3 h 9 min | about 110 g |
| `housing.stl` | 1 | 2 h 38 min | 103 g |
| `cap.stl` | 1 | 42 min | 7 g |
| `double_frame.stl` | 1, with a brim | about 25 min | about 5 g |
| `double_low.stl` | 3 | about 55 min | about 24 g |
| `double_tray.stl` | 3, the earlier version with raised studs; no need to reprint | about 1 h 10 min | about 29 g |
| `column_1_100mm.stl` | 1, with 5 walls and a 5 mm brim | about 2 h 20 min | about 34 g |
| `column_2_70mm.stl` | 1, with 5 walls and a 5 mm brim | about 1 h 45 min | about 26 g |
| `wheel_1.stl` | 2, one for each earring layer | about 1 h 30 min | about 26 g |
| `TEST_notches.stl` | 1 | 18 min | about 3 g |
| `TEST_column_100mm.stl` | 1 | about 1 h 35 min | about 27 g |
| `TEST_hooks.stl` | 1 | about 20 min | about 2 g |
| `TEST_hook_rows.stl` | 1 | about 30 min | about 5 g |
| `TEST_click.stl` | 1 | about 40 min | about 11 g |
| `TEST_rail.stl` | 1 | 38 min | 16 g |
| `TEST_slider.stl` | 1 | 21 min | 7 g |
| `TEST_post.stl` | 1 | 39 min | 4 g |

Keep the cap that was printed with the test pieces, because it is the real one. `lid.stl` (1 h 45 min, 73 g), `drawer.stl`, `double_shelf.stl` and `double_high.stl` belong to other versions and aren't needed for the planned layout.

**Check with the test pieces and the cap:**

- The cap screws onto `TEST_post` by hand, all the way down.
- `TEST_rail` turns freely on the smooth part of `TEST_post`.
- `TEST_slider` goes in under the roof, tab outwards. Without pressing it down, it slides easily, clicks shut and stops before it comes off. A firm pull gets it off.

## Putting it together

1. Glue the lid onto the four walls of the housing, with the rim up. Keep glue off the centre hub.
2. Put the housing over the post and screw the cap on.
3. Push in the drawers.

The cap is also the top of the finished stand. It moves up as layers are added.

## Changing it with an AI agent

You don't need to know Python or CAD. An AI agent that can edit files and run commands on your computer can set everything up, then change the model as you describe what you want. These steps use the Claude Desktop app, but similar agents work too.

1. On this project's GitHub page, click **Code > Download ZIP** and unzip it.
2. Install [Claude Desktop](https://claude.com/download) and open its **Code** tab, which needs a paid Claude plan. The normal chat tab can't run the model.
3. Choose **Local**, then open the unzipped folder.
4. Paste this:

> Read README.md, especially "Notes for AI agents". I'm not technical. Please set up what this project needs, explaining each step in plain words and asking before you install anything. Then check that the model builds, show me the preview picture, and ask me what I'd like to change.

After that, just say what you want. For example:

- "Make the drawers 10 mm deeper."
- "Put the letters A, B, C and D on the drawers."
- "Take the splitter out of the drawers, so each one is a single big compartment."
- "I printed the test pieces and the drawer is too hard to pull open. What should we change?"
- "My printer bed is 180 mm wide. What would need to change to fit?"

It helps to say which printer and filament you have, and to send photos of anything that doesn't fit.

### Notes for AI agents

**Setup**

- The only tool to install is [uv](https://docs.astral.sh/uv/getting-started/installation/). Use the official instructions for the user's system, and ask first. If `uv` isn't found afterwards, open a new terminal or use its full path.
- Don't install Python or the libraries by hand. The first `uv run python model.py` does it, in a `.venv` folder here. That needs internet, takes about 1 GB of disk space and can take several minutes.
- Setup has only been tested on a Mac so far.

**For each change**

1. Say in plain words what you'll change and which parts will need printing again. Ask if the request is unclear.
2. Copy `model.py` and `print/` somewhere safe first. A ZIP download has no git history to go back to.
3. Edit `model.py`, never the STL files. Prefer the settings at the top; the table under "Changing the design" says what they do.
4. Run `uv run python model.py`, then every `check.py` mode, and look at the new `preview.png` yourself.
5. Show the user the picture. List the STL files that differ from your copy, because those are the ones to print again. Changing `LABELS` leaves the old drawer files behind, so point those out.

**What good results look like**

- `fit`: every number is 0.
- `slide`: 0 for "shut" and "sliding", and above 0 only around the click and the stop.
- `thread`: 0 for "screwed down" and "unscrewing", and above 0 where it says "should clash".
- `double`: like `fit` and `slide`, for the double drawer.
- `fixed`: 0 everywhere except the stop.
- `whole`: every number is 0.
- `cover`: 0 except where it says it should clash, at the click and at the stop.
- `layer`: every overlap is 0; the last line gives the room under the earrings.
- `mesh`: every file is watertight. The steep overhangs it lists for the current design print without supports; look into any new ones.

**Take care with**

- **Overall size:** `R` and `FOOT_R` can't be changed alone. The rail (`PRONG_X0`, `TIP_X`) and the glide ring (`GLIDE_R0`, `GLIDE_R1`) have their own positions. Ask for the printer's bed size; the foot needs 210 mm.
- **Fits:** the gaps, rail and thread were tuned with real PETG prints. After changing one, have the user print the `TEST_` pieces before the large parts.
- **Honesty:** the checks only cover the shapes. Don't tell the user something will fit or hold until they've printed it.
- **License:** see "Credit and license" before helping to share or sell a version.

## Changing the design

The model is written in Python with **[build123d](https://github.com/build123d/build123d)**, a CAD library built on the Open Cascade geometry kernel. Every part in `model.py` is made by combining and cutting exact solid shapes using dimensions set in the code, so you change a number and rebuild instead of redrawing. build123d also exports the STL files for printing and the STEP file for other CAD software.

`check.py` uses two more libraries: [trimesh](https://trimesh.org) checks the STL files, and [PyVista](https://docs.pyvista.org) draws the preview picture.

Settings are at the top of `model.py`. It needs [uv](https://docs.astral.sh/uv/).

```bash
uv run python model.py                      # rebuild print/*.stl and assembly.step
uv run python model.py drawer               # rebuild one file only
uv run python plates.py                     # rebuild print/plates/*.3mf from the STL files
uv run python check.py fit                  # clashes should be 0
uv run python check.py slide                # drawer against rail: only the click and the stop should touch
uv run python check.py thread               # the screw joint
uv run python check.py double               # double drawer: fit, click and stop
uv run python check.py render_double preview_double.png
uv run python check.py fixed                # fixed tray: fit, and the drawer below it
uv run python check.py cover                # still cover: turning under it, and lifting out its front quarter
uv run python check.py render_fixed preview_fixed.png
uv run python check.py whole                # three double quarters and a tall one
uv run python check.py layer                # the first earring layer
uv run python check.py layer test           # the same with the test column
uv run python check.py layer2               # the second earring layer
uv run python check.py layer3               # the hook wheel on top
uv run python check.py render_whole preview_whole.png
uv run python check.py mesh                 # STL files are watertight; lists overhangs
uv run python check.py render preview.png   # update the picture
```

| If | Edit |
|---|---|
| The cap is hard to screw on, or loose | `THREAD_GAP` |
| The housing is stiff or wobbles on the post | `BORE_GAP` |
| The drawers click too hard or too softly | `CLICK_W` (smaller is harder) |
| The drawers come out too easily | `MOUTH_W` (smaller is harder; keep it above `RAIL_W`) |
| The drawers slip off the rail when lifted | `RAIL_H` and `GROOVE_H`, by the same amount |
| You want labels on the tall drawers, for example 4 or A | `LABELS`; symbols are drawn in `SYMBOLS` |
| You want deeper drawers | `DRAWER_H` |
| You want the drawer handles away from the middle | `FIN_Y`; `HIGH_FIN_Y` for the sliding upper drawer |
| You want a deeper lower or upper double drawer | `LOW_IN`, `HIGH_IN`: together at most 23.2 |
| You want bigger or no necklace cells | `NECK_R`, `NECK_A`; `GRID_T = 0` for none |
| You want other ring compartments, in the low and tall drawers | `RING_R` |
| The front quarter of the cover sits too high or too low | `STILL_PLAY` |
| You want more room under the earrings | `COLUMN_H` |
| Earring hooks are tight or loose in the notches | `SLOT_W`, `SLOT_DEEP` |
| Your grip pads are another size | `PAD_D` (the ring is 27 mm wide), or `PAD_DEEP = 0` for no marks |

## Credit and license

Remix of [Rotating stand for earrings, rings and small necklaces, expandable](https://makerworld.com/models/170768) by [Habitaritus](https://makerworld.com/@Habitaritus), licensed BY-NC-SA. The parts here are redrawn from scratch in `model.py`, with changes.

This version is under the same license, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (see `LICENSE`). If you share it, credit the original, keep the same license and don't sell it.

The original files aren't in this repo; download them from MakerWorld. Another remix of the same stand, [Rondel Stud Earring Holder](https://makerworld.com/en/models/2497059-rondel-stud-earring-holder) by Rackel_Lino, isn't used here. Its MakerWorld Exclusive License only allows remixes to be shared on MakerWorld, so don't build a layer for this repo from it.
