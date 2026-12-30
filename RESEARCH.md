# Amfleet research notes

Findings behind `amfleet.scad`, 2026-12-30. Heights are above top of rail (ATR); lengths are from the end wall at the restroom end, the end with the group of four windows.
Left and right are as you face that end. HO conversion: mm = inches x 25.4 / 87.1. Numbers in [brackets] are in the list of sources at the end.

Confidence: **W** published figure, **D** the DOT report on trucks [5], **M** measured from photos, **G** guess or simplification.

## Main dimensions
No dimensioned drawing or floor plan of an Amfleet was found.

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

- The width was left free as a check: it came out at 125.2", against 126" published.
- 21020 [4], seen square from the side, was fitted lengthwise only: 0.75 px rms. It has the same layout.
- The body has the same windows and trucks in both cars. Only the height of the windows, the vestibules, and what hangs under the floor differ.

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

## Which end the restrooms are at (G, likely)
The booklet [6] says one end has both. It does not say which end. The model puts them at the end with four windows because:
- On 25003 and 82611 the wheelchair sign is at that end.
- That end has the longer blank wall between the door and the first window on both types: 188" to the first window center, against 142" at the other end.
- On the Amfleet II it is the only end with a vestibule. A rider's account in a forum, seen as a search summary, has restrooms, then a water fountain, then dressing rooms.

## Interior
| Item | Used | From |
|---|---|---|
| Seats, with restrooms | 84 (I), 59 (II) | W [1] [6] |
| Seats, without | 88 (I), 68 (II) | G: rows added where the rooms were |
| Row spacing | 39" (I), 51" (II) | 39 and about 50 in forum posts [27]; these values also fill the car with the right number of rows |
| Restroom on each side of the aisle at the front | x 47-100" | G for the size; photos [P20] [P21] for what is in them |
| Dressing room and closet behind them (II) | | W [6] for the dressing room, G for the place |
| Baggage racks, closets at the rear | | G |
| Seats | 18.5" wide, solid underneath | G, by eye from [P15] to [P19] |
| Overhead racks | 11" deep, 45 degrees | simplified to print without supports |
| Ceiling | flat panel in the middle, coved sides, lights along it | by eye from [P15] to [P19] |

- **No restrooms:** no Amfleet coach without them was found, in any year. That variant is freelance.
- An FRA crash test report [22] is described in a search result as using Amfleet dimensions with rows 52" apart. The report itself could not be opened.
- The two halves of each interior meet between two rows, where only the floor crosses.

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
- Supports, times, and weights come from slicing in Bambu Studio 2.9.2, with a map of where the supports land.
- **Not checked:** a real print of anything, the grip of the axle clips, bought wheelsets, coupler height, and coupled cars on curves.

## Open questions, most useful first
1. A floor plan of either coach. It would settle the restroom end, the rows, and the closets.
2. A broadside photo of the right side of an Amfleet II, underfloor.
3. A photo of an Amfleet with the Phase I arrow, and a clear one of the lettering on a Phase III Amfleet II coach.
4. The underside.
5. Shaft sizes of 36" HO wheelsets sold today.

## Sources
Everything that was used, looked at, or tried. "Not opened" means that the link was dead, refused, or returned an error page instead of the file; it is listed all the same, with the name of the file. Links were tried on 2026-12-30.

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
