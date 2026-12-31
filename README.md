# Rotating jewellery stand

A sturdier remix of a MakerWorld earring stand, built layer by layer. **Layer 1 is done in CAD:** a foot, and a turning housing with four quarter-circle drawers, each with four compartments.

![Preview](preview.png)

## Status (31 December 2026)

- **Tested with a real print:** the screw joint, the turning, and the drawer's click and stop.
- **Changed after that test:** the slider could be lifted off its rail too easily, so the rail is now 2.6 mm high instead of 1.8.
- **Tested again with a new rail and slider:** the taller rail works well.
- **Printed:** the housing.
- **Tested with a real print:** one double quarter (below), without its cover. It works. The engraved symbols on the fronts printed poorly, so they are gone.
- **Printed:** the foot. It is in place.
- **Tested with real prints:** the space under the first earring wheel, with a test column. 10 cm feels right, so the final column has that height. It is not printed yet.
- **Being decided:** how the covers and the upper drawers work. Wait with the tall drawer, the necklace trays and the covers until then.
- **Next:** the other quarters, and the covers in transparent filament. The list under [Printing](#printing) has every part, with times.

## Layer 1

- **Size:** 210 mm across the foot, 200 mm across the housing, 44 mm high to the lid's rim, 71 mm with the cap.
- **Drawers:** 27 mm deep inside, with the same four compartments and handle as the ring drawer below. They click shut, stop after 52 mm and come right out with a firm pull.
- **Turning:** the housing turns on a smooth 24 mm collar. The next part screws down onto the end of the collar, 0.5 mm above the housing, so tightening it can't clamp the housing.
- **Lid:** the top is a shallow tray with a 2 mm rim.

## Planned layout

![Whole organiser](preview_whole.png)

Three quarters with a necklace tray (baby blue) over a ring drawer (pink), and one quarter with a tall drawer for rings that need more height. **For each double quarter:** `double_frame.stl`, `double_low.stl`, `double_tray.stl` and `double_cover.stl`, one each, about 3 hours and 75 g together.

The tall drawer is `drawer.stl`, with the same four compartments as the ring drawers. It goes under `tall_cover.stl`, which is glued on and reaches in under the cap.

## Double drawer

![Double drawer](preview_double.png)

Two shallow drawers in place of one tall one. They drop into the housing as it is, so it needs no reprint, and each quarter can have either kind.

- **Lower drawer, for rings:** 13.2 mm deep inside, four compartments. It opens 50 mm.
- **Upper drawer, for necklaces:** 10 mm deep inside, with a grid of eight cells so chains don't tangle. It opens 52 mm.
- **Frame and shelf:** the frame stands on the housing's floor and the shelf locks onto it. The shelf has the same rail as the housing.
- **Handles:** a small fin on each front to pinch, set apart so you don't grab both.

To fit it, put a strip of thin double-sided tape on the outside of the frame's two side walls and lower it in. Tape the shelf's sides too, then press it onto the frame. Slide in the drawers. The upper drawer needs the lid on, or it can tip when it is open.

| File in `print/` | Copies for each quarter |
|---|---|
| `double_frame.stl` | 1, with a brim |
| `double_shelf.stl` | 1 |
| `double_low.stl` | 1 |
| `double_high.stl` | 1 |

### Fixed tray instead of the upper drawer

![Fixed tray](preview_fixed.png)

The same frame and lower drawer can carry a fixed necklace tray under a cover that lifts off, instead of the shelf and upper drawer. Printed and works. The first cover fitted but was fiddly to seat, so it was redesigned; the new one is not printed yet.

- **Tray:** 12.4 mm deep inside, with the same eight cells and a flat floor with rounded edges.
- **Cover:** covers one quarter and lifts off with the cap still on. It takes the place of `lid.stl` over that quarter, so don't glue the one-piece lid on if you want this.
- **Files:** `double_frame.stl`, `double_low.stl`, `double_tray.stl` and `double_cover.stl`, one each. Tape the tray's sides to the housing, because it holds the lower drawer down when that is open.
- **Fit:** the plate is 2.6 mm thick with a 3 mm rim at the front, so jewellery can lie on top. It rests on the tray all the way round, with 0.3 mm of play beside the walls and sloped edges underneath. A small lip goes in under the cap: put that edge in first, then lower the front.
- **Opening it:** raise the cover 2 mm and pull it straight out towards you, so it needs almost no height. A layer above still has to leave room for a hand, about 4 cm.

## Weight in the foot

Upper layers will make the stand tall, so the foot has six wells, 5 mm deep, for coins or steel washers. They are hidden under the housing.

- **What fits:** two layers of three coins, up to 28 mm across and 2.4 mm thick, in each well. 36 coins of 7 g add about 250 g.
- **How:** share them evenly, fix them with a dab of glue or tape, and keep everything below the top of the arms so the housing can turn.
- **When:** any time. Take off the cap and lift the housing off. The stand works without weight too.

With three upper layers and no jewellery, the estimated sideways push at the top that tips it goes from about 220 g to about 310 g.

## First earring layer

![First earring layer](preview_layer.png)

- **Column:** `column_1_100mm.stl` screws onto the foot's post in place of the cap. It stays still.
- **Wheel:** `wheel_1.stl` drops over the top of the column and turns on it. It has 72 notches round the rim and 7 on each of its six arms, for earring hooks and stud posts. The cap screws on above it.
- **Room:** earrings up to 5 cm hang with about 5 cm under them for a hand. Longer ones, up to about 9 cm, can hang on the arms. `COLUMN_H` changes the height.
- **Trying out the height:** `TEST_column_100mm.stl` is a lighter column in two halves that screw together. Like the final one, it puts the notches 10 cm above the covers and takes the real wheel and cap.
- **Notch width:** 2.6 mm (`SLOT_W`), chosen by trying real earrings on `TEST_notches.stl`, which has notches of 2.0, 2.6 and 3.2 mm.

## Grip pads

Six stick-on pads, 25 mm round, go under the foot where each arm meets the outer ring. `foot.stl` has a shallow circle engraved round each place.

## Printing

Bambu Lab P2S, 0.4 mm nozzle, 0.20 mm Standard, PETG, **supports off**. The files are already the right way up.

**Still to print.** These times are estimates, scaled to match the printer's own figure for the foot and earlier Bambu Studio figures, so expect them to be up to about 20% out.

| File in `print/` | Copies | Time each | Filament each | Notes |
|---|---|---|---|---|
| `double_frame.stl` | 2 | about 25 min | about 5 g | White, with a brim |
| `double_low.stl` | 2 | about 55 min | about 25 g | Pink ring drawer |
| `double_tray.stl` | 2 | about 1 h 10 min | about 29 g | Baby blue necklace tray |
| `drawer.stl` | 1 | about 1 h 20 min | about 40 g | Latte brown tall drawer |
| `double_cover.stl` | 3 | about 40 min | about 17 g | Clear |
| `tall_cover.stl` | 1 | about 40 min | about 17 g | Clear, glued on |
| `wheel_1.stl` | 1 | about 1 h 35 min | about 26 g |  |
| `column_1_100mm.stl` | 1 | about 2 h 20 min | about 34 g | 5 walls and a 5 mm brim |

The drawers and covers come to about 9 hours and 230 g, and the earring layer to about 4 hours and 60 g.

**One plate for each colour.** The files in `print/plates/` hold the drawer parts still to print, with each part a separate object:

![Plates](preview_plates.png)

| File in `print/plates/` | Time | Filament |
|---|---|---|
| `pink_2_ring_drawers.3mf` | about 1 h 40 min | about 50 g |
| `blue_2_necklace_trays.3mf` | about 2 h 5 min | about 57 g |
| `white_2_frames_USE_BRIM.3mf` | about 35 min | about 11 g |
| `clear_2_double_covers_1_tall_cover.3mf` | about 1 h 35 min | about 47 g |

The clear plate has two of the three double covers. Print one double cover on its own first to check the fit. The tall drawer is one piece, so use `drawer.stl`. Bambu Studio may say that a file is not from Bambu Lab and load only the shapes. That is fine, but turn the brim on yourself for the frames. `plates.py` makes these files; run it again after changing a part.

**Already printed:**

| File in `print/` | Copies | Time each | Filament each |
|---|---|---|---|
| `foot.stl` | 1 | 3 h 9 min | about 110 g |
| `housing.stl` | 1 | 2 h 38 min | 103 g |
| `cap.stl` | 1 | 42 min | 7 g |
| `double_frame.stl`, `double_low.stl`, `double_tray.stl` | 1 of each | see above | see above |
| `TEST_notches.stl` | 1 | 18 min | about 3 g |
| `TEST_column_100mm.stl` | 1 | about 1 h 35 min | about 27 g |
| `TEST_rail.stl` | 1 | 38 min | 16 g |
| `TEST_slider.stl` | 1 | 21 min | 7 g |
| `TEST_post.stl` | 1 | 39 min | 4 g |

Keep the cap that was printed with the test pieces, because it is the real one. `lid.stl` (1 h 45 min, 73 g), `double_shelf.stl` and `double_high.stl` belong to other versions and aren't needed for the planned layout.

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
- `fixed`: 0 everywhere except "pushed sideways" and the stop.
- `whole`: every number is 0.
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
uv run python check.py fixed                # fixed tray: fit, and lifting the cover
uv run python check.py render_fixed preview_fixed.png
uv run python check.py whole                # three double quarters and a tall one
uv run python check.py layer                # the first earring layer
uv run python check.py layer test           # the same with the test column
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
| You want a deeper lower or upper double drawer | `LOW_IN`, `HIGH_IN`: together at most 23.2 |
| You want bigger or no necklace cells | `NECK_R`, `NECK_A`; `GRID_T = 0` for none |
| You want other ring compartments, in the low and tall drawers | `RING_R` |
| You want more room under the earrings | `COLUMN_H` |
| Earring hooks are tight or loose in the notches | `SLOT_W`, `SLOT_DEEP` |
| Your grip pads are another size | `PAD_D` (the ring is 27 mm wide), or `PAD_DEEP = 0` for no marks |

## Credit and license

Remix of [Rotating stand for earrings, rings and small necklaces, expandable](https://makerworld.com/models/170768) by [Habitaritus](https://makerworld.com/@Habitaritus), licensed BY-NC-SA. The parts here are redrawn from scratch in `model.py`, with changes.

This version is under the same license, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (see `LICENSE`). If you share it, credit the original, keep the same license and don't sell it.

The original files aren't in this repo; download them from MakerWorld. Another remix of the same stand, [Rondel Stud Earring Holder](https://makerworld.com/en/models/2497059-rondel-stud-earring-holder) by Rackel_Lino, isn't used here. Its MakerWorld Exclusive License only allows remixes to be shared on MakerWorld, so don't build a layer for this repo from it.
