# Rotating jewellery stand

A sturdier remix of a MakerWorld earring stand, built layer by layer. **Layer 1 is done in CAD:** a foot, and a turning housing with four quarter-circle drawers, each split in two.

![Preview](preview.png)

## Status (30 December 2026)

- **Tested with a real print:** the screw joint, the turning, and the drawer's click and stop.
- **Changed after that test:** the slider could be lifted off its rail too easily, so the rail is now 2.6 mm high instead of 1.8.
- **Tested again with a new rail and slider:** the taller rail works well.
- **Next:** the housing and one drawer. The large parts are not printed yet.

## Layer 1

- **Size:** 210 mm across the foot, 200 mm across the housing, 42 mm high to the lid's rim, 69 mm with the cap.
- **Drawers:** 25 mm deep inside, with a splitter down the middle, so there are eight compartments. The splitter dips to 5 mm above the floor behind the finger notch. They click shut, stop after 52 mm and come right out with a firm pull.
- **Turning:** the housing turns on a smooth 24 mm collar. The next part screws down onto the end of the collar, 0.5 mm above the housing, so tightening it can't clamp the housing.
- **Lid:** the top is a shallow tray with a 2 mm rim.

## Printing

Bambu Lab P2S, 0.4 mm nozzle, 0.20 mm Standard, PETG, **supports off**. The files are already the right way up.

The test pieces are done. The cap printed with them is the real one, so keep it.

| File in `print/` | Copies | Time each | Filament each | Notes |
|---|---|---|---|---|
| `TEST_rail.stl` | 1 | 38 min | 16 g |
| `TEST_slider.stl` | 1 | 21 min | 7 g |
| `TEST_post.stl` | 1 | 39 min | 4 g |
| `cap.stl` | 1 | 42 min | 7 g |
| `foot.stl` | 1 | 2 h 31 min | 66 g |
| `housing.stl` | 1 | 2 h 38 min | 103 g |
| `lid.stl` | 1 | 1 h 45 min | 73 g |
| `drawer_0.stl` to `drawer_3.stl` | 1 of each | 1 h 6 min | 38 g |
| `drawer_necklace.stl` | | 1 h 6 min | 38 g | Same drawer with a necklace symbol, to use instead of a numbered one |
| `drawer.stl` | | 1 h 5 min | 38 g | Same drawer without a number |

These are Bambu Studio estimates with standard settings. For a stronger post, set 5 walls for the foot and the cap; that takes a little longer.

**Check with the test pieces and the cap:**

- The cap screws onto `TEST_post` by hand, all the way down.
- `TEST_rail` turns freely on the smooth part of `TEST_post`.
- `TEST_slider` goes in under the roof, tab outwards. Without pressing it down, it slides easily, clicks shut and stops before it comes off. A firm pull gets it off.

## Putting it together

1. Glue the lid onto the four walls of the housing, with the rim up. Keep glue off the centre hub.
2. Put the housing over the post and screw the cap on.
3. Push in the drawers.

The cap is also the top of the finished stand. It moves up as layers are added.

## Changing the design

Settings are at the top of `model.py`. It needs [uv](https://docs.astral.sh/uv/).

```bash
uv run python model.py                      # rebuild print/*.stl and assembly.step
uv run python model.py drawer_0             # rebuild one file only
uv run python check.py fit                  # clashes should be 0
uv run python check.py slide                # drawer against rail: only the click and the stop should touch
uv run python check.py thread               # the screw joint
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
| You want other labels, for example 4 or A | `LABELS`; symbols are drawn in `SYMBOLS` |
| You want deeper drawers | `DRAWER_H` |
| You want drawers without a splitter | `SPLIT_T = 0` |
| Small things slip past the splitter at the front | `DIP_Z` (higher leaves less room for a finger) |

## Credit and license

Remix of [Rotating stand for earrings, rings and small necklaces, expandable](https://makerworld.com/models/170768) by [Habitaritus](https://makerworld.com/@Habitaritus), licensed BY-NC-SA. The parts here are redrawn from scratch in `model.py`, with changes.

This version is under the same license, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (see `LICENSE`). If you share it, credit the original, keep the same license and don't sell it.

The original files aren't in this repo; download them from MakerWorld. Another remix of the same stand, [Rondel Stud Earring Holder](https://makerworld.com/en/models/2497059-rondel-stud-earring-holder) by Rackel_Lino, isn't used here. Its MakerWorld Exclusive License only allows remixes to be shared on MakerWorld, so don't build a layer for this repo from it.
