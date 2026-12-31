# Amfleet research notes

Findings behind `amfleet.scad`, 2026-12-31. Heights are above top of rail (ATR); lengths are from the end wall at the restroom end: the end with the group of four windows on the coaches, and of three on the cafe car.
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
| Ceiling of the model | simplified, see "One plate per car" | S |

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
| Raised trim and ribs | 0.45 mm wide, 0.35 mm high. Roof ribs 1.2 mm apart, coarser than real |
| Chassis clearance | 0.25 mm per side |
| Step wells | on the chassis, with the seam at the bottom of the side, so that the shell stands flat on the bed |
| Bearings | bore 0.3 mm over the 3.6 mm axle, mouth 0.32 mm under it: from the M3 |
| Wheels | 36": 10.5 mm tread. 14.4 mm between the backs |
| Screws | M2 x 6, 5 mm head |

- Checked in software: closed meshes; no contact between shell, chassis, interior, and trucks, on the way in and at 12 degrees of swing either way; eight controls that must collide do.
- Supports, times, and weights come from slicing in Bambu Studio 2.9.2.
- **Not checked:** a real print of anything, the grip of the axle clips, bought wheelsets, coupler height, and coupled cars on curves.

## One plate per car
`plates/Amfleet_plates.3mf`, written by `plates/make_plates.py`, after the M3's. Checked by slicing all three plates with Bambu Studio 2.9.2 from the command line, without slicing warnings, and measuring the G-code.
Not checked: opening the project in the program's window, and a print of it.

**The ceiling** was simplified as on the M3, so that a single line of supports is enough. Both heights stay. What changed:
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
- The step wells of the chassis stick out 1.5 mm from its floor, so they are marked for supports too: about 0.4 g. The shell has about 9 g.
- New interiors fit the old shells, but the old interiors do not fit the new shells: checked for all three cars.

**Layout.** The Amfleet's shell and chassis have square ends, where the M3's are rounded, so they need more room. The best that the two can do side by side:

| Kept at the edge of the bed | Angle | Between shell and chassis | The same, first layer |
|---|---|---|---|
| 0.5 mm | 36.8 | 8.0 mm | 10.6 mm |
| **0.75** | **36.9** | **7.0** | **9.6**, room for two 4.5 mm brims |
| 1 | 37.2 | 5.7 | 8.4 |
| 1.5, as on the M3 | 37.5 | 3.7 | 6.4 |

- The 0.75 mm is higher up, where the body and the step wells bulge. On the bed itself both stay 1.5 mm or more from the edge, like the M3.
- The X1C cannot print the front left 18 x 28 mm, and draws purge and calibration lines along the front. Everything but the chassis stays clear of them; the chassis lies on its floor, which the interior covers.
- The marks for supports are worked out from the numbers in `amfleet.scad`, so they follow if the ceiling is changed.

## Open questions, most useful first
1. A floor plan of the Amfleet I coach with 84 seats, as built.
2. A broadside photo of the right side of an Amfleet II, underfloor.
3. A photo of an Amfleet with the Phase I arrow, and a clear one of the lettering on a Phase III Amfleet II coach.
4. The underside.
5. The right side of a cafe car, underfloor, in better light, and its lettering in Phases I and II.
6. Shaft sizes of 36" HO wheelsets sold today.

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

**Software:** OpenSCAD 2021.01, Blender 5.3.1, PrusaSlicer, Bambu Studio 2.9.2, Python with NumPy, SciPy, and pycairo.

### Photos on Wikimedia Commons
https://commons.wikimedia.org/wiki/Category:Amfleet_I_coaches and https://commons.wikimedia.org/wiki/Category:Amfleet_II_coaches. Used to measure or to look; not copied here.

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
