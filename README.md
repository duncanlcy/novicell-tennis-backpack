# Novicell Tennis Backpack

A backpack with **two compartments**. The outer one, farthest from the wearer's back, holds **one adult tennis racket**. The inner one, against the back, holds **one pair of tennis shoes** and **a change of clothes**. It does not have a second racket slot or a ball pocket.

The [product demo](https://duncanlcy.github.io/novicell-tennis-backpack/) holds **30 bag rooms** in **15 rows of two**. Room 01 prints **6–6** on the shell. The shell can be all green, all blue, or all red. The other rooms show a line of tennis on the shoe panel, the kind of line a player recognizes: match point, ace, deuce, breadstick, bagel. Open a room, then slide up or down on the picture to turn that bag through eight angles. Room 01 is photographed. Rooms 02–30 are waiting for their own pictures.

To fill a room, add these eight files under `docs/bags/NN/` and set `"ready": true` for that bag in `docs/catalog.json`:

| File | Angle |
| --- | --- |
| `00-front.jpg` | Front |
| `01-front-right.jpg` | Front right |
| `02-right.jpg` | Right side |
| `03-back-right.jpg` | Back right |
| `04-back.jpg` | Back |
| `05-left.jpg` | Left side |
| `06-front-left.jpg` | Front left |
| `07-above.jpg` | From above |

The compartment drawing is on its own page: [two compartments](https://duncanlcy.github.io/novicell-tennis-backpack/compartments.html).

![Front face and side section, with the racket outside and shoes and clothes inside](design/elevations.svg)

## Why this shape

A racket is long and thin, so the outer compartment runs the full height and stays about 45 mm deep. Shoes are short and thick, and a change of clothes sits just above them, so the inner compartment is only the lower part of the bag. The head of the bag stays slim because it is racket only.

| Item | Size the bag is built around |
| --- | --- |
| Racket | 27 in / 686 mm long, head up to about 12.5 in / 318 mm wide with the bumper |
| Shoes | One pair, side by side, up to about US men's 13 (about 320 mm long) |
| Clothes | One tennis shirt, one pair of shorts, and one pair of socks, folded above the shoes |

## Compartments

**Outer compartment, the far one.** One vertical racket compartment on the face away from the back. Internal size 730 × 330 × 45 mm, head at the top, grip at the bottom, with foam around the hoop. Its zipper opens the racket without opening the shoes or the clothes.

**Inner compartment, against the back.** One compartment on the back side of the dividing wall. The shoes sit at the bottom, side by side, in a space 340 × 250 × 150 mm. The clothes sit above them, in a space 320 × 280 × 70 mm. A fabric shelf keeps the shoes from pushing into the clothes. This compartment has its own zipper, a wipe-clean lining, and one grommet under the shoes.

A strap slip for a phone can be added later. It is not part of this capacity.

## Outside dimensions

| | Millimetres | Inches |
| --- | ---: | ---: |
| Height | 780 | 30.7 |
| Width | 360 | 14.2 |
| Depth at the racket head | 90 | 3.5 |
| Depth through the clothes | 140 | 5.5 |
| Depth through the shoes | 210 | 8.3 |
| Empty weight target | 560–680 g | 1.2–1.5 lb |

## Carry

Two shoulder straps, a sternum strap, and a top grab handle. The sternum strap matters because the load is tall. The back panel, which closes the inner compartment, is padded mesh. The shell is 600D recycled polyester. The inner compartment is lined with a wipe-clean coated fabric.

Proposed colours: court green shell (`#1f4d3a`) and a stone-coloured shoe panel (`#e7e1d6`).

## What it will not hold

- A second racket
- A can of balls
- More than one change of tennis clothes
- A junior racket longer than 27 in, or an extended-length adult frame, without a longer sleeve
