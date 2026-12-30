# Amtrak Amfleet I and II coaches, HO scale (1:87.1)

![An Amfleet II coach and an Amfleet I behind it, in Phase VII paint with decals](docs/train.jpg)

`amfleet.scad` is the parametric source. There are two cars, each with or without restrooms:

| | Short distance: Amfleet I (1975-77) | Long distance: Amfleet II (1980-83) |
|---|---|---|
| Vestibules | one at each end | one, at the restroom end |
| Windows | 18 in high | 22 in high |
| With restrooms | 84 seats | 59 seats, dressing room, closets |
| Without restrooms | 88 seats | 68 seats |

The cars with restrooms are the real ones. **The ones without are made up:** every Amfleet coach found has two restrooms at one end.

Made for a Bambu X1C in PLA, with the standard **0.4 mm nozzle for every part**. **Nothing here has been test-printed yet.** It passes the software checks under "Rebuilding," and the
screws, axle clips, and wheels are based on those of the M3 below. Print one truck and one set of wheels first.

## Family photo
![NYC Subway R46, LIRR M3, and Amfleet I on three tracks](docs/family.jpg)

Three stainless steel cars of the Northeast, all in HO and all made the same way, as they looked around 2001. From the left:
- [**NYC Subway R46**](https://github.com/jsoltren/nyc_subway_r46)
- [**Long Island Rail Road and Metro-North M3**](https://github.com/jsoltren/lirr_mnr_m3). "The M3" below means that project.
- **Amfleet I**, this one, in Acela Regional paint

Neither of the others is needed to build this one.

## Parts

| File in `stl/` | Qty per car | What it is | Size (mm) |
|---|---|---|---|
| `shell_short` or `shell_long` | 1 | body with its ceiling and luggage racks built in, open windows | 295 long; 232 x 232 on the bed |
| `chassis_short` or `chassis_long` | 1 | floor, underfloor equipment, step wells, truck bolsters | 229 x 229 on the bed |
| `interior_short_front_restroom` | 1 | Amfleet I: front half of the interior, with two restrooms | 140 x 29 |
| `interior_short_front_plain` | 1 | the same half without restrooms, instead of the one above | 140 x 29 |
| `interior_short_rear` | 1 | Amfleet I: rear half, the same with either front | 145 x 29 |
| `interior_long_front_restroom` | 1 | Amfleet II: front half, with two restrooms, dressing room, and closet | 129 x 29 |
| `interior_long_front_plain` | 1 | the same half without them, instead of the one above | 129 x 29 |
| `interior_long_rear` | 1 | Amfleet II: rear half, the same with either front | 156 x 29 |
| `truck` | 2 | Budd Pioneer III truck in one piece | 37 x 14 |
| `wheels` | 2 | 4 wheels and 2 solid axles, to glue up into 2 wheelsets | |
| `wheels_hollow` | 2 | instead of `wheels`: 4 wheels and 2 hollow axles, to screw together | |
| `truck_metal` | 2 | instead of `truck`: smaller bearings, for bought metal wheelsets | 37 x 14 |
| `wheels_metal` | 2 | instead of `wheels`: not wheels, but sleeves to put bought wheelsets in the regular `truck` | |
| `assembled_short`, `assembled_long` | - | a whole car with restrooms fused into one solid, to look at and share | 295 long |

Trucks and wheels are the same for both cars.

Also needed per car: 6 screws M2 x 6 with 5 mm pan heads (4 for the shell, 2 for the trucks), 8 more for `wheels_hollow` (all self-tapping), glue for the interior and for
the solid `wheels`, body-mount knuckle couplers (Kadee type) with M2 screws, and clear sheet for the windows.

![Exploded view of the Amfleet II: shell, the two halves of the interior, chassis, and trucks](docs/exploded.jpg)

The pictures are computer renderings of the STLs, painted, with the decals on and clear sheet in the windows. Couplers are not shown.

## Printing
**Print everything with the 0.4 mm nozzle.** The 0.12 and 0.16 mm in the table are layer heights, from Bambu Studio's profiles for that nozzle.

Times and weights are estimates from slicing these files in Bambu Studio 2.9.2 for the X1C, Bambu PLA Basic, textured plate.
Print every part the way its STL lies. The long ones lie diagonally on purpose: do not let auto-arrange turn them.

**Recommended with a Garolite (G10) build plate,** as for the M3:
- Bed at 65 °C for PLA, with a 10-minute warm-up before the print starts.
- A 5 mm brim on all the big pieces: "Outer brim only" for the chassis and interior halves, "Outer and inner brim" for the shell.
  With it the shell and the chassis still fit the 256 mm bed, with 6 mm or more to spare.

| Part | Profile (0.4 mm nozzle) | Supports | Time | Plastic |
|---|---|---|---|---|
| `shell_short`, `shell_long`, each | 0.12mm Fine, 3 walls, Arachne, 5 mm outer and inner brim | Tree (auto), on build plate only | 6.8 h | 83 g |
| `chassis_short`, `chassis_long`, each | 0.16mm Optimal, 5 mm outer brim | Tree (auto), on build plate only | 1.3 h | 34 g |
| `interior_short_...`, each half | 0.12mm Fine, Arachne, 5 mm outer brim | none | 1.3 h | 14-15 g |
| `interior_long_...`, each half | 0.12mm Fine, Arachne, 5 mm outer brim | none | 1.0-1.4 h | 11-17 g |
| `truck`, `truck_metal`, each | 0.12mm Fine | none | 16 min | 1.8 g |
| `wheels`, each | 0.12mm Fine, 5 mm outer brim for the two axles | none | 20 min | 1.8 g |
| `wheels_hollow`, each | 0.12mm Fine, 5 mm outer brim for the two axles | none | 16 min | 1.6 g |
| `wheels_metal`, each | 0.12mm Fine, Arachne, 5 mm outer brim | none | 14 min | 0.7 g |
| `assembled_short`, `assembled_long`, each | 0.16mm Optimal; turn it 45 degrees | Tree (auto), build plate only **off**, "Support critical regions only" | 9.7 h | 153-156 g |

One car, all printed, is about 12 hours and 155 g.

- **The shell needs supports down the middle.** The middle of its ceiling hangs lower than the sides, so it starts in midair. Supports also go under the four
  screw blocks at the ends. Scrape those flat, because the chassis seats there. The luggage racks need none.
- **The chassis needs only a few, about 0.1 g,** at its corners, under the ledges of the step wells. Any marks they leave do not show.
- If the axles fall out of the trucks, raise `clip_grip` in `amfleet.scad` by 0.04 at a time; if they are hard to push in, lower it. It does not change how freely they turn.
- `assembled` cannot be taken apart, its wheels do not turn, and supports inside it stay there.

## Putting it together
The front is the restroom end: the end with a group of **four** windows. The other group has five.

1. **Wheels.** Screw or glue the printed wheelsets together, or choose bought ones: see "Wheels."
2. **Trucks.** Press each wheelset into the truck from below: the axle snaps into the bearings and turns there.
3. Glue the two halves of the interior onto the chassis, front half at the front. On the Amfleet II that is the end of the chassis with the step wells.
   On the Amfleet I both ends have them: the two small boxes with three sockets each are toward the rear. See `docs/chassis_labels.pdf`.
   Trim the brim off the cut edges first. Keep glue out of the screw holes.
4. Lower the shell over both. Screw it on from below through the four holes near the ends, M2 x 6.
5. Screw the trucks on, M2 x 6, just loose enough to turn. The round plate on the truck goes into the socket under the bolster.
   Do not use longer screws: they hit the end of the hole, or come up through the floor.
6. Couplers go on the flat pads at each end.

The steps below the doors belong to the chassis, not to the shell, so that the shell can stand level on the bed. Paint them silver, like the shell; the seam is at the bottom edge of the side.

![End of an Amfleet I: diaphragm, marker lights, door, and step well](docs/end.jpg)

## Interior
![Interiors: Amfleet I and II, each with and without restrooms](docs/interior.jpg)

![Amfleet I with a wall taken away](docs/cutaway.jpg)

- **Halves:** each interior is cut across the floor between two rows of seats, so each half fits the bed without being turned. Only the front half depends on the restrooms.
- **Restrooms:** two at the front, one on each side of the aisle. On the Amfleet II, a dressing room and a closet follow.
- Seats are two and two, 39 in apart on the Amfleet I and 51 in on the Amfleet II. One of the Amfleet II's 59 is the single accessible seat.
- **Seat counts are published. The places of the rows, closets, and baggage racks are not:** no floor plan was found. See [RESEARCH.md](RESEARCH.md).

## Chassis
The equipment follows photos of 82611 (right side) and 25003 and 21020 (left side). The Amfleet II has a large tank on the left that the Amfleet I does not, and no step wells at the rear.
The right side of the Amfleet II is assumed to match the Amfleet I's.

`docs/chassis_labels.pdf` names every part of both chassis and the truck, and shows how certain each name is and where the part was measured.
`python3 docs/chassis_labels.py` redraws it from the STLs; it needs NumPy and pycairo.

## Wheels
![Truck with its wheels, and a wheelset that screws together, taken apart](docs/truck.jpg)

The real Pioneer III truck has its bearings inside the wheels, so there are no outside sideframes and no pinpoint cups. The axle turns in the truck between the wheels.

| File | What it is | Takes |
|---|---|---|
| `truck` | regular truck, bearings for a 3.6 mm axle | printed `wheels` or `wheels_hollow`; bought wheelsets with `wheels_metal` sleeves on |
| `truck_metal` | the same truck, bearings for a bare 3/32 in (2.38 mm) metal axle | bought metal wheelsets as they come |
| `wheels` | 4 plastic wheels and 2 solid plastic axles: glue | |
| `wheels_hollow` | 4 plastic wheels and 2 hollow plastic axles: M2 x 6 screws | |
| `wheels_metal` | 4 plastic sleeves, no wheels. They make a thin metal axle 3.6 mm thick | |

So there are three ways to do it:
1. **All printed:** `truck` + `wheels_hollow` (screws) or `wheels` (glue).
2. **Bought wheels, for running:** `truck_metal` + metal wheelsets. Nothing else to print.
3. **Bought wheels in trucks you already have:** `truck` + `wheels_metal` + metal wheelsets.

Amfleets have **36-inch wheels**, so these are 10.5 mm across the tread. The wheels of the M3 and the R46 are 33 inches: they fit the trucks, but the car would sit 0.4 mm low.

**Printed, screwed together (`wheels_hollow`).** Trim the brim off the axles, hold one against the back of a wheel and drive an M2 x 6 self-tapping pan-head screw through the wheel into
it, then do the other end. Stop as soon as it is snug. The length of the axle sets the gauge, 14.4 mm between the backs of the wheels. Check that the wheels run true, then snap the
wheelset into the truck. To adjust: `wheel_hole`, `axle_bore`, and `hub_out` for the depth of the screw head.

**Printed, glued (`wheels`).** Each wheel has a recess in its back, and each axle is a solid 3.6 mm rod. Put a drop of glue in a recess, push the axle in until it stops, and do the other
wheel. The bottoms of the recesses set the gauge. Check it, and see that the wheels run true before the glue sets. If the recess is too tight or loose, change `axle_fit`.

**Bought.** Get 4 metal HO **36-inch** wheelsets per car, RP-25 code 110. Measure the shaft between the wheels first: few makers publish it. `truck_metal` is for 3/32 in; `wheels_metal` has
two sleeves for that and two for 2.0 mm. For any other shaft: `openscad -o truck_metal.stl -D 'part="truck_metal"' -D 'metal_d=2.2' amfleet.scad`. In the software checks, pointed axle ends clear
the brackets on the chassis. No bought wheelset has been tried.

The trucks turn 12 degrees each way without touching anything. A 24-inch curve needs about 10.

## Decals and paint
![Every scheme: Amfleet I at the left, Amfleet II at the right](docs/liveries.jpg)

One PDF per scheme, everything for one car with spares, at full size. Print at 100%; the rulers must measure 100 mm.

| Scheme | When | Amfleet I | Amfleet II |
|---|---|---|---|
| Phase I | as delivered, 1975 | [21000](decals/Amfleet_I_phase_I_21000.pdf) | - |
| Phase II | about 1976 to 1980 | [21020](decals/Amfleet_I_phase_II_21020.pdf) | - |
| Phase III | 1976 to the 1990s | [21267](decals/Amfleet_I_phase_III_21267.pdf) | [25001](decals/Amfleet_II_phase_III_25001.pdf), as delivered |
| Phase IV | from 1993; Amfleet I also NortheastDirect | [21160](decals/Amfleet_I_phase_IV_21160.pdf) | [25043](decals/Amfleet_II_phase_IV_25043.pdf) |
| Phase V, Acela Regional | 2000 to about 2003 | [82513](decals/Amfleet_I_phase_V_82513.pdf) | - |
| Phase VI, or IVb | from 2002 | [82500](decals/Amfleet_I_phase_VI_82500.pdf) | [25067](decals/Amfleet_II_phase_VI_25067.pdf) |
| Phase VII | from late 2024 | [82611](decals/Amfleet_I_phase_VII_82611.pdf) | [25003](decals/Amfleet_II_phase_VII_25003.pdf) |

| Page | Print on | What is on it |
|---|---|---|
| 1 | clear waterslide film | car numbers for the number boards, and other dark lettering |
| 2 | white waterslide film | the bands along the windows with their lettering, door posts, sill stripes |
| 3 | paper | where each one goes, on both sides |
| 4 | paper | paint colors, printing, order of work, and what each scheme is copied from |

For another car: `python3 decals/decals.py short 4 21185` (short or long, phase 1 to 7, number). It needs pycairo. Home printers cannot print white, hence the two films.
The best documented are Phase VI on the Amfleet II and Phase VII. The weakest are the arrow of Phase I, the NortheastDirect lettering, and the middle of the Phase V band: page 4 of each says why.
Coaches only: business class, cafe, and lounge cars had other colors or words.

## Rebuilding

    python3 tools/build.py                  # all STLs and all checks, about 2 minutes on 24 cores
    python3 tools/build.py shell_short      # one part
    python3 tools/build.py --checks         # only the fit checks

It needs OpenSCAD, NumPy, and SciPy. It checks:
- **Meshes:** every file is read back and must be closed, with no open or non-manifold edges and the right number of solids. PrusaSlicer gives
  a second opinion if it is installed. Parts must fit the bed, and the assembled cars must have the published size.
- **Fit, for both cars and both interiors:** shell, chassis, and interior do not touch when assembled, nor on the way in. Trucks swing 12 degrees each way with printed (glued, and
  screwed with the heads in place) and bought wheels. Axles turn freely in the trucks and fit the recesses in the wheels. Screws with 5 mm heads reach their seats.
- **Interior halves:** together they are exactly the whole tray.
- **Controls:** eight cases that must collide, to show that the checks can fail.

`python3 docs/pictures.py` redraws the pictures in this file from the STLs and the decals. It needs Blender, OpenSCAD, and pycairo, and for the family photo also the
[M3](https://github.com/jsoltren/lirr_mnr_m3) and [R46](https://github.com/jsoltren/nyc_subway_r46) projects in `../lirr_m3` and `../r46`, or the folders `$M3` and `$R46`.
It takes about 5 minutes and renders on the CPU unless you add `--gpu`; `--draft` takes about 1 minute.

## Accuracy
See [RESEARCH.md](RESEARCH.md) for all sources and how sure each thing is.
- Length, width, height, floor, truck centers, wheelbase, wheels, and window sizes are published figures.
- Window and door positions, the shape of the body, the smooth band, roof intakes, and underfloor equipment were measured in photos of 82611 and 25003, with a camera fit that is off by
  about 2 pixels on average. That is an inch or two on the car, half a millimeter here.
- **Which end the restrooms are at** is inferred, from the wheelchair signs and a blank stretch of wall.
- **Trucks** follow the exploded view and tables of the Pioneer III in DOT/FRA/ORD-96/01 ([included here](docs/DOT-FRA-ORD-96-01-Design%20Data%20on%20Suspension%20Systems%20of%20Selected%20Rail%20Passenger%20Cars.pdf), 7 MB; section A1.1, PDF pages 81 to 93). The bolster with its springs and anchor
  rods is part of the chassis, because on the real car too it stays square to the body while the frame turns under it.
- Corrugations are fewer and coarser than the real ones, most of all on the roof, so that a 0.4 mm nozzle can print them.
- Seats are solid underneath. Luggage racks rise at 45 degrees, to print without supports.
- Left out: tread brakes, hoses and cables at the ends, grab irons, and coupler details.

## License
- **Models and documents** (`stl/`, `docs/`, the PDFs, README, and RESEARCH): CC BY 4.0, see `LICENSE`.
- **Exception:** the report DOT/FRA/ORD-96/01 in `docs/` is a publication of the US Department of Transportation, released to the public. It is not ours to license.
- **Code** (`amfleet.scad` and the Python scripts): MIT, see `LICENSE-CODE`.
- **Not covered:** Amtrak's name, logos, and service names are trademarks of the National Railroad Passenger Corporation. The decals are for your own models. This project is not connected
  with or endorsed by Amtrak.
