# Amfleet research notes

Findings behind `amfleet.scad` and `metroliner.scad`, 2026-12-31. The Metroliner has [a section of its own](#the-metroliner). Heights are above top of rail (ATR); lengths are from the end wall at the restroom end: the end with the group of four windows on the coaches, and of three on the cafe car.
Left and right are as you face that end. HO conversion: mm = inches x 25.4 / 87.1. Numbers in [brackets] are in the list of sources at the end.

Confidence: **W** published figure, **D** the DOT report on trucks [5], **M** measured from photos, **G** guess or simplification, **S** simplified for printing.

## Main dimensions
No dimensioned drawing of an Amfleet was found. There are floor plans without dimensions, [30].

| Item | Prototype | From |
|---|---|---|
| Length over the couplers | 85' 4" | W [1] |
| Width, height, floor | 10' 6", 12' 8", 51.5" | W [1]. The NTSB [9] gives the same length and width but 14' 8" for the height: two feet more than the photos allow, so probably a slip |
| Truck centers | 59' 6" | D; the camera fits agree |
| Wheelbase | 102" | D |
| Wheel diameter | 36" | W [1] |
| Glass of a window | 18 x 64" (I), 22 x 64" (II) | W [1] |
| Weight | 106,000 to 113,000 lb | W [1] |
| Body, end wall to end wall | 992" | M |
| Window centers | 188, 268, 348, 428, then 530, 610, 690, 770, 850" | M, both cars |
| Window frames | 65.9" wide; 85.4 to 105" ATR (I), 83 to 107.5" (II) | M |
| Vestibule doors | center 21.5" from the end, 28" wide, top at 126" | M |
| Bottom of the side | 43" | M |
| Smooth band along the windows | 80.9 to 109.8" | M |
| Corrugations | 9 below the band, 2.87" apart; 7 above, 2.9" apart, then the roof | M |

**How they were measured.** The camera was solved for in two nearly broadside photos, with position, direction, and focal length free, from the wheels (36" circles at known places), the windows,
and the ends of the car. Errors in the 3840-pixel pictures:

| Photo | Car | rms | Largest |
|---|---|---|---|
| [P1] | 82611, Amfleet I | 1.86 px | 7.3 px |
| [P2] | 25003, Amfleet II | 1.88 px | 8.1 px |
| [P29] | 43391, cafe car, left side; 4608 pixels wide | 2.9 px | 11.1 px |
| [P24] | 43377, cafe car, right side; 4032 pixels wide | 3.2 px | 10.7 px |

- The width was left free as a check: it came out at 125.2", against 126" published.
- 21020 [4], seen square from the side, was fitted lengthwise only: 0.75 px rms. It has the same layout.
- The body has the same windows and trucks in both cars. Only the height of the windows, the vestibules, and what hangs under the floor differ.
- For the cafe car the windows of the coach were taken as known, and only the camera was solved for. All seven fit, so they are at the same places.

## The cars
- **Order (W [1]):** 57 "non-powered Metroliner cars" on October 12, 1973, then 200, 35, and 200 more: 492 Amfleet I. Shown at Budd on June 19, 1975; first run on the Northeast Corridor on
  August 5, 1975; last delivered in June 1977. 150 Amfleet II ordered March 13, 1980; first four delivered October 28, 1981, last June 11, 1983. The last intercity cars Budd built.
- **Shape:** the shell of the Budd Metroliner of the 1960s [1] [2].
- **Coaches (W [1]):** 361 Amfleet I, of which 271 for short distance with 84 seats and 90 for long distance with 60. 125 Amfleet II, all long distance, with 59 seats: two and two, and a single accessible seat.
- **So "long distance" has two meanings.** This model uses it for the Amfleet II. The 60-seat Amfleet I is not modeled.
- **Booklet of August 1990 [6]:** the Amfleet I coach has "two lavatories at one end of the car"; the Amfleet II coach has 55 or 59 seats, and at one end "two lavatories and a dressing room."
- **Numbers:** 21000 series at first; now 82500-82999 (I) and 25000-25124 (II) [1]. The roster [8] shows both kinds in use around 2000 to 2003.
- **In service in October 2025:** 447 and 136 [1] [10].

## What tells the two apart (M, W)
| | Amfleet I | Amfleet II |
|---|---|---|
| Vestibules | both ends | restroom end only |
| Windows | 18" | 22" |
| Train name sign | above the band, x 50-71", at each door | in the band, x 98-113" |
| Left side, underfloor | no tank | large tank with a slanted end, x 307-389" |
| Toilets | chemical flush | retention, W [1] |

## Which end the restrooms are at
**The end with four windows, on both coaches.** The floor plans [30] draw the windows, in groups of four and five, and put both restrooms at the four. Scaled to 992", their windows are within about 9" of the measured
places on the Amfleet I and within 3" on the Amfleet II. The booklet [6] says that one end has both, but not which end. The wheelchair signs on 25003 and 82611 are at that end too.

## Floor plans [30]
| Plan | What it shows | In the model |
|---|---|---|
| Amfleet I coach | the later version, with restrooms about 100" long and larger spaces for wheelchairs; 72 seats today [1] [32] | not used but for the restroom end. The model is the 84-seat car, as built |
| Amfleet II coach | 59 seats: 15 rows on the left, 14 and a single seat on the right, about 50" apart, the first back at 177" | used for the rows and rooms |
| "Amfleet/Horizon Cafe & Lounge Car" | snack bar at x 384-573" on the right, tables on both sides of it, a restroom on the left and dry storage on the right at the front | used for the cafe car. Its door in the side at the snack bar is not on any Amfleet I in the photos, so the plan is probably of an Amfleet II lounge |

## Cafe car (Amfleet I)
- **Which one:** the Full Dinette, 43344 to 43397 [1]: 24 seats at one end and 32 at the other, all at tables [32]. That is three and four booths on each side: one at each window. 46 were active in 2018 [32].
- **Before that (W [1], [34]):** 54 Amcafes (20000 series) with a snack bar in the middle and 53 or 55 coach seats, 37 Amdinettes (20200 and 20750 series) with eight booths and 20 or 23 coach seats, and Amclubs. They were rebuilt and
  renumbered many times. The Club-Dinette (48000 series) has business class seats, two and one, in place of the booths at the end with four windows [P35]. Not modeled.
- **Windows (M):** those of the coach without the two at 428 and 530": the snack bar is behind the blank wall. The same on both sides, and on every cafe car in the photos [31].
- **Roof (M):** one more vent on each side at x 474", at the snack bar.
- **Sides (M):** a FOOD SERVICE CAR board at x 72-122" from each end, 115-122" ATR, next to the train name sign.
- **Snack bar:** plan [30] for the outline, photos [P36] to [P39] for what is on it. Cupboards and counter along the right wall, tall cupboards with ovens at the ends, and a counter in front that bends back at both ends.
- **Booths:** benches and tables from [P33] and [P34]. The leg of a table widens to the top so that it prints without supports.
- **Guesses (G):** the space for a wheelchair is left out, the closets behind the last booths, and the height of everything. Over the snack bar the real ceiling is flat and lower; here it is that of the coach, without racks.

## Interior
| Item | Used | From |
|---|---|---|
| Seats | 84 (I), 59 (II), 56 (cafe) | W [1] [6] [32] |
| Row spacing | 39" (I), 49.85" (II) | I: 39 in forum posts [27], and it fills the car with the right number of rows. II: plan [30] |
| Restrooms at the front (I) | x 47-100", both sides | G for the size; photos [P20] [P21] for what is in them |
| Restrooms at the front (II) | left x 47-143", right 47-111", then luggage shelves to 133" | plan [30] |
| Baggage racks, closets at the rear | | II: plan [30]; I: G |
| Seats | 18.5" wide, solid underneath; on the Amfleet II out to the leg rests | G, by eye from [P15] to [P19] |
| Overhead racks | 11" deep, 45 degrees | simplified to print without supports |
| Ceiling, the real one | flat panel in the middle, 60" wide at 134.5"; coved sides down to the racks; two light strips along the car, 25-28.5" from the center line | by eye from [P15] to [P19] |
| Ceiling over the vestibules | flat, at 129", 45.5" from each end | G |
| Ceiling of the model | a vault, not like the real one: see "First test print" | S |

- **Dressing room:** the Amfleet II had one in 1990 [6]. The plan has none: the larger restroom seems to have taken its place.
- An FRA crash test report [22] is described in a search result as using Amfleet dimensions with rows 52" apart. The report itself could not be opened.
- The two halves of each interior meet between two rows, where only the floor crosses. On the cafe car it is just before the rear wall of the snack bar.

## Truck (D)
Budd Pioneer III, report [5] section A1.1, pages A1-3 to A1-15 (PDF pages 81 to 93), exploded view on A1-4. The PDF is [in `docs/`](docs/DOT-FRA-ORD-96-01-Design%20Data%20on%20Suspension%20Systems%20of%20Selected%20Rail%20Passenger%20Cars.pdf).

| Part | Report, inches | In the model |
|---|---|---|
| Frame | two halves that can twist against each other | one piece |
| Bearings | inside the wheels | same; the axle snaps in from below |
| Springs | 90 apart across the car; coil with an air spring in it | same, on the chassis |
| Anchor rods | 108 apart, 20 up | same, on the chassis, with the V bracket toward the end of the car |
| Brakes | two discs on each axle | discs and arms, part of the truck |

- The bolster is tied to the body by the anchor rods, so it stays square to it while the frame turns. That is why the bolster, springs, rods, and brackets are on the chassis here.
- Tread brakes were added in a later rebuild [1]. Left out.

## Underfloor (M)
`docs/chassis_labels.pdf` has every part with its measured position. Right side from 82611 [P1], left side from 25003 [P2]; 21020 [4] has the same boxes on the left but no tank.
- **Cafe car:** left side from 43391 [P29], right side from 43377 [P24]. The batteries and what is behind them are where the coaches have them. In place of the tank of the Amfleet II there is a second compressor. On the right are two louvered
  boxes, and the air reservoir is about 100" nearer the restroom end than on the coach. The right side is too dark in the photo behind x 607", so something may be missing there.
- "Identified" in the PDF means that a photo shows what the part is. The compressors (one has a control box marked AMF), battery boxes, air valves, 480 V boxes, and waste tank are likely, not certain.
- The right side of an Amfleet II was not measured: it is assumed to be the Amfleet I's.
- How far in the boxes reach is not known (G). If they hang farther in than 48" from the middle, their places along the car are off by some inches.
- The box at the front left was moved from 211-245" to 221-247", and cut short, to clear the truck in curves.

## Paint schemes
Dates: [3], which cites Amtrak's own guide of 2019 [11]. The names Phase IVb and VI mean the same scheme.

| Scheme | Copied from | How sure |
|---|---|---|
| Phase I | stripes from 21020 [4] and [P12]; arrow from a painted postcard [P11] | arrow: size and place are a guess |
| Phase II | 21020 [4], [P12], [P13], [P14] | words to about 5" |
| Phase III | Amfleet I 21267 [8]; Amfleet II lounge 28013 [4] | coach lettering of the II is a guess after the lounge |
| Phase IV | 21160 [8], [P7], and 25043 [P4] (for the II) | words to a few inches |
| NortheastDirect | [P8] | drawn by eye |
| Phase V, Acela Regional | 82009, 82069 and 82513 [8], [P9], [P10] | shapes at the ends from photos; the middle one is a guess |
| Phase VI | 25067 [P3], measured to about 2"; 25043 [P4], 25085 [P19], 25100 [P5]. Amfleet I after a model, [P6] | good for the II |
| Phase VII | 82611 [P1] and 25003 [P2], measured to about 2"; color coding [12] | one side of each car seen; the other is taken to match |

- Every Amfleet II came from Budd in Phase III, so there is no Phase I or II sheet for it. Phase V was worn by Amfleet Is.
- **Cafe car,** each sheet from photos of cafe cars: Phase III 43306, Phase IV 43043 and 20038, Phase V 28350, all [31]; Phase VI 43391 [P29], 43351 [P31], and 43379 [P32]; Phase VII 43377 [P24] and 43384 [P30]. VI and VII were measured to about 2",
  the others drawn by eye. For Phases III, V, and VII only one side was seen. No photo of the lettering in Phases I and II was found, so there are no sheets for them.
- Business class in Phase VII has light blue ends instead of green ([P22] to [P24]). Not provided.
- The logo of 2000 was traced from the photo of 25067. The lettering is set in the nearest free fonts.
- The raised number boards are at x 464-495", 59-66" ATR.

## Model engineering
| Item | Value |
|---|---|
| Shell wall | 1.3 mm |
| Raised trim and ribs | 0.63 mm wide at the wall, 0.35 mm high, with a sloped underside: see "First test print." Roof ribs 1.2 mm apart, coarser than real |
| Chassis clearance | 0.25 mm per side |
| Step wells | on the chassis, with the seam at the bottom of the side, so that the shell stands flat on the bed |
| Bearings | bore 0.3 mm over the 3.6 mm axle, mouth 0.32 mm under it: from the M3 |
| Wheels | 36": 10.5 mm tread. 14.4 mm between the backs |
| Screws | M2 x 6, 5 mm head. Six hold the shell: four at the ends, two near the middle |

- Checked in software: closed meshes; no contact between shell, chassis, interior, and trucks, on the way in and at 12 degrees of swing either way; eight controls that must collide do.
- Supports, times, and weights come from slicing in Bambu Studio 2.9.2.
- **Checked by printing:** the fit of axles, wheels, and trucks, on the first Amfleet.
- **Not checked:** a print of the changes made after it, bought wheelsets, coupler height, and coupled cars on curves.

## First test print
The first Amfleet came off the printer in December 2026. Axles, wheels, and trucks fit perfectly and have not been changed since. Four things needed work. The printed plate's G-code was measured to find out why, and all five cars were changed.
"Hangs" means a wall line whose middle lies past the layer below it.

| What was wrong with the print | What the G-code shows | Change |
|---|---|---|
| Ceiling: strings and loose strands, supports hard to remove | The fine lines for the joints between panels cut the first layer of the ceiling into patches. Each patch was edged by strands 21 mm long that hung: 1,745 mm in one layer, and 582 mm over the vestibules | A vault without joints or supports |
| Two of the ribs on one side came loose and had to be glued | The ribs had flat undersides, so nearly the whole first line of each hung, 200 to 250 mm per rib. Those from 62 to 76" above the rail hung on one side of the car only | The undersides slope: each rib grows out of the wall in three layers and is 0.18 mm taller |
| The shell needs screws nearer the middle | Not in the G-code: there were screws only at the ends, 277 mm apart | Two more near the middle |
| A tab at the very ends of the interiors had to be cut off | The cutouts for the screw blocks began 0.77 mm from the end of the tray and left a strip there | The cutouts run out to the end |

- **Ceiling.** The sides rise at 30 degrees, as before, but up to 146.6" above the rail instead of 134.5", where only 8.8 mm is left to bridge. 1.6 mm of roof remains over it. In the G-code of all five shells every line of that
  layer runs straight across the car, 8.9 mm at most, and there is no support above 3.1 mm. It is less like the real ceiling, which is flat and 12" lower in the middle.
- **Ribs.** Measured the same way, none of the ribs hangs any more, nor do the moldings along the window band or the lower edges of the window frames. What is left was in the first print too and gave no trouble: the tops of the windows, and a small step low on the body.
  The four ribs on each shoulder of the roof are wider, and the outermost one, which began as a loose sliver, is gone.
- **Screws near the middle.** One on each side, not across from each other, each in a gap in the equipment under the floor and as far as possible in the leg room between two rows. In inches from the front end, right side then left side:
  Amfleet I coach 524 and 486, cafe car 500 and 494.5, Amfleet II 517 and 414, Metroliner as built 378 and 468, rebuilt 436 and 477. On the Amfleet I coach one battery box is 5" shorter than measured, to clear a screw head.
  The blocks show inside, a little. The [R46](https://github.com/jsoltren/nyc_subway_r46) also has two screws in the middle of the car.
- **Result for the plates:** 0.9 to 1.0 h and 8 to 9 g less per car, because the supports are gone.

## One plate per car
`plates/Amfleet_plates.3mf`, written by `plates/make_plates.py`, after the M3's. Checked by slicing all three plates with Bambu Studio 2.9.2 from the command line, without slicing warnings, and measuring the G-code.
Not checked: opening the project in the program's window, and a print of it.

**The ceiling up to the first test print.** This is how it was before it became a vault (see "First test print"), kept for the measurements. The slicer gave no warning, and the bridges looked short enough, but it printed badly: the numbers below
leave out the strands along the joints. It was simplified as on the M3, so that a single line of supports is enough. Both heights stayed. What changed:
- One flat middle, 72" wide in the car and 86" over the vestibules, and sides that slope up to it at 30 degrees. Nothing hangs lower than what is beside it. The first version had the 60" panel hanging 2" below its coves, so it started in midair.
- The middle is as wide as it is to leave the luggage racks open, and over the vestibules so that the slope ends above the door windows of the Amfleet II.
- Joints between panels are lines 0.5 mm wide and two layers deep, right across the flat middle, the way the bridges run. Anything along the car would cut the bridges, so the light strips are left to paint.

The Amfleet I coach's plate, all with the 0.12 mm profile:

| Ceiling | Supports | Longest bridge, car and ends | Time | Plastic |
|---|---|---|---|---|
| the first one | tree (auto) | | 11.0 h | 146 g |
| the first one | tree (auto), critical regions only | | 10.6 | 143 |
| simplified | tree (auto) | | 10.5 | 144 |
| **simplified** | **tree (manual), 6 mm line** | **7.4 and 9.5 mm** | **9.0** | **133** |
| simplified | tree (manual), 3 mm line | 9 and 11 mm | 8.7 | 131 |
| simplified | none | 21 and 25 mm | 7.8 | 124 |

- Bridges are the longest stretch of a line in the first layer of the ceiling with nothing under it, leaving out single lines beside the steps. With the 6 mm line there is one of those, 13.6 mm, at the front step.
- The line of supports stops 0.8 mm short of the steps. With the M3's 1.2 mm, two more lines beside them bridged 12 and 16 mm.
- **The type must be "tree (manual)."** With "tree (auto)" the slicer supports far more than it has to, as on the M3.
- A second opinion, `tools/check_gcode.py` of the [M3](https://github.com/jsoltren/lirr_mnr_m3), finds six lines over 10 mm in the ceiling, up to 11.6 mm. It also lists lines up to 17.2 mm that lean out along the walls, under the
  ledges and over the windows. The M3's own plate has longer ones of both kinds.
- **Bambu Studio's slicing warnings are not in the sliced file.** From the command line they show only with `--debug 2`, as "slicing warnings" (found on the M3). The first version of these plates, checked without that, had one:
  "floating regions" in both halves of the Amfleet II's interior. The lower edges of its leg rests started in midair. Now the base of each seat reaches out to the leg rest at 45 degrees. The parts that are on no plate,
  `truck_metal`, `wheels`, and `wheels_metal`, were sliced the same way and give no warnings.
- The reasons for this shape of ceiling and for these supports are in the M3's RESEARCH.md, "Lessons for the next car."
- The step wells of the chassis stick out 1.5 mm from its floor, so they are marked for supports too. With those under the shell's six screw blocks that is about 0.8 g per car now.

**Layout.** The Amfleet's shell and chassis have square ends, where the M3's are rounded, so they need more room. The best that the two can do side by side:

| Kept at the edge of the bed | Angle | Between shell and chassis | The same, first layer |
|---|---|---|---|
| 0.5 mm | 36.8 | 8.0 mm | 10.6 mm |
| **0.75** | **36.9** | **7.0** | **9.6**, room for two 4.5 mm brims |
| 1 | 37.2 | 5.7 | 8.4 |
| 1.5, as on the M3 | 37.5 | 3.7 | 6.4 |

- The 0.75 mm is higher up, where the body and the step wells bulge. On the bed itself both stay 1.5 mm or more from the edge, like the M3.
- The X1C cannot print the front left 18 x 28 mm, and draws purge and calibration lines along the front. Everything but the chassis stays clear of them; the chassis lies on its floor, which the interior covers.
- The marks for supports are worked out from the numbers in `amfleet.scad`, so they follow if the screw blocks are moved.

## The Metroliner
Behind `metroliner.scad`. Here lengths are from the end wall at the **blind** end, the one without a cab; right and left are as the engineer sees them, looking out of the cab. Everything not listed is as on the Amfleet.

### The cars
- **Order and types (W [2], [37]):** built by Budd for the Pennsylvania Railroad, 1967 to 1969: 31 coaches (800 to 830), 20 snack bar coaches (850 to 869), and 10 parlor cars (880 to 889). In service from January 16, 1969, by then for Penn Central.
  The railroad ordered 20, 20, and 10 in 1966, and the state of Pennsylvania 11 more coaches, for a service between Harrisburg and Philadelphia that never came about [37].
- So there was more than one kind of car, but all had one cab. The snack bar and parlor cars have other windows and interiors than the coach. Only the coach is modeled.
- **As built, the roof was flat (M).** The housing of the rebuilt cars holds the resistors of the dynamic brakes and the air intakes for cooling the equipment under the floor [48].
- **Rebuilt with a housing on the roof (W [38]):** four cars, 815, 816, 862, and 867, had an earlier kind from tests in 1972 to 1974. The program proper was at General Electric in Erie, Pennsylvania: the first train of rebuilt cars
  ran on May 17, 1979, and by November 15, 1979, 31 of 37 were back. Coaches: 806, 810, 811, 814 to 818, and 821 to 830 [37].
- **Seats (W [39]):** coach 76, snack bar coach 60, parlor 34 as built; 72, 56, and 48 after the rebuilding.

### Dimensions
| Item | Prototype | From |
|---|---|---|
| Length over the couplers, width | 85', 10' 6" | W [2] |
| Height over the pantograph, locked down | 14' 10" | a page on DeviantArt [48], through a search summary: the only figure found, so not certain |
| Weight | 166,000 lb | W, a copy of [2] seen in a search summary |
| Truck centers, wheelbase, wheels | 59' 6", 102", 36" | D [40]; the same as the Amfleet's |
| Windows | the Amfleet I's nine, and a narrow one at x 106-142" on both sides | M |
| Side doors | center 21.5", as on the Amfleet, and x 921.5-949.5" at the cab end | M |
| Cab side window | x 954-971", 81-110" ATR, on the right side only | M |
| Nose | begins at x 951.5"; farthest forward at a crease 77.6" ATR, x 998"; middle panel 52" wide | M |
| On the nose | engineer's window 24.5" wide and the door's 15.5", at the engineer's right; number board 21 x 15" at the other side; headlights 145" and marker lights 132" ATR | M |
| Air outlets in the sides | x 192-244 and 740-792", 49-67.5" ATR | M |
| Vents at the edge of the roof | x 75, 95, 877, and 897"; on rebuilt cars also 857" | M |
| Housing on the roof | base x 262 to 775" at 132" ATR; top x 280 to 698" at 171.5" ATR; louvers x 308 to 687" | M |

**How they were measured.** As on the Amfleet: the camera was solved for from the windows, taken as known. Then the rest was measured on the plane of the side, or from two photos at once.

| Photo | Car | Used for | Errors |
|---|---|---|---|
| [P41] | 817 | right side, nose | windows within 1 to 3" |
| [P42] | 826 | left side, nose | windows mostly 1 to 4 px |
| [P43] | 880, parlor car | left side and housing, rebuilt | windows mostly under 4.6 px; two points on the nose 9 and 14 px |
| [P44] | 856, snack bar coach | housing, together with 880 | 0.4 to 4.4 px for the points of the housing seen in both |

- The two sides agree on the number plate and the air outlets to 1 to 4".

### Truck (D)
General Steel Industries' General 70, reports [40] and [41]. The drawings are figures 2.2-1 and 2.2-2 of [40].

| Part | Reports | In the model |
|---|---|---|
| Frame and axle boxes | outside the wheels; cast | outside, for looks; an inner frame like the Amfleet's carries the axles, so that both take the same wheels |
| Equalizer beams, with coil springs | one on each side | same, part of the truck |
| Bolster, with coil springs under the body | 46" from the middle | same, on the chassis, because it stays square to the body |
| Anchor rods | 54" from the middle | on the chassis, 56" from the middle: the frame, which is outside the wheels here, has to turn 12 degrees |
| Motors, gears, brakes | one motor for each axle | left out; the brake arms are the Amfleet's (S) |

- **Both trucks have the V brackets of the anchor rods toward the blind end** (M, 817 and 826). On the Amfleet they are toward the nearest end.
- Report [5] describes other trucks of the General 70 family, and names the Metroliner service, but has no section on this truck.
- The PDFs of the M3 [28] and R46 [29] projects were searched too. Only [5], which all three projects share, mentions the Metroliner.

### Underfloor (M)
`docs/metroliner_chassis_labels.pdf` has every part. Right side from 817 [P41], left side as built from 826 [P42], rebuilt from 880 [P43].
- **Only the main transformer has a name from a source:** [40] puts it under the middle of the car. The air tank, pipes, and inlets are named by their looks. Everything else is "not identified."
- 880 is a parlor car. That the rebuilt coaches have the same equipment is assumed.
- The right side of a rebuilt car was not measured, for lack of a photo that shows it well. It is taken to be as built.
- Boxes and tanks next to the trucks are cut short or moved, to clear them in curves. How far in the equipment reaches is a guess (G).

### Interior (G)
**No floor plan was found.** 76 seats, two and two, are 19 rows: one at the narrow window and two at each of the nine others, 41" apart. 72 are 18 rows, 43" apart. Photos of 1974 [P45] show the seats, cloth in red and orange, the racks, and the engineer's desk.
The restrooms at the blind end, the lockers and baggage racks behind the cab, and the way through the cab are guesses. The ceiling is the Amfleet's, but it comes down over the cab, because the roof does.

### Paint schemes
| Scheme | Copied from | How sure |
|---|---|---|
| Pennsylvania, 1968 | 800 [39], 817 [P41], 826 [P42] | places to about 2"; the letters in the keystone by eye |
| Penn Central, from 1969 | 803 [P46]; 801 in 1975 [39], whose mark is traced | the marks on the sides are placed as the keystones were. 803 had none on the nose |
| Amtrak, arrow plates | 815 in 1977 and 813 in 1980 [39]; the plate at the blind end from [42], figure 10 | the plate to about 2" |
| Amtrak Phase I | 809 at Trenton, October 1972, and 826 [39] | one side of each seen; to about 2" |
| Amtrak Phase II, rebuilt | 823 and 824 in 1980 [39], 880 [P43] | stripes and nose to about 1" |

- The marks and the word Amtrak read the same way on both sides. The arrow in the band of Phase I points to the cab on both.
- 815 had one of the test housings on its roof when it was photographed. 813, never rebuilt, is the better match for the model.

### Model engineering
- **Checked like the Amfleets:** meshes; shell, chassis, and interior on the way in; swing of 12 degrees with every kind of wheels; the pantograph on its pins; and three controls that must collide. The three Amfleets were rebuilt too: their files are identical
  to those before the Metroliner was added.
- **Louvers of the housing:** each slat grows out at 45 degrees. A first version had flat grooves, which the G-code showed as bridges 110 mm long. The mesh in its front ends below the edge of the roof, or it would have left slivers.
- **Plates:** one for each car, two alike in each project. The outer frames make the trucks 26 mm wide, and the cab end is 6" longer, so the parts were placed by a search over random layouts. At least 0.8 mm is left between brims.
- Slicing in Bambu Studio 2.9.2 with `--debug 2` gives no slicing warnings for either project, nor for `truck_metroliner_metal`. The `assembled_...` files give "unsupported overhangs."
- **Not checked:** a print of anything, opening the projects in the program's window, and a coupled pair on curves.

## Open questions, most useful first
1. A floor plan of the Amfleet I coach with 84 seats, as built.
2. A broadside photo of the right side of an Amfleet II, underfloor.
3. A photo of an Amfleet with the Phase I arrow, and a clear one of the lettering on a Phase III Amfleet II coach.
4. The underside.
5. The right side of a cafe car, underfloor, in better light, and its lettering in Phases I and II.
6. Shaft sizes of 36" HO wheelsets sold today.
7. For the Metroliner: a floor plan of the coach, a broadside photo of the right side of a rebuilt one, a diagram of what is under the floor, and a dependable figure for the height. The *Car and Locomotive Cyclopedia* of 1970 should have a drawing.

## Sources
Everything that was used, looked at, or tried. "Not opened" means that the link was dead, refused, or returned an error page instead of the file; it is listed all the same, with the name of the file. Links were tried on 2026-12-30 and 31.

**Read and used**
1. "Amfleet," Wikipedia, https://en.wikipedia.org/wiki/Amfleet. Dimensions, orders, dates, seats, numbers. It cites newspapers and Amtrak documents for them
2. "Budd Metroliner" and "Budd Pioneer III," Wikipedia, https://en.wikipedia.org/wiki/Budd_Metroliner and https://en.wikipedia.org/wiki/Pioneer_III
3. "Amtrak paint schemes," Wikipedia, https://en.wikipedia.org/wiki/Amtrak_paint_schemes
4. David C. Warner and Elbert Simon, "50 Years of Amfleet," *Passenger Train Journal*, https://passengertrainjournal.com/50-years-of-amfleet/. Photos of 21020 (Kevin EuDaly collection) and 28013
5. "Design Data on Suspension Systems of Selected Rail Passenger Cars," DOT/FRA/ORD-96/01, US Department of Transportation, Federal Railroad Administration, 1996, section A1.1 "Budd Pioneer III." In `docs/`
6. "Amtrak's Passenger Trains," Amtrak Public Affairs, August 1990, booklet, David Mangold Collection, `NRPC Amtrak's Passenger Trains 8-1990.pdf` in http://www.multimodalways.org/docs/railroads/companies/Amtrak/
7. "A Guide To Amtrak's Paint Schemes," TrainWeb, http://www.trainweb.org/amtrakpix/paintschemes/paintschemes.html
8. "Amtrak's Amfleet I Coach Roster Photos," TrainWeb, http://www.trainweb.org/amtrakpix/locoshots/amfleet1/AMFLEET1.html. Photos by Geno Dailey of 82009 (July 24, 2000), 82069, 82513 (August 2002), 21267 (September 17, 2002) and 21160 (August 4, 2003)
9. "Head-on Collision of National Railroad Passenger Corporation (Amtrak) Passenger Trains Nos. 151 and 168, Astoria, Queens, New York, July 23, 1984," National Transportation Safety Board, NTSB/RAR-85/09, `NTSB_RAR-85-09.pdf`, https://commons.wikimedia.org/wiki/File:NTSB_RAR-85-09.pdf. Describes the Amfleet coaches on its page 16; no floor plan

**Cited by the articles above for figures used here; not read directly**

10. "5-year plan FY26-31," Amtrak, p. 74, `Amtrak-Service-Asset-Line-Plans-FY26-31.pdf`, https://www.amtrak.com/content/dam/projects/dotcom/english/public/documents/corporate/businessplanning/Amtrak-Service-Asset-Line-Plans-FY26-31.pdf. Through [1]
11. "Official Paint Scheme and Logo Branding Guide," Amtrak, February 2019, `Amtrak Livery and Logo Guide 2-8-19.pdf`, https://history.amtrak.com/archives/amtrak-livery-and-logo-guide-2018/@@download/item/Amtrak%20Livery%20and%20Logo%20Guide%202-8-19.pdf (dead link). Through [3]

**Looked at for background**

12. "Amtrak adds color coding to railcar paint scheme," *Trains*, https://www.trains.com/trn/news-reviews/news-wire/amtrak-adds-color-coding-to-railcar-paint-scheme
13. Angela Cotey, "Walthers HO scale Amfleet coaches and club cars," *Model Railroader*, September 15, 2014, https://www.trains.com/mrr/news-reviews/reviews/staff-reviews/walthers-ho-scale-amfleet-coaches-and-club-cars/
14. "Amtrak, Part III, Model Car Part I - Amfleet," Richmond Terminal RR, September 2014, https://richmond-terminal.blogspot.com/2014/09/amtrak-part-iii-model-car-part-i-amfleet.html
15. "Viewliner," Wikipedia, https://en.wikipedia.org/wiki/Viewliner
16. "Amtrak Passenger Advised To Contact Customer Service After Noticing Incorrect Signage On Amfleet," TheTravel, https://www.thetravel.com/amtrak-passenger-advised-to-contact-customer-service-after-noticing-incorrect-signage-on-amfleet/ (search summary)

**Not opened**

17. "Digging into the Archives: Introducing Amfleet," Amtrak, https://history.amtrak.com/blogs/blog/digging-into-the-archives-introducing-amfleet (dead link; an old copy is linked from [1])
18. "Amfleet II food service car No. 28000, 1980s," Amtrak, https://history.amtrak.com/archives/amfleet-ii-food-service-car-no.-28000-1980s (dead link)
19. "A Brief History of Amtrak Paint Schemes and Liveries," Amtrak, https://www.amtrak.com/livery-paint-scheme-history (refuses automated requests)
20. `dot_46408_DS1.pdf`, National Transportation Safety Board report PB88-916301, https://rosap.ntl.bts.gov/view/dot/46408/dot_46408_DS1.pdf (refuses automated requests). Its search summary describes a car built by Budd in 1977
21. "Refreshing the Amfleet," Amtrak, https://history.amtrak.com/blogs/blog/amfleets-new-look (dead link; seen as a search result)
22. `Crashworthiness Testing of Amtrak's Traditional Coach Seat Safety of High-Speed Ground Transportation SYstems.pdf`, Federal Railroad Administration, https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/15072/Crashworthiness%20Testing%20of%20Amtrak's%20Traditional%20Coach%20Seat%20Safety%20of%20High-Speed%20Ground%20Transportation%20SYstems.pdf (refuses automated requests)

**Seen only as search results or their summaries**

23. "Amtrak Phases - Prototype information for the modeler," Trains.com forum, https://forum.trains.com/t/amtrak-phases/290559
24. "Amtrak paint scheme phases," Trainorders, https://www.trainorders.com/discussion/read.php?4,656717
25. "Amtrak Online - Amfleet I Photos," TrainWeb, http://www.trainweb.org/amtrakonline/amfleetiphotos.html
26. "Amfleet Railcars," https://www.trains-and-railroads.com/amfleet-railcars, and "Budd Amfleet Cars-Decades of Reliability," https://worldwiderails.com/budd-amfleet-cars-decades-of-reliability/
27. Seat spacing in forum posts: "Seat comfort," https://www.amtraktrains.com/threads/seat-comfort.47005/; "Amfleet Coach Seats," https://www.amtraktrains.com/threads/amfleet-coach-seats.61272/; "Business Class on Cardinal and LSL: Seat Pitch," https://www.trainorders.com/discussion/read.php?4,4179545. The summary did not say which post gave which figure

**Related projects**

28. LIRR and Metro-North M3 in HO, https://github.com/jsoltren/lirr_mnr_m3. Printing method, wheels, axle clips, screws, and tools; the layout of this repository; the M3s in the family photo
29. NYC Subway R46 in HO, https://github.com/jsoltren/nyc_subway_r46. Wheelsets that screw together; the R46 in the family photo

**Added for the cafe car and the floor plans**

30. Craig Mashburn, "Amtrak Car Diagrams," https://www.craigmashburn.com/amtrakcardiagrams.html. Read and used: `amtrak-diagram-amfleet1-coach.jpg`, `amtrak-diagram-amfleet2-coach.jpg`, and `amtrak-diagram-amfleet-loungecar.jpg`. Not copied here
31. Amfleet I cafe car roster photos, TrainWeb, http://www.trainweb.org/amtrakpix/locoshots/amfleet1cafe/. Photos by Geno Dailey, used: 43306 (February 7, 2003), 43043 and 28350 (August 13, 2002), 20038 (August 12, 2002); 33 others looked at
32. "Amtrak Roster: Passenger Cars," On Track On Line, December 31, 2018, https://on-track-on-line.com/amtk-roster-cars-18dec31.shtml. Types, seats, and numbers in service
33. "Amfleet-I to Club/Dinette Conversions," On Track On Line, January 1, 2013, https://www.on-track-on-line.com/amtkrinf-clubdinette.shtml. Looked at for background
34. "Amtrak Amfleet I Roster," TrainPages, July 5, 2015, https://trainpages.blogspot.com/2015/07/amtrak-amfleet-i-roster.html. Original numbers and types
35. "Amdinette in the Penn Coach Yard, 1970s," Amtrak, https://history.amtrak.com/archives/amdinette-in-the-penn-coach-yard-1970s (dead link: "Not found")
36. Amtrak archive pages seen only as search results: https://history.amtrak.com/archives/amcafe-interior, https://history.amtrak.com/archives/interior-of-amfleet-cafe-car-no20009-1981, https://history.amtrak.com/archives/interior-of-amclub-car-no.-20118-1981, and https://history.amtrak.com/archives/amfleet-ii-lounge-car

**Added for the Metroliner: read and used**

37. "Metroliner Equipment Conversions," On Track On Line, http://www.on-track-on-line.com/amtkrinf-metrocon.shtml. Types, numbers, which were rebuilt, and what became of them
38. Christopher T. Baer, "PRR Chronology," Pennsylvania Railroad Technical and Historical Society: `PRR1979.pdf`, http://www.prrths.com/newprr_files/Hagley/PRR1979.pdf, for the rebuilding; also `PRR1970.pdf` to `PRR1977.pdf` and `PRR1980.pdf` in the same place
39. "Amtrak Photo Archive: the Metroliners," https://www.hebners.net/Amtrak/amtMETRO.html. Seats, and photos, by the names of their files: 800 (`amt800a`, `amt800b`, `prr800`), 801 (`amt801Elizabeth_NJ`), 809 (`amt809`, `Amt809TrentonNJ10-72`), 813 (`Amt813atBaltreMD9-11-80SZ`),
    815 (`amt815`, `Amt815atWilltonDE7-2-77EM`), 818 (`amt818 Elizabeth_NJ`), 819 (`Metro819`), 823 (`amt823`, `Amt823SElbethNJ8-7-80SZ`), 824 (`amt824`), 826 (`amt826`), and 828 (`amt828`). Not copied here
40. James M. Herring (The Budd Company), "Metroliner Ride Improvement Program," final report, FRA-RT-73-30, Federal Railroad Administration, February 1973, `Metroliner Ride Improvement Program Feb 1973.pdf`,
    https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/14627/Metroliner%20Ride%20Improvement%20Program%20Feb%201973.pdf
41. "Metroliner Truck Improvement Program," final report, FRA/ORD-80/74, Federal Railroad Administration (work by GSI Engineering), September 1980, `1980_METROLINER TRUCK IMPROVEMENT PROGRAM.PDF`,
    https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/16033/1980_METROLINER%20TRUCK%20IMPROVEMENT%20PROGRAM.PDF; its page in the library, https://railroads.dot.gov/elibrary/metroliner-truck-improvement-program
42. "Test Results Report, Metroliner Truck Improvement Program, In Support of Test Request RR 254, Volume I," FRA/ORD-78-31, Federal Railroad Administration, May 1978, `Test Results Report Metroliner Truck Improvement Program In Support of Test Request RR 254 Volume I May 1978.pdf`,
    https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/14656/Test%20Results%20Report%20Metroliner%20Truck%20Improvement%20Program%20In%20Support%20of%20Test%20Request%20RR%20254%20Volume%20I%20May%201978.pdf

The three reports are not included here; use the links. The site refuses automated downloads, so open them in a browser.

**For the Metroliner, looked at for background**

43. "Penn Central Post," March 1969, `post-0369.pdf`, Canada Southern Railway Historical Society, http://www.canadasouthern.com/caso/post/images/post-0369.pdf
44. "Metroliner Cab Car," Amtrak Wiki, https://amtrak.fandom.com/wiki/Metroliner_Cab_Car, and "Amtrak Metroliner," CPTDB Wiki, https://cptdb.ca/wiki/index.php/Amtrak_Metroliner

**For the Metroliner, not opened**

45. "Metroliner Truck Test," RG 125/1, "Ride Quality Analysis," July 1975, `Metroliner Truck Test RG 125 1  Ride Quality Analysis July 1975.pdf`, https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/14628/Metroliner%20Truck%20Test%20RG%20125%201%20%20Ride%20Quality%20Analysis%20July%201975.pdf (refuses automated requests)
46. "Birth of the Metroliners," *Passenger Train Journal*, 2007, `Birth of the Metroliners 2007 PTJ.pdf`, https://www.hoby.co.nz/maps/RR%20reading/pdf2/Birth%20of%20the%20Metroliners%202007%20PTJ.pdf (dead link: 404)
47. "Metroliner," http://www.coronayard.com/metroliner.html (dead link: the domain is for sale)

**For the Metroliner, seen only as search results or their summaries**

48. "Refitted Metroliners: Prototypes for Upgrading the Fleet," Transportation Research Board, https://trid.trb.org/View/34010, on what the housing is for; "PRR Budd Metroliner," https://www.deviantart.com/peytonfield6/art/PRR-BUDD-METROLINER-1131941915, for the height;
    https://loco-info.com/view.aspx?id=12211; and Bruce Goldberg's history of the Metroliners, cited by [2]
49. Models: "Walthers Metroliners pics," https://acmodels.boards.net/thread/128/walthers-metroliners-pics?page=3; "Updating Welz Metroliners," https://ogrforum.com/topic/updating-welz-metroliners; "MTH older Amfleet set," https://ogrforum.com/topic/mth-older-amfleet-set;
    "The Various Types Of Metroliners," https://forum.trains.com/t/the-various-types-of-metroliners/242045; "Compared to 1950s Budd fluted-design coaches, how much less, if any, did Metroliner coaches weigh?" https://forum.trains.com/t/compared-to-1950s-budd-fluted-design-coaches-how-much-less-if-any-did-metroliner-coaches-weigh/167884; and a review,
    "Walthers HO Metroliner electric passenger train," https://trains.com/?p=38846

**Software:** OpenSCAD 2021.01, Blender 5.3.1, PrusaSlicer, Bambu Studio 2.9.2, Python with NumPy, SciPy, and pycairo.

### Photos on Wikimedia Commons
https://commons.wikimedia.org/wiki/Category:Amfleet_I_coaches and https://commons.wikimedia.org/wiki/Category:Amfleet_II_coaches. Those of the Metroliner, from P41 on, are mostly in https://commons.wikimedia.org/wiki/Category:Metroliner_(train). Used to measure or to look; not copied here.

| | File | By | License |
|---|---|---|---|
| P1 | `Phase VII Amfleet I car on Amtrak Vermonter November 2025.jpg`, 82611 | 4300streetcar | CC BY 4.0 |
| P2 | `Amtrak Phase VII Amfleet II.jpg`, 25003, April 2025 | Wheresmything | CC BY-SA 4.0 |
| P3 | `AMTK 25067.jpg`, April 2025 | Wheresmything | CC BY-SA 4.0 |
| P4 | `Amtrak 25043.jpg`, December 2012 | Ken | CC BY 2.0 |
| P5 | `P3100026 Amtrak Amfleet II 25100.jpg`, March 2006 | Lexcie | CC BY-SA 3.0 |
| P6 | `A comparison of Amfleet I and II.jpg`, models of 82500 and 25120 | にび三郎 | CC BY-SA 4.0 |
| P7 | `Amfleet cars in Harrisburg.jpg`, April 2002 | LHOON | CC BY-SA 2.0 |
| P8 | `Amtrak NortheastDirect train at Wilmington, 1990s.jpg` | Hikki Nagasaki | public domain |
| P9 | `Acela Regional in Boston South Station.jpg`, March 2002 | Peter Van den Bossche | CC BY-SA 2.0 |
| P10 | `Hhp8 661.jpg`, July 2002 | Chao-Hwa Chen | public domain |
| P11 | `Amfleet postcard, circa 1975.jpg` | Amtrak | public domain |
| P12 | `Ann Arbor AMTK Jun 1976 6-13.jpg` | Lawrence and David Barera | CC BY-SA 2.0 |
| P13 | `Amtrak Wolverine in Porter, October 1976.jpg` | Tim_kd5urs | CC BY-SA 2.0 |
| P14 | `Amtrak 957 leading a northbound train through Bowie, December 1980.jpg` | Roger Puta | public domain |
| P15 | `Amfleet I coach interior August 2025 1.jpg` and `... 2.jpg` | 4300streetcar | CC BY 4.0 |
| P16 | `Amfleet 1 interior.jpg`, November 2025 | Traininteriorguy | CC BY 4.0 |
| P17 | `Amfleet Interior 2019.jpg` | Rainclaw7 | CC BY-SA 4.0 |
| P18 | `Aisle view of interior of Amtrak Amfleet II, December 2, 2023.jpg` | D. Benjamin Miller | CC0 |
| P19 | `Amtrak Amfleet II (close-up) at Plattsburgh station, December 2, 2023.jpg`, 25085 | D. Benjamin Miller | CC0 |
| P20 | `Amtrak Amfleet I coach restroom June 2026.jpg` | 4300streetcar | CC BY 4.0 |
| P21 | `Amtrak Amfleet I coach accessible restroom June 2026.jpg` | 4300streetcar | CC BY 4.0 |
| P22 | `Amtrak Amfleet I Phase VII business class car at New Haven June 2026.jpg` | 4300streetcar | CC BY 4.0 |
| P23 | `Amtrak Amfleet I business class car in Phase VII livery at Boston South Station June 2026 1.jpg` and `... 2.jpg` | 4300streetcar | CC BY 4.0 |
| P24 | `Amtrak Phase 7 Amfleet Business Class Car.jpg`, 81545, and `Amtrak Phase 7 Amfleet Cafe Car.jpg`, 43377, August 2025 | Fan Railer | CC BY-SA 4.0 |
| P25 | `Amtrak Amfleet coach disk brakes and wheels.jpg`, March 2011 | Christopher Ziemnowicz | public domain |
| P26 | `Amtrak 943 with a Metroliner at Seabrook, MD, November 12, 1987.jpg` | Roger Puta | public domain |
| P27 | `Amfleet coachclass car exterior.jpg`, May 2009 | Ben Schumin | CC BY-SA 3.0 |
| P28 | `Amfleet 1.jpg`, March 2006 | 7Train | CC BY-SA 3.0 |
| P29 | `Amfleet I Cafe Car, labeled for Northeast Regional service..jpg`, 43391, March 2013 | Ryancasey93 | CC BY-SA 4.0 |
| P30 | `Amtrak Amfleet cafe car in Phase VII paint at New Haven June 2026.jpg`, 43384 | 4300streetcar | CC BY 4.0 |
| P31 | `Amfleet Cafe Car 43351 in Ashland, VA-1.jpg` and `...-2.jpg`, November 2021 | DanTD | CC BY-SA 4.0 |
| P32 | `Amfleet cafe car on Northeast Regional at Penn Station, July 2011.jpg`, 43379 | Billy Hathorn | CC BY-SA 3.0 |
| P33 | `Amfleet dining car (50978973883).png`, May 2009 | Ben Schumin | CC BY-SA 2.0 |
| P34 | `Amfleet lounge seating.jpg`, May 2009 | Ben Schumin | CC BY-SA 3.0 |
| P35 | `Amfleet business cafe coach -01- (50986321962).png` and `... -02- (50987296561).png`, 2011 | Ben Schumin | CC BY-SA 2.0 |
| P36 | `Cafe Care on Amtrak Cardinal - June 2022 - Sarah Stierch.jpg` | Missvain | CC BY 4.0 |
| P37 | `The cafe car aboard Amtrak's Vermonter train.jpg`, `... - 2.jpg`, and `... - 3.jpg`, May 2024 | Harrison Keely | CC BY 4.0 |
| P38 | `Amtrak snack car.jpg`, November 2007 | NHRHS2010 | CC BY-SA 3.0 |
| P39 | `Amfleet galley.jpg`, January 2007 | Svetlana Miljkovic | public domain |
| P40 | `Amtrak Cafe & Dining Cars @ DeLand SunRail Station.jpg`, November 2024 | DanTD | CC BY 4.0 |
| P41 | `Metroliner at Jenkinstown 1968 postcard.jpg`, 817, March 1968 | unknown | public domain |
| P42 | `Metroliner1968.jpg`, 826, about 1968 | Lthomson1 | public domain |
| P43 | `Southbound Amtrak Metroliner with cab car 880 at Bowie, December 1980.jpg` | Roger Puta | public domain |
| P44 | `Southbound Amtrak Metroliner with cab car 856 at Bowie station, December 1980.jpg` | Roger Puta | public domain |
| P45 | National Archives 556656, 556657 (cab), 556667, 556671, and 556676 (snack bar), April 1974. Files ending in `NARA - 556656.jpg` and so on | Jim Pickerell | public domain |
| P46 | `PC 803 Metroliner Test Train (note full length coaches) at Harman, MD on June 28, 1969 (21878348604).jpg` | railfan 44 | public domain |
| P47 | `Penn Central Metroliner 851 at Glenn Dale, Maryland on March 23, 1969.jpg` | Roger Puta | public domain |
| P48 | `Penn Central Train 2000, The Metroliner Inaugural Run waiting to depart Washington Union Station on January 16, 1969 (23603026310).jpg`, 880 | Roger Puta | public domain |
| P49 | `Penn Central Train 2000, The Metroliner on the Inaugural Run of Metroliners passing Ivy City Terminal, Washington DC on January 16, 1969 (23271943613).jpg`, 854 | Roger Puta | public domain |
| P50 | `Metroliner (24291720919).jpg`, January 1969 | Roger Puta | public domain |
| P51 | `Amtrak Metroliner at MP 82 on the Amtrak Baltimore Division, about 2 miles south of Gunpow in December 1980 (33987007675).jpg`, 857 | Marty Bernard | public domain |
| P52 | `Amtrak Metroliner 882 near Seabrook, MD in December 1980 (33857239831).jpg`, and a photo of 888, `AMTK Metroliner 888... (35367073764).jpg` | Marty Bernard | public domain |
| P53 | `Metroliner train near Seabrook, Maryland, December 1980.jpg`, 881 | Roger Puta | public domain |
| P54 | `Metroliner train at Wilmington, August 19, 1977.jpg`, 883; `Amtrak Metroliners and E60 at Wilmington, August 1977.jpg`, 868; `Metroliner passing Edgemoor Yard, January 15, 1977.jpg` | WES | CC BY 2.0 |
| P55 | `Amtrak 860 at the Railroad Museum of Pennsylvania, September 2006.jpg` | David Wilson | CC BY 2.0 |
| P56 | `RR Snack Bar Coach Unidentified.JPG`, 860 in 2015 | Derek Ramsey | CC BY-SA 4.0 |
| P57 | `0383 Strasburg - Railroad Museum of Pennsylvania - Flickr - KlausNahr.jpg`, December 2010 | Klaus Nahr | CC BY-SA 2.0 |
| P58 | `Amtrak 9800.jpg`, 2013, and `Amtrak 9800 conference car at Washington Union Station, March 2019.jpg` | Ken; Charles Fulton | CC BY 2.0 |
| P59 | `Keystone Service train at Downingtown station, September 20, 1985.jpg` | Hikki Nagasaki | public domain |
