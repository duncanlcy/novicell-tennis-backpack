# Novicell Tennis Backpack

A backpack sized for **one adult tennis racket** and **one pair of tennis shoes**. It does not have a second racket slot, a ball pocket, or a clothes compartment.

The [product demo](https://duncanlcy.github.io/novicell-tennis-backpack/) holds **30 bag rooms** in **15 rows of two**. Each room prints one line of tennis on the shoe panel, the kind of line a player recognizes: 6–6, match point, ace, deuce, breadstick, bagel. Open a room, then slide up or down on the picture to turn that bag through eight angles. Room 01 is photographed. Rooms 02–30 are waiting for their own pictures.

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

![Front and side elevations](design/elevations.svg)

## Why this shape

A racket is long and thin. A pair of shoes is short and thick. The bag follows that: slim beside the racket head, and deeper only in the lower third, where the shoes sit in front of the narrow grip.

| Item | Size the bag is built around |
| --- | --- |
| Racket | 27 in / 686 mm long, head up to about 12.5 in / 318 mm wide with the bumper |
| Shoes | One pair, side by side, up to about US men's 13 (about 320 mm long) |

## Compartments

**Racket sleeve.** One vertical sleeve on the back panel, head at the top, grip at the bottom. Internal size 730 × 330 × 45 mm, with foam around the hoop. A full-length side zipper opens the sleeve without opening the shoes.

**Shoe bay.** One bay in front of the grip, internal size 340 × 250 × 150 mm. The shoes sit next to each other, not stacked. Its zipper is separate from the racket zipper, and a fabric wall keeps grit off the frame. One grommet at the bottom lets water out.

Nothing else is packed in the body. A strap slip for a phone can be added later; it is not part of this capacity.

## Outside dimensions

| | Millimetres | Inches |
| --- | ---: | ---: |
| Height | 780 | 30.7 |
| Width | 360 | 14.2 |
| Depth at the racket head | 90 | 3.5 |
| Depth at the shoe bay | 200 | 7.9 |
| Empty weight target | 480–550 g | 1.1–1.2 lb |

## Carry

Two shoulder straps, a sternum strap, and a top grab handle. The sternum strap matters because the load is tall. The back panel is padded mesh. The shell is 600D recycled polyester. The shoe bay lining is a wipe-clean coated fabric.

Proposed colours: court green shell (`#1f4d3a`) and a stone-coloured shoe panel (`#e7e1d6`).

## What it will not hold

- A second racket
- A can of balls
- A change of clothes
- A junior racket longer than 27 in, or an extended-length adult frame, without a longer sleeve
