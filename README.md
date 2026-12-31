# Amtrak Amfleet I and II coaches and cafe car, HO scale (1:87.1)

![An Amfleet II coach and an Amfleet I behind it, in Phase VII paint with decals](docs/train.jpg)

`amfleet.scad` is the parametric source. There are three cars:

| | Short-distance coach: Amfleet I (1975-77) | Cafe car: Amfleet I | Long-distance coach: Amfleet II (1980-83) |
|---|---|---|---|
| Vestibules | one at each end | one at each end | one, at the restroom end |
| Windows on each side | 4 and 5, 18 in high | 3 and 4, none at the snack bar | 4 and 5, 22 in high |
| Seats | 84 | 56, in 14 booths with tables | 59 |
| Also inside | two restrooms | snack bar, restroom, storage | two restrooms, luggage shelves, closets |

![Amfleet I cafe car in Phase VI paint](docs/cafe.jpg)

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
| `shell_short`, `shell_cafe`, or `shell_long` | 1 | body with its ceiling and luggage racks built in, open windows | 295 long; 232 x 232 on the bed |
| `chassis_short`, `chassis_cafe`, or `chassis_long` | 1 | floor, underfloor equipment, step wells, truck bolsters | 229 x 229 on the bed |
| `interior_short_front` | 1 | Amfleet I coach: front half of the interior, with two restrooms | 140 x 29 |
| `interior_short_rear` | 1 | Amfleet I coach: rear half | 145 x 29 |
| `interior_cafe_front` | 1 | cafe car: front part, with restroom, storage, 6 booths, and the snack bar | 163 x 29 |
| `interior_cafe_rear` | 1 | cafe car: rear part, with 8 booths | 122 x 29 |
| `interior_long_front` | 1 | Amfleet II: front half, with two restrooms and luggage shelves | 134 x 29 |
| `interior_long_rear` | 1 | Amfleet II: rear half | 150 x 29 |
| `truck` | 2 | Budd Pioneer III truck in one piece | 37 x 14 |
| `wheels` | 2 | 4 wheels and 2 solid axles, to glue up into 2 wheelsets | |
| `wheels_hollow` | 2 | instead of `wheels`: 4 wheels and 2 hollow axles, to screw together | |
| `truck_metal` | 2 | instead of `truck`: smaller bearings, for bought metal wheelsets | 37 x 14 |
| `wheels_metal` | 2 | instead of `wheels`: not wheels, but sleeves to put bought wheelsets in the regular `truck` | |
| `assembled_short`, `assembled_cafe`, `assembled_long` | - | a whole car fused into one solid, to look at and share | 295 long |

Trucks and wheels are the same for all cars. A shell fits only the chassis and interior with the same word in their names.

Also needed per car: 6 screws M2 x 6 with 5 mm pan heads (4 for the shell, 2 for the trucks), 8 more for `wheels_hollow` (all self-tapping), glue for the interior and for
the solid `wheels`, body-mount knuckle couplers (Kadee type) with M2 screws, and clear sheet for the windows.

![Exploded view of the Amfleet II: shell, the two halves of the interior, chassis, and trucks](docs/exploded.jpg)

The pictures are computer renderings of the STLs, painted, with the decals on and clear sheet in the windows. Couplers are not shown.

## Printing
**Print everything with the 0.4 mm nozzle.** The 0.12 and 0.16 mm in the table are layer heights, from Bambu Studio's profiles for that nozzle.

### The quick way: one plate per car
`plates/Amfleet_plates.3mf` is a Bambu Studio project with everything placed and set up, one plate for each car: the shell, the chassis, both parts of the interior, two `truck`, and two sets of `wheels_hollow`.
You add screws, couplers, and glazing.

| Plate | Time | Plastic |
|---|---|---|
| 1, Amfleet I coach | 9.0 h | 133 g |
| 2, Amfleet I cafe car | 8.8 h | 141 g |
| 3, Amfleet II coach | 8.8 h | 132 g |

![First layer of the cafe car's plate, from the sliced file](docs/plate.png)

1. Open it with Bambu Studio 2.9.2 or later, as a project, not "import geometry only." Do not use auto-arrange or auto-orient: the long parts only just fit, at 37 degrees.
2. Check the plate type. It is set to **Smooth PEI Plate / High Temp Plate** with the bed at 65 °C, for a Garolite (G10) plate; let it warm up for 10 minutes. For another plate, choose it from the list,
   and for smooth PEI itself put the bed back to 55 °C.
3. Slice, look at the preview, and print.

- **These files slice without warnings but have not been printed yet.** One failed part can spoil the whole plate, so print a truck and a set of wheels by themselves first.
- **Brims are cut off at the edge of the bed** at the ends of the shell and the chassis. That is fine.
- **The chassis lies over the printer's purge lines** at the front right. That is fine too: it is the top of the floor, which the interior covers.
- Set in it, for the 0.4 mm nozzle: "0.12mm Fine" and Arachne walls for everything, 3 walls for the shell; outer brims for the chassis, interior, and axles, outer and inner for the shell.
- **Supports: a single line down the middle of the shell's ceiling,** 6 mm wide, and a little under its four screw blocks and under the step wells of the chassis. The type is "tree (manual)," which supports only what
  is marked. The marks are the part "where to support" inside the shell and the chassis, a support enforcer. Do not change the type to "tree (auto)": it adds supports to most of the shell, for about 1.4 h and 10 g more.
- `python3 plates/make_plates.py` rebuilds the project from the STLs. It needs NumPy, and stops if parts come too close to each other or to the edge.

### Part by part
Times and weights are estimates from slicing these files in Bambu Studio 2.9.2 for the X1C, Bambu PLA Basic, textured plate.
Print every part the way its STL lies. The long ones lie diagonally on purpose: do not let auto-arrange turn them.

**Recommended with a Garolite (G10) build plate,** as for the M3:
- Bed at 65 °C for PLA, with a 10-minute warm-up before the print starts.
- A 5 mm brim on all the big pieces: "Outer brim only" for the chassis and interior halves, "Outer and inner brim" for the shell.
  With it the shell and the chassis still fit the 256 mm bed, with 6 mm or more to spare.

| Part | Profile (0.4 mm nozzle) | Supports | Time | Plastic |
|---|---|---|---|---|
| `shell_...`, each | 0.12mm Fine, 3 walls, Arachne, 5 mm outer and inner brim | Tree (manual): a line down the middle, see below | 4.8 h | 70 g |
| `chassis_...`, each | 0.16mm Optimal, 5 mm outer brim | Tree (auto), on build plate only | 1.3 h | 34 g |
| `interior_short_...`, each half | 0.12mm Fine, Arachne, 5 mm outer brim | none | 1.3 h | 14-15 g |
| `interior_long_...`, each half | 0.12mm Fine, Arachne, 5 mm outer brim | none | 1.1-1.4 h | 12-16 g |
| `interior_cafe_front`, `interior_cafe_rear` | 0.12mm Fine, Arachne, 5 mm outer brim | none | 1.4 h, 1.1 h | 22 g, 15 g |
| `truck`, `truck_metal`, each | 0.12mm Fine | none | 16 min | 1.8 g |
| `wheels`, each | 0.12mm Fine, 5 mm outer brim for the two axles | none | 20 min | 1.8 g |
| `wheels_hollow`, each | 0.12mm Fine, 5 mm outer brim for the two axles | none | 16 min | 1.6 g |
| `wheels_metal`, each | 0.12mm Fine, Arachne, 5 mm outer brim | none | 14 min | 0.7 g |
| `assembled_...`, each | 0.16mm Optimal; turn it 45 degrees | Tree (auto), build plate only **off**, "Support critical regions only" | 7.9-8.1 h | 140-147 g |

One car, all printed this way, is about 10 hours and 140 to 150 g.

- **The shell needs one line of supports down the middle of its ceiling,** and a little under the four screw blocks at the ends. Scrape those flat, because the chassis seats there. To print a shell by itself, open the
  project in `plates/`, where the line is set up, and delete everything else from its plate. The rest of the ceiling holds itself up: the sides rise at 30 degrees, and the flat middle bridges 7 to 10 mm to the line.
  With no supports at all it would bridge 21 to 25 mm. The luggage racks need none.
- **The chassis needs only a few,** at its corners, under the ledges of the step wells. Any marks they leave do not show.
- **Shells and interiors from before this change** (the commit "Add build plates") had another ceiling, which needed far more support. The new interiors fit the old shells, but the old interiors do not fit the new shells.
  The Amfleet II's interiors from before the commit "Fix the leg rests" should not be printed: the leg rests started in midair.
- If the axles fall out of the trucks, raise `clip_grip` in `amfleet.scad` by 0.04 at a time; if they are hard to push in, lower it. It does not change how freely they turn.
- `assembled` cannot be taken apart, its wheels do not turn, and supports inside it stay there.

## Putting it together
The front is the restroom end. On the coaches it has the group of **four** windows, and the other group has five. On the cafe car it has the group of **three**, and the other has four.

1. **Wheels.** Screw or glue the printed wheelsets together, or choose bought ones: see "Wheels."
2. **Trucks.** Press each wheelset into the truck from below: the axle snaps into the bearings and turns there.
3. Glue the two halves of the interior onto the chassis, front half at the front. On the Amfleet II that is the end of the chassis with the step wells.
   On the Amfleet I both ends have them. On its coach, the two small boxes with three sockets each are toward the rear; on the cafe car, the long air tank is toward the front. See `docs/chassis_labels.pdf`.
   Trim the brim off the cut edges first. Keep glue out of the screw holes.
4. Lower the shell over both. Screw it on from below through the four holes near the ends, M2 x 6.
5. Screw the trucks on, M2 x 6, just loose enough to turn. The round plate on the truck goes into the socket under the bolster.
   Do not use longer screws: they hit the end of the hole, or come up through the floor.
6. Couplers go on the flat pads at each end.

The steps below the doors belong to the chassis, not to the shell, so that the shell can stand level on the bed. Paint them silver, like the shell; the seam is at the bottom edge of the side.

![End of an Amfleet I: diaphragm, marker lights, door, and step well](docs/end.jpg)

## Interior
![Interiors, from the back: Amfleet I coach, Amfleet II coach, cafe car](docs/interior.jpg)

![Amfleet I coach with a wall taken away](docs/cutaway.jpg)

![The snack bar of the cafe car, with a wall taken away](docs/snackbar.jpg)

- **Halves:** each interior is cut across the floor, so each part fits the bed without being turned. The coaches are cut between two rows of seats, the cafe car just before the rear wall of the snack bar.
- **Restrooms:** two at the front of the coaches, one on each side of the aisle. The cafe car has one, on the left, across from the storage room.
- **Cafe car:** the type Amtrak calls a Full Dinette, 43344 to 43397. One booth at each window, and the snack bar in the middle on the right side, with the way past it on the left.
- Coach seats are two and two, 39 in apart on the Amfleet I and 50 in on the Amfleet II. One of the Amfleet II's 59 is the single accessible seat.
- **Seat counts are published.** The rows and rooms of the Amfleet II and the snack bar follow floor plans. The Amfleet I coach is the 84-seat version, and only a plan of the later one with larger restrooms was found, so its rows are
  spaced to fit. See [RESEARCH.md](RESEARCH.md).

## Chassis
The equipment follows photos of 82611 (right side) and 25003 and 21020 (left side). The Amfleet II has a large tank on the left that the Amfleet I does not, and no step wells at the rear.
The right side of the Amfleet II is assumed to match the Amfleet I's.
The cafe car follows 43391 (left side) and 43377 (right side): a second compressor on the left, two louvered boxes on the right, and the air tank nearer the restroom end.

`docs/chassis_labels.pdf` names every part of all three chassis and the truck, and shows how certain each name is and where the part was measured.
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
![Every scheme: Amfleet I coaches at the left, cafe cars in the middle, Amfleet II coaches at the right](docs/liveries.jpg)

One PDF per scheme, everything for one car with spares, at full size. Print at 100%; the rulers must measure 100 mm.

| Scheme | When | Amfleet I | Cafe car | Amfleet II |
|---|---|---|---|---|
| Phase I | as delivered, 1975 | [21000](decals/Amfleet_I_phase_I_21000.pdf) | - | - |
| Phase II | about 1976 to 1980 | [21020](decals/Amfleet_I_phase_II_21020.pdf) | - | - |
| Phase III | 1976 to the 1990s | [21267](decals/Amfleet_I_phase_III_21267.pdf) | [43306](decals/Amfleet_I_cafe_phase_III_43306.pdf) | [25001](decals/Amfleet_II_phase_III_25001.pdf), as delivered |
| Phase IV | from 1993; Amfleet I also NortheastDirect | [21160](decals/Amfleet_I_phase_IV_21160.pdf) | [43043](decals/Amfleet_I_cafe_phase_IV_43043.pdf) | [25043](decals/Amfleet_II_phase_IV_25043.pdf) |
| Phase V, Acela Regional | 2000 to about 2003 | [82513](decals/Amfleet_I_phase_V_82513.pdf) | [28350](decals/Amfleet_I_cafe_phase_V_28350.pdf) | - |
| Phase VI, or IVb | from 2002 | [82500](decals/Amfleet_I_phase_VI_82500.pdf) | [43391](decals/Amfleet_I_cafe_phase_VI_43391.pdf) | [25067](decals/Amfleet_II_phase_VI_25067.pdf) |
| Phase VII | from late 2024 | [82611](decals/Amfleet_I_phase_VII_82611.pdf) | [43377](decals/Amfleet_I_cafe_phase_VII_43377.pdf) | [25003](decals/Amfleet_II_phase_VII_25003.pdf) |

| Page | Print on | What is on it |
|---|---|---|
| 1 | clear waterslide film | car numbers for the number boards, FOOD SERVICE CAR, and other dark lettering |
| 2 | white waterslide film | the bands along the windows with their lettering, door posts, sill stripes |
| 3 | paper | where each one goes, on both sides |
| 4 | paper | paint colors, printing, order of work, and what each scheme is copied from |

For another car: `python3 decals/decals.py short 4 21185` (short, cafe, or long; phase 1 to 7; number). It needs pycairo. Home printers cannot print white, hence the two films.
The best documented are Phase VI on the Amfleet II and Phase VII. The weakest are the arrow of Phase I, the NortheastDirect lettering, and the middle of the Phase V band: page 4 of each says why.
There is no Phase I or II sheet for the cafe car, because no photo of its lettering then was found. Business class and lounge cars had other colors or words and are not included.

## Rebuilding

    python3 tools/build.py                  # all STLs and all checks, 2 to 3 minutes on 24 cores
    python3 tools/build.py shell_short      # one part
    python3 tools/build.py --checks         # only the fit checks

It needs OpenSCAD, NumPy, and SciPy. It checks:
- **Meshes:** every file is read back and must be closed, with no open or non-manifold edges and the right number of solids. PrusaSlicer gives
  a second opinion if it is installed. Parts must fit the bed, and the assembled cars must have the published size.
- **Fit, for all three cars:** shell, chassis, and interior do not touch when assembled, nor on the way in. Trucks swing 12 degrees each way with printed (glued, and
  screwed with the heads in place) and bought wheels. Axles turn freely in the trucks and fit the recesses in the wheels. Screws with 5 mm heads reach their seats.
- **Interior halves:** together they are exactly the whole tray.
- **Controls:** eight cases that must collide, to show that the checks can fail.

`python3 docs/pictures.py` redraws the pictures in this file from the STLs and the decals. It needs Blender, OpenSCAD, and pycairo, and for the family photo also the
[M3](https://github.com/jsoltren/lirr_mnr_m3) and [R46](https://github.com/jsoltren/nyc_subway_r46) projects in `../lirr_m3` and `../r46`, or the folders `$M3` and `$R46`.
It takes about 7 minutes and renders on the CPU unless you add `--gpu`; `--draft` takes about 1 minute.

## Accuracy
See [RESEARCH.md](RESEARCH.md) for all sources and how sure each thing is.
- Length, width, height, floor, truck centers, wheelbase, wheels, and window sizes are published figures.
- Window and door positions, the shape of the body, the smooth band, roof intakes, and underfloor equipment were measured in photos of 82611 and 25003, and on the cafe car 43391 and 43377, with a camera fit that is off by
  2 or 3 pixels on average. That is an inch or two on the car, half a millimeter here.
- **The restroom end** is confirmed by floor plans that show the windows.
- **The snack bar** follows a floor plan of a lounge car, which is much the same, and photos taken inside cafe cars.
- **Trucks** follow the exploded view and tables of the Pioneer III in DOT/FRA/ORD-96/01 ([included here](docs/DOT-FRA-ORD-96-01-Design%20Data%20on%20Suspension%20Systems%20of%20Selected%20Rail%20Passenger%20Cars.pdf), 7 MB; section A1.1, PDF pages 81 to 93). The bolster with its springs and anchor
  rods is part of the chassis, because on the real car too it stays square to the body while the frame turns under it.
- Corrugations are fewer and coarser than the real ones, most of all on the roof, so that a 0.4 mm nozzle can print them.
- Seats are solid underneath. Luggage racks rise at 45 degrees, to print without supports.
- **The ceiling** is simplified to print with little support: flat in the middle, with straight sloping sides where the real one has coves. The joints between its panels are fine lines. The two light strips along the car are left
  out; paint them, 7.3 to 8.3 mm from the center line, or more easily along the crease where the slope begins, at 10.5 mm.
- Left out: tread brakes, hoses and cables at the ends, grab irons, and coupler details.

## License
- **Models and documents** (`stl/`, `docs/`, the PDFs, README, and RESEARCH): CC BY 4.0, see `LICENSE`.
- **Exception:** the report DOT/FRA/ORD-96/01 in `docs/` is a publication of the US Department of Transportation, released to the public. It is not ours to license.
- **Code** (`amfleet.scad` and the Python scripts): MIT, see `LICENSE-CODE`.
- **Not covered:** Amtrak's name, logos, and service names are trademarks of the National Railroad Passenger Corporation. The decals are for your own models. This project is not connected
  with or endorsed by Amtrak.
