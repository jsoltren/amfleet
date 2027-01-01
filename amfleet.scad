// Amtrak Amfleet I and Amfleet II coaches and an Amfleet I cafe car (Budd, 1975-77 and 1980-83).
// Parametric HO model for 3D printing, made for a 0.4 mm nozzle. Output is in millimeters.
//
// Prototype dimensions are in INCHES and pass through s().
// Mechanical things (walls, clearances, screws) are in real MILLIMETERS.
//
// Axes: X along the car, Y across, Z up from top of rail. X = 0 is the end wall at the restroom end: the end with the group of four
// windows. The other group has five. The body itself has that arrangement. The cafe car is the same body as the Amfleet I coach without the two
// windows in the middle, where the snack bar is: groups of three and four.
// Short distance = Amfleet I: a vestibule at both ends, windows 18 in high. Long distance = Amfleet II: one vestibule, at X = 0,
// and windows 22 in high. Trucks and wheels are the same.

/* [What to render] */
part = "assembly_short"; // [assembly_short, assembly_long, assembly_cafe, assembled_short, assembled_long, assembled_cafe, shell_short, shell_long, shell_cafe, chassis_short, chassis_long, chassis_cafe, interior_short_front, interior_short_rear, interior_long_front, interior_long_rear, interior_cafe_front, interior_cafe_rear, truck, truck_metal, wheels, wheels_hollow, wheels_metal]

/* [Printing] */
scale_ratio = 87.1;
wall   = 1.3;    // shell thickness
clr    = 0.25;   // chassis-to-shell clearance, per side
line   = 0.45;   // narrowest raised or engraved line
relief = 0.35;   // height of raised trim and corrugations
plate_angle = -45;   // the long parts lie diagonally on a 256 mm bed, clear of the front left corner

/* [Hardware] */
wheel_d     = 10.5;  // 36 in tread
journal_d   = 3.6;   // what turns in the truck: the printed axle
clip_grip   = 0.32;  // truck: how much narrower than the axle the mouth of its bearings is. More holds the axle tighter; over .4 the clips may break
axle_fit    = 0.12;  // how much wider than the axle the recess in the back of a wheel is, where it grips. Holes print small, so this is a push fit
wheel_hole  = 1.8;   // wheels_hollow: hole through each wheel. The screw cuts into it
axle_bore   = 2.0;   // wheels_hollow: bore of the axle. It prints narrower, so an M2 self-tapping screw grips
hub_out     = -0.7;  // wheels_hollow: where the screw head sits, from the face of the wheel: sunk, to clear the brackets on the chassis in curves
metal_d     = 2.38;  // shaft of a bought HO wheelset between its wheels, for truck_metal: 3/32 in. Some have 2.0 mm: measure yours.
screw_l     = 6;     // all screws are M2 x 6 with a pan head 5 mm across
screw_pilot = 1.7;   // hole that the thread cuts into
screw_clear = 2.4;   // hole that it passes through
screw_head  = 5.7;   // room for the head

/* [Hidden] */
$fn = 64;
e = 0.01;
function s(in) = in * 25.4 / scale_ratio;
function s_in(mm) = mm * scale_ratio / 25.4;
function has(a, w) = len([for (i=[0:1:len(a)-len(w)]) if ([for (j=[0:len(w)-1]) a[i+j]] == [for (c=w) c]) 1]) > 0;
long = has(part, "long");                    // Amfleet II
cafe = has(part, "cafe");                    // Amfleet I cafe car, the "Full Dinette" 43344 to 43397

hump = has(part, "rebuilt");                 // only for metroliner.scad: the rebuilt Metroliner

// ---- Prototype dimensions (inches) ----
// [W] = published, [D] = report DOT/FRA/ORD-96/01, [M] = measured from photographs, [S] = simplified for printing. See RESEARCH.md.
Lb      = 992;     // body, end wall to end wall                      [M]
L_dia   = 10;      // diaphragm frame beyond the end wall             [M]
H       = 152;     // 12' 8" over the roof                            [W]
z_floor = 51.5;    //                                                 [W]
z_sill  = 43;      // bottom of the side; the step wells below it are on the chassis   [M]
truck_c = 714;     // 59' 6"                                          [W]
wheelb  = 102;     // 8' 6"                                           [W]
trucks  = [(Lb-truck_c)/2, (Lb+truck_c)/2];                        // [M]
win_all = [188, 268, 348, 428, 530, 610, 690, 770, 850];           // window centers  [M]
win_x   = [for (x=win_all) if (!cafe || x<400 || x>560) x];        // the cafe car has no windows at the snack bar  [M]
win_w   = 65.9;                                                    // over the frame: 64 in of glass  [W][M]
win_z   = long ? [83, 107.5] : [85.4, 105];                        // over the frame: 22 or 18 in of glass  [W][M]
door_x  = 21.5;  door_w = 28;  door_t = 126;                       // vestibule doors, from the end; top  [M]
door_ends = long ? [0] : [0,1];                                    // which ends have a vestibule
band    = [80.9, 109.8];                                           // smooth painted band along the windows  [M]
ribs_lo = [for (i=[0:8]) 53.5+2.87*i];                             // corrugations below it   [M]
ribs_hi = [for (i=[0:7]) 115.6+2.9*i];                             // and above               [M]
z_ribs  = 135;                                                     // from here up, over the roof, they are 1.2 mm apart  [S]
trim_x  = [44.5, long ? Lb-4 : Lb-44.5];                           // corrugated part of the side [M]
function ends(x) = [x, Lb-x];

floor_t = 2.0;                      // chassis thickness, mm
zf      = s(z_floor);
z_cb    = zf - floor_t;             // chassis underside, mm
z_cbi   = s_in(z_cb);
z_coup  = 11.52;                    // coupler box seat, mm: Kadee-type box near NMRA height
z_piv   = 9.6;                      // truck pivot, mm: the center plate of the truck turns in a socket in the bolster
z_dip   = 7.0;                      // top of the truck frame under the bolster, mm
z_bol   = 7.8;                      // underside of the bolster, mm
bowl_d  = s(22);                    // center plate                                    [S]
recess  = .9;                       // the end walls lie this far inside the end of the shell, mm
x_in    = recess + 1.2;             // inside of the end walls, mm
x_scr   = ends(door_x);             // shell screws, along the car, inches
boss    = [5.2, 8.7, 5.0];          // shell screw blocks in the vestibules: width, inner edge from the center, height, mm
y_scr   = 11.2;                     // shell screws, mm from the center line: inside of the step wells
// Two more near the middle, so that shell and chassis cannot bow apart: [inches along the car, side]. Each is in a gap in the equipment under the floor,
// and as far as it goes in the leg room between two rows, because nothing of the interior can stand over a block
mid     = long ? [[414,-1],[517,1]] : cafe ? [[494.5,-1],[500,1]] : [[486,-1],[524,1]];
mid_boss = [4.6, 10.4, 5.0];        // their blocks, as boss
y_mid   = 12.6;                     // and how far out the screws are, mm
z_seat  = 6.8;                      // where the heads of the truck screws bear, mm
gap_sk  = .15;                      // between the shell and the step wells below it, mm

// ================= Body section =================
// Measured half widths and heights, joined by a smooth curve. The body is this section, straight through.
sect = [[54.6,28],[56.5,35.5],[59,45.6],[60.8,55.8],[61.7,62.5],[62.4,69.3],[62.9,79.4],[63,87.8],[62.6,96.2],[61.7,104.6],[60.4,113],[58.4,121.5],
        [57.05,126.5],[55.65,129.9],[54.1,133.3],[52.2,136.7],[49.6,140.1],[45.8,143.5],[39.4,146.9],[32.3,149],[18,151.1],[0,H]];
function halfw(z) = lookup(z, [for (i=[0:len(sect)-2]) [sect[i][1], sect[i][0]]]);
function unit(v) = v/norm(v);
function cr(a,b) = a[0]*b[1]-a[1]*b[0];
function ctrl(a,da,b,db) = abs(cr(da,db))<1e-4 ? (a+b)/2 : a + da*cr(b-a,db)/cr(da,db);
facet_deg = 4;                      // the curve turns by at most about this much from one facet to the next
sect_d = [for (i=[0:len(sect)-1]) i==0 ? unit(sect[1]-sect[0]) : i==len(sect)-1 ? [-1,0]
  : let(a=sect[i]-sect[i-1], b=sect[i+1]-sect[i]) unit(a*norm(b)/norm(a) + b*norm(a)/norm(b))];
sect_c = concat([for (i=[0:len(sect)-2]) let(a=sect[i], b=sect[i+1], da=sect_d[i], db=sect_d[i+1], c=ctrl(a,da,b,db), n=max(1, ceil(acos(min(1,da*db))/facet_deg)))
      for (j=[0:n-1]) let(t=j/n) a*(1-t)*(1-t)+c*2*t*(1-t)+b*t*t], [[0,H]]);
// The section moved out by g, above height zb (mm)
module sec(g=0, zb=s(z_sill)) intersection() {
  offset(delta=g) scale(s(1)) polygon(concat([[-54.6,10],[54.6,10]], sect_c, [for (i=[len(sect_c)-2:-1:0]) [-sect_c[i][0],sect_c[i][1]]]));
  translate([-50,zb]) square([100,100]);
}
module along_mm(x) translate([x[0],0,0]) rotate([90,0,90]) linear_extrude(x[1]-x[0]) children();
module along(x) along_mm([s(x[0]),s(x[1])]) children();
module body(g=0, zb=s(z_sill)) along_mm([-g,s(Lb)+g]) sec(g, zb);
// Inside of the shell in plan, below the floor: what the chassis has to pass through. c: how far inside of that
module plan(c=0) let(y=s(halfw(z_sill))-wall-c) translate([x_in+c,-y]) square([s(Lb)-2*(x_in+c),2*y]);
module inside(c=0) along_mm([x_in-c,s(Lb)-x_in+c]) sec(-wall+c, zf);         // the room above the floor, larger by c all round
module cavity() {
  inside();
  translate([0,0,-1]) linear_extrude(zf+1+e) plan();
}

// ================= Helpers =================
module rrect(w, h, r) offset(r) offset(-r) square([w,h], center=true);
module rbox(x0, x1, z0, z1, r) translate([s((x0+x1)/2), s((z0+z1)/2)]) rrect(s(x1-x0), s(z1-z0), s(r));
module both_sides() rotate([90,0,0]) linear_extrude(60, center=true) children();
module one_side(k) translate([0,k*15,0]) rotate([90,0,0]) linear_extrude(30, center=true) children();
module ring(t) difference() { offset(t) children(); children(); }
module inch(x, y, z) translate([s(x[0]),s(y[0]),s(z[0])]) cube([s(x[1]-x[0]),s(y[1]-y[0]),s(z[1]-z[0])]);
module side(k) scale([1,k,1]) children();
module at_end(i) if (i==0) children(); else translate([s(Lb),0,0]) mirror([1,0,0]) children();     // X measured from that end
module both_ends() for (i=[0,1]) at_end(i) children();

// ================= 2D outlines =================
module door_2d() rbox(door_x-door_w/2, door_x+door_w/2, z_floor, door_t, 5);
module door_win_2d() if (long) rbox(door_x-8.5, door_x+8.5, 94, 122.5, 3); else rbox(door_x-9.7, door_x+9.7, 84.7, 104.2, 4);
module win_2d(x) rbox(x-win_w/2, x+win_w/2, win_z[0], win_z[1], 3.5);
module panes_2d(x) for (k=[-1,1]) rbox(x+k*16.5-15, x+k*16.5+15, win_z[0]+1.3, win_z[1]-1.3, 2.2);
module end_door_2d() translate([0,s((z_floor+128)/2)]) rrect(s(30), s(128-z_floor), s(3));
module end_win_2d() translate([0,s(107)]) rrect(s(18), s(24), s(4));

// ================= Shell =================
// Raised lines along the car. They grow out from the wall in three steps of one layer each: with a flat underside their first layer hung in the air, and
// some came off the first print. Each is .18 taller than t
module ribs_2d(z, t=line) for (j=[1:3]) intersection() {
  sec(relief*j/3);
  for (v=z) translate([-50,s(v)-t/2+.12*(j-2)]) square([100,t+.06-.12*(j-2)]);
}
module trims_2d() {
  ribs_2d(ribs_lo);  ribs_2d(ribs_hi);
  ribs_2d([band[0]-2, band[1]+2], .75);                                                             // moldings along the painted band
}
module roof_2d() {
  intersection() { sec(relief); for (i=[-8:8]) translate([i*1.2-line/2,s(z_ribs)]) square([line,30]); }
  intersection() { sec(relief+.07); for (i=[9:12], k=[-1,1]) translate([k*i*1.2-.3,s(z_ribs)]) square([.6,30]); }       // wider and taller where the roof curves down
}
module trim() {
  difference() {
    union() {
      along(trim_x) trims_2d();
      along([3,Lb-3]) roof_2d();
    }
    both_sides() { for (i=door_ends) at_end2(i) offset(s(2.5)) door_2d(); rbox(462, 497, 57.5, 67.5, .5); if (!long) signs_2d(1.2); if (cafe) boards_2d(1.2); }
  }
  intersection() {
    body(relief);
    union() {
      both_ends() translate([-5,-50,0]) cube([5+s(2.6),100,100]);                                   // collar at each end
      both_sides() {
        for (i=door_ends) at_end2(i) { offset(line) door_2d(); translate([s(41.5)-line/2,s(z_sill)]) square([line,s(door_t+3-z_sill)]); }
      }
      both_ends() translate([-5,-s(27),s(145)]) cube([5+s(98),s(54),20]);                           // smooth hood over the ends of the roof
    }
  }
  for (j=[1:3]) intersection() {                                                                    // these grow out in steps too
    body(relief*j/3);
    both_sides() for (d=[0,-.12*(3-j)]) translate([0,d]) {
      for (x=win_x) offset(line) win_2d(x);                                                         // filled: the openings are cut later
      rbox(463, 496, 58.5, 66.5, .5);                                                               // number board
      if (!long) signs_2d();
      if (cafe) boards_2d();
    }
  }
  intersection() {                                                                                  // air intakes on the roof shoulders
    body(.6);
    for (x=intakes, k=[-1,1]) side(k) translate([s(x-6.5),s(40),s(133.8)]) cube([s(13),20,s(9.4)]);
  }
}
intakes = concat([71,111,Lb-111,Lb-71], cafe ? [474] : []);                                          // the cafe car has one more on each side, at the galley  [M]
module at_end2(i) if (i==0) children(); else translate([s(Lb),0]) mirror([1,0]) children();
module signs_2d(g=0) for (i=door_ends) at_end2(i) offset(delta=s(g)) rbox(50.4, 70.9, 114.6, 122.9, .5);     // train name sign
module boards_2d(g=0) for (i=[0,1]) at_end2(i) offset(delta=s(g)) rbox(72.3, 121.5, 115.4, 122.4, .3);       // FOOD SERVICE CAR, beside it  [M]
module sign_glass_2d() if (long) rbox(98, 113, 93.2, 98.6, 2.6); else for (i=[0,1]) at_end2(i) rbox(53, 68.2, 115.9, 121.6, 2.6);
// Flat end wall in the open end of the body, with the frame of the diaphragm around the end door
module end_cut() difference() {                                                                     // leaves the middle flush with the end of the car
  along_mm([-5,recess]) sec(-.85, 0);
  translate([-10,-s(30),0]) cube([20,s(60),100]);
}
module end_trim() {
  difference() {
    translate([-s(L_dia),-s(25),s(z_sill)]) cube([s(L_dia)+.2,s(50),s(137-z_sill)]);
    translate([-10,-s(16),zf]) cube([10+1.0,s(32),s(129-z_floor)]);
    translate([-10,-s(21),zf]) cube([10-s(L_dia)+1.2,s(42),s(133-z_floor)]);
  }
  for (k=[-1,1]) side(k) intersection() {
    along_mm([-1,5]) sec(-.6);
    union() {
      translate([recess-.55,s(43),s(116)]) rotate([0,90,0]) difference() { cylinder(d=s(10), h=1); translate([0,0,-.01]) cylinder(d=s(6.4), h=.35); }   // marker light
      hull() { translate([recess-.6,s(28),s(65)]) cube([.7,s(40),s(3.2)]); translate([recess-.05,s(28),s(62.5)]) cube([.1,s(40),s(6)]); }                // ledge
    }
  }
}
// Ledges and screw blocks that the chassis seats against
module mounts() {
  intersection() {                                         // the ledges stand out .7 mm, so they print without supports
    difference() { inside(.3); translate([-5,-14.85,0]) cube([400,29.7,100]); }
    for (x=win_all) inch([x-30,x+30], [-70,70], [z_floor,z_floor+3.5]);
  }
  intersection() {
    inside(.3);
    union() {
      for (x=x_scr, k=[-1,1]) side(k) translate([s(x)-boss[0]/2,boss[1],zf]) cube([boss[0],10,boss[2]]);
      for (m=mid) side(m[1]) translate([s(m[0])-mid_boss[0]/2,mid_boss[1],zf]) cube([mid_boss[0],10,mid_boss[2]]);
    }
  }
}
module at_screws() { for (x=x_scr, k=[-1,1]) translate([s(x),k*y_scr,0]) children();  for (m=mid) translate([s(m[0]),m[1]*y_mid,0]) children(); }
module screw_holes() at_screws() translate([0,0,zf-e]) cylinder(d=screw_pilot, h=z_cb+screw_l-zf+.4);

// Ceiling: a vault, so that it prints without supports. The sides rise 30 degrees from the walls, so each layer rests on half of the one below, up to
// a crown that is narrow enough to bridge in one go. The real ceiling is flat and lower in the middle, and lower again over the vestibules. The first
// version followed it, with a line of supports down the middle, and printed badly (RESEARCH.md, "First test print"). Solid from here up to the roof.
z_crown = 146.6;                     // height of the crown: 1.6 mm of roof is left over it                                                [S]
rise    = 30;                        // slope of the sides, degrees
y_crown = 36-(z_crown-134.5)/tan(rise);                            // half width of the crown. The sides clear the luggage racks and the door windows
module above_2d() scale(s(1)) let(w=70, zw=z_crown-(w-y_crown)*tan(rise)) polygon([[w,170],[-w,170],[-w,zw],[-y_crown,z_crown],[y_crown,z_crown],[w,zw]]);
module above(up=0) translate([0,0,up]) along([-20,Lb+20]) above_2d();
// Luggage rack in section (out, up). The real ones are about 20 in deep and nearly flat; these reach 11 in out and rise 45 degrees, so that they
// print without supports
module rack_2d() scale(s(1)) polygon([[58,111.5],[56.5,111.5],[45,123],[44,123],[44,126],[46,126],[46.4,124.5],[58,119]]);
rack_x = long ? [[152, Lb-60]] : cafe ? [[148, 383], [575, 888]] : [[104, Lb-82]];                       // none over the snack bar
fins   = cafe ? [228, 308, 650, 730, 810] : [for (x=[win_x[0]+40:80:rack_x[0][1]-10]) x];
module fin_2d() scale(s(1)) polygon([[58,115],[50,122],[46.6,124.4],[46.6,131],[48.5,134],[58,134]]);
module racks() for (k=[-1,1]) side(k) {
  for (x=rack_x) along(x) rack_2d();
  for (x=fins) along([x-1.4,x+1.4]) fin_2d();                                                       // dividers
}
module ceiling() intersection() {
  inside(.2);
  union() { above(); racks(); }
}
module shell() difference() {
  union() {
    difference() {
      union() { body(); trim(); }
      cavity();
      difference() { both_sides() for (x=win_x) win_2d(x); body(-relief, 0); }                      // window frames, sunk; the glass is right through
      both_sides() for (x=win_x) panes_2d(x);
      both_sides() for (i=door_ends) at_end2(i) door_2d();
      difference() { both_sides() sign_glass_2d(); body(long ? -.35 : -.05, 0); }
      both_ends() {
        end_cut();
        along_mm([-5,5]) end_win_2d();
        along_mm([-5,.35]) ring(line) end_door_2d();
      }
      difference() {                                                                                // mesh of the air intakes
        for (x=intakes, j=[-1.5:1.5]) translate([s(x)+j*.8-.2,-30,s(135)]) cube([.4,60,s(7)]);
        body(.15);
      }
    }
    both_ends() end_trim();
    difference() {                                                                                  // sunk door leaves
      intersection() { body(-.5, zf+e); both_sides() for (i=door_ends) at_end2(i) offset(.15) door_2d(); }
      body(-1.6, 0);
      both_sides() for (i=door_ends) at_end2(i) offset(line/2) door_win_2d();
    }
    difference() {                                                                                  // rubber frame around the window in the door
      intersection() { body(-.25); both_sides() for (i=door_ends) at_end2(i) ring(line) door_win_2d(); }
      body(-1, 0);
    }
    for (i=door_ends, k=[-1,1]) at_end(i) translate([s(door_x),k*(s(halfw(z_floor))-.1),zf-.4]) cube([s(door_w),1.0,.8], center=true);   // door sills
    ceiling();
    mounts();
  }
  screw_holes();
}

// ================= Chassis =================
// Underfloor equipment. k = -1 is the side that has X = 0 at its left, seen from outside: measured on Amfleet II 25003, and again on Amfleet I 21020.
// k = 1 was measured on Amfleet I 82611; the Amfleet II is taken to be the same there. The cafe car: k = -1 on 43391, k = 1 on 43377.
// docs/chassis_labels.pdf names each part.
module ebox(k, x, y, z0, z1=z_cbi+.5) side(k) inch(x, y, [z0,z1]);
module cabinet(k, x, zb, n=1, latch=true) {
  ebox(k, x, [18,48], zb);
  w = (x[1]-x[0]-2)/n;
  for (i=[0:n-1]) ebox(k, [x[0]+2+i*w, x[0]+i*w+w], [47,49.6], zb+2, 39);
  if (latch) for (i=[0:n-1]) ebox(k, [x[0]+(i+.82)*w, x[0]+(i+.82)*w+2], [48,51], 30, 34);
}
// Open frame with the air conditioning compressor in it
module compressor(k, x, zb) {
  ebox(k, x, [14,43], zb);
  for (p=[x[0],x[1]-2.5]) ebox(k, [p,p+2.5], [42,49], zb);
  side(k) hull() { inch(x, [47.5,49], [zb,zb+2.5]); inch(x, [42,43], [zb,zb+8.5]); }                // bottom rail, sloped on top so that it prints without supports
  ebox(k, [x[0]+4,x[0]+17], [42,47.5], zb+2);                                                       // control box marked AMF
  ebox(k, [x[0]+28,x[0]+40], [42,47], zb+12);                                                       // motor; filled up to the floor above its middle
  side(k) translate([s(x[0]+34),s(42),s(zb+12)]) rotate([-90,0,0]) cylinder(d=s(17), h=s(5));
  ebox(k, [x[0]+45,x[0]+50], [42,46.5], zb+2);
}
// Horizontal tank; above its middle it is filled up to the floor, so that it prints without supports
module tank(k, x, y, z, d) side(k) {
  hull() for (p=[x[0]+d/3,x[1]-d/3]) translate([s(p),s(y),s(z)]) scale([.667,1,1]) sphere(d=s(d));
  inch([x[0]+d/2,x[1]-d/2], [y-d*.35,y+d*.35], [z,z_cbi+.5]);
  for (p=[x[0]+16,x[1]-18]) translate([s(p),s(y),s(z)]) rotate([0,90,0]) cylinder(d=s(d+1.6), h=s(2));
}
module bar(a, b, w=1.1) hull() for (p=[a,b]) translate(p*s(1)) cube(w, center=true);
module pipe(k, x, y, z, d) side(k) hull() { translate([s(x[0]),s(y),s(z)]) rotate([0,90,0]) cylinder(d=s(d), h=s(x[1]-x[0]), $fn=16); inch(x, [y-d*.35,y+d*.35], [z,z_cbi+.5]); }
module louvers(k, x, zb) {
  ebox(k, x, [18,47], zb);
  for (z=[zb+3:4:38]) ebox(k, [x[0]+3,x[1]-3], [46,48.8], z, z+2);
}
module equipment() {
  if (cafe) equipment_cafe(); else equipment_coach();
  // k = -1, the same on all
  cabinet(-1, [426,long||cafe?481:476], 21, latch=false);  cabinet(-1, [508,564], 21, latch=false);                // battery boxes
  cabinet(-1, [571,608], 20);
  cabinet(-1, [623,641], 23, latch=false);
  compressor(-1, [665,721], 18);
  ebox(-1, [721,744], [30,46], 21, 27);  ebox(-1, [721,744], [30,40], 25);
  cabinet(-1, [743,768], 21);
  pipe(-1, [246,427], 30, 36, 4);
  inch([250,742], [-7,7], [31,z_cbi+.5]);                                                           // center spine: not on the real car, stiffens the floor
}
module equipment_cafe() {
  tank(1, [312,383], 40, 31, 15);
  louvers(1, [439,486], 19.5);  louvers(1, [514,560], 19.5);                                        // perhaps for the refrigerators
  cabinet(1, [569,607], 16);
  cabinet(-1, [222,249], 18);
  ebox(-1, [249,272], [30,46], 16, 24);  ebox(-1, [249,272], [30,40], 22);
  compressor(-1, [272,330], 16);
  ebox(-1, [346,361], [34,46], 25);                                                                 // air valves
}
module equipment_coach() {
  // k = 1, from the restroom end
  cabinet(1, [222,249], 18);
  ebox(1, [249,271], [30,46], 16, 24);  ebox(1, [249,271], [30,40], 22);                            // duct to the compressor
  compressor(1, [270,326], 16);
  ebox(1, [372,384], [34,46], 30);  ebox(1, [388,401], [32,45], 27);  pipe(1, [355,414], 38, 36, 4);  // air valves
  tank(1, [412,486], 40, 30.5, 15);
  cabinet(1, [576,613], 15);
  for (x=[[629,660],[670,703]]) { ebox(1, x, [34,45], 30.5);  for (i=[0:2]) ebox(1, [x[0]+3+i*9.5,x[0]+9+i*9.5], [44,48], 32, 39); }     // boxes with 480 V sockets
  pipe(1, [612,770], 28, 36, 5);
  // k = -1
  cabinet(-1, [221,247], 21);
  if (long) side(-1) hull() { inch([307,376], [16,48], [21,z_cbi+.5]); inch([307,389], [16,48], [34,z_cbi+.5]); }      // tank with a slanted end, only on Amfleet II
  if (long) for (x=[312,336,360]) ebox(-1, [x,x+2], [47,49.2], 22);
}
// What hangs from the body at each truck. On the Pioneer III truck the bolster stays square to the body, held by the anchor rods, and the frame turns
// under it. So the bolster with its springs, the rods and their brackets are part of the chassis here.
// x is inches from the truck center, toward the nearer end of the car.
y_spr = 45;                                                                                         // springs 90 in apart           [D]
y_rod = 54;  z_rod = 20;                                                                            // anchor rods 108 in apart, 20 in up  [D]
module lying(x, y, z, d) translate([s(x[0]),s(y),s(z)]) rotate([0,90,0]) cylinder(d=s(d), h=s(x[1]-x[0]));
module bolster() difference() {
  union() {
    translate([-2.6,-s(40),z_bol]) cube([5.2,s(80),z_cb-z_bol+.2]);
    translate([0,0,z_bol]) cylinder(d=bowl_d+2.9, h=z_cb-z_bol+.2);                                  // around the center bowl
    for (k=[-1,1]) translate([0,k*5.35,z_bol-.4]) cylinder(d=2.2, h=1);                              // side bearings, .4 above the frame
  }
  translate([0,0,z_bol-1]) cylinder(d=bowl_d+.5, h=z_piv-z_bol+1);
}
module truck_gear() {
  bolster();
  for (k=[-1,1]) side(k) {
    hull() { inch([-13,13], [34,52], [21,27.5]); inch([-8,8], [38,52], [21,33]); translate([0,s(y_spr-3),s(21)]) cylinder(d=s(27), h=s(7)); }     // end of the bolster beam
    translate([0,s(y_spr),s(28.9)]) cylinder(d1=s(26), d2=s(19), h=s(3.6));
    translate([0,s(y_spr),s(29)]) cylinder(d=s(17), h=z_cb-s(29)+.2);                                                     // spring: coil outside, air spring inside
    for (i=[0:3]) translate([0,s(y_spr),s(32+i*3)]) { cylinder(d1=s(17), d2=s(20), h=s(.9)); translate([0,0,s(.9)]) cylinder(d=s(20), h=s(.6)); translate([0,0,s(1.5)]) cylinder(d1=s(20), d2=s(17), h=s(.9)); }
    difference() {                                                                                                         // V bracket with its opening
      hull() { inch([9,47], [50,55.5], [40.5,z_cbi+.5]); inch([23,33], [50.5,57], [16.5,24]); }
      hull() { for (x=[20,36]) translate([s(x),0,s(37)]) rotate([-90,0,0]) cylinder(d=s(5), h=60, $fn=24); translate([s(28),0,s(27.5)]) rotate([-90,0,0]) cylinder(d=s(4), h=60, $fn=24); }
    }
    inch([9,47], [44,52], [40,z_cbi+.5]);                                                                                  // its foot under the sill
    lying([23,33], y_rod, z_rod, 8);                                                                                       // anchor rod
    bar([28,y_rod,z_rod], [-4,y_rod-1.5,z_rod+1], 1.2);
    inch([-9,1], [48,55.2], [17.5,27]);                                                                                    // its lug on the bolster
  }
}
// Step wells below the doors, and the short piece at the end without a door. The real side dips down here; the shell has to end level to stand on
// the bed, so these are part of the chassis and carry on its curve
module skirt_2d(door) intersection() {
  scale(s(1)) polygon(door ? concat([[0,60],[0,29],[26,29],[49,31.5],[56,32.5]], [for (a=[-75:15:0]) [56+7*cos(a),39.5+7*sin(a)]], [[66,43],[72,44],[72,60]])
                           : [[0,60],[0,29.5],[9,30.5],[13,33],[15,37.5],[19,41.5],[26,44],[26,60]]);
  square([100,s(z_sill)-gap_sk]);
}
module skirts() for (i=[0,1]) at_end(i) let(door = len(search(i, door_ends))>0) {
  difference() {
    intersection() {
      both_sides() skirt_2d(door);
      along_mm([0,60]) sec(0, 0);
      union() for (k=[-1,1]) side(k) translate([0,s(49.6),0]) cube([60,10,40]);
    }
    if (door) for (k=[-1,1]) side(k) difference() {                                                                        // trap door joints
      translate([s(door_x+16),0,0]) cube([.4,60,60]);
      along_mm([-1,60]) sec(-.3, 0);
    }
  }
  for (k=[-1,1]) side(k) intersection() {                                                                                  // ties them to the floor
    inch([8,door?64:20], [49.6,70], [40,z_cbi+1]);  linear_extrude(60) plan(clr);
  }
  for (k=[-1,1]) side(k) { bar([4.5,52,33], [4.5,52,17.5], 1.0); bar([16,52,33], [16,52,17.5], 1.0); bar([4.5,52,17.5], [16,52,17.5], 1.0); }     // stirrup step
  for (k=[-1,1]) side(k) inch([9,17], [19.5,27], [32,z_cbi+.5]);                                                           // 480 V sockets, clear of the shell screws
}
module at_truck(i) translate([s(trucks[i]),0,0]) scale([i==0?-1:1,1,1]) children();
x_coup = [x_in+4, s(Lb)-x_in-4];                                                                    // coupler screws
module chassis() difference() {
  union() {
    difference() {
      union() {
        translate([0,0,z_cb]) linear_extrude(floor_t) plan(clr);
        for (i=[0,1]) at_truck(i) truck_gear();
        equipment();
      }
      difference() {                                        // whatever reaches up inside the shell has to pass through the bottom of it
        translate([-20,-50,s(z_sill)-.25]) cube([400,100,10]);
        linear_extrude(30) plan(clr);
      }
    }
    skirts();
    intersection() {                                        // coupler pads
      both_ends() translate([0,-5.2,z_coup]) cube([15,10.4,z_cb-z_coup+.2]);
      linear_extrude(30) plan(clr);
    }
  }
  tip_sweep();                                              // room for pointed axles behind the brackets
  for (t=trucks) translate([s(t),0,z_piv-1]) cylinder(d=screw_pilot, h=4.7);
  for (x=x_coup) translate([x,0,z_coup-1]) cylinder(d=screw_pilot, h=6);
  at_screws() translate([0,0,z_cb-1]) cylinder(d=screw_clear, h=5);
}

// ================= Interior =================
// One drop-in tray, printed flat on its floor without supports, in two halves. Heights h are inches above the floor.
yw   = 14.6;                         // half width of the tray, mm: clears the shell's ledges
i_fl = .6;                           // floor, mm
part_t = .85;                        // partitions, mm: two lines of a 0.4 nozzle
sw   = 18.5;                         // seat width, inches
pitch = long ? 49.85 : 39;           // from seat back to seat back. Amfleet II: rows and rooms after a floor plan, RESEARCH.md
row0  = long ? 177 : 104;            // back of the first row behind the restrooms
rows  = long ? 15 : 21;
aisle = 13.5;                        // half width between the restrooms
x_blk = 47.5;                        // partition between vestibule and seats
module at_floor(x=0) translate([s(x),0,zf]) children();
// Seat in section: depth out from the back, height. h: top of the back. Long-distance seats have a leg rest, half up; the base
// reaches out to it at 45 degrees, because its lower edge would start in midair
function seat_p(h, r=0) = concat([[0,0],[0,h-r],[4.4-r,h-r],[5.6-r,h-7],[4.8-r,h-9],[7-r,18-r],[24,18.5-r],[27-r,17]],
  long ? [[32-r,8],[30.5-r,6.5],[24-r,0]] : [[27-r,13],[21-r,7],[21-r,0]]) * s(1);
// Two seats side by side from the wall, back at x. skip: leaves out that many at the wall
module bench(x, k, skip=0, n=2) at_floor(x) side(k) translate([0,yw,0]) rotate([90,0,0]) {
  for (i=[skip:n-1]) {
    translate([0,0,i*s(sw)]) linear_extrude(s(sw)) polygon(seat_p(43, 1.1));
    translate([0,0,i*s(sw)+.25]) linear_extrude(s(sw)-.5) polygon(seat_p(43));
  }
  translate([0,0,n*s(sw)-.1]) linear_extrude(.6) polygon([[2,0],[2,25],[20,25],[22,23],[19,12],[19,0]]*s(1));      // aisle end with armrest
}
// Top of anything that reaches the ceiling: it follows the shell's ceiling, .4 mm below it, and leaves the way up free for the luggage racks
module under_ceiling() difference() {
  inside(-.35);
  above(-.4);
  for (x=rack_x, k=[-1,1]) side(k) along([x[0]-1.2,x[1]+1.2]) hull() { offset(delta=.35) rack_2d(); translate([0,20]) offset(delta=.35) rack_2d(); }
}
module cross_wall(x, y0) for (k=[-1,1]) at_floor(x) side(k) {
  translate([-part_t/2,s(y0),0]) cube([part_t,yw-s(y0),40]);
  translate([0,s(y0)+.2,0]) cylinder(d=1.3, h=40, $fn=32);
}
// Restroom on side k: toilet against the outer wall, washbasin in the corner, door to the aisle
module restroom(k, x) at_floor() side(k) {
  yl = s(aisle);
  translate([s(x[1])-part_t/2,yl-part_t/2,0]) cube([part_t,yw-yl+part_t/2,40]);
  translate([s(x[0])-part_t/2,yl-part_t/2,0]) cube([s(x[1]-x[0])+part_t,part_t,40]);
  xm = (x[0]+x[1])/2;
  translate([0,yl-part_t/2+.1,0]) rotate([90,0,0]) linear_extrude(.4) {                             // door, latch and sign
    difference() { translate([s(xm-14),0]) square([s(28),s(76)]); translate([s(xm-14)+.5,-1]) square([s(28)-1,s(76)+.5]); }
    translate([s(xm+9),s(36)]) circle(d=.7, $fn=16);
    translate([s(xm),s(60)]) square([s(8),.7], center=true);
  }
  translate([s(xm-3),s(36),0]) { cylinder(d1=s(9), d2=s(15), h=s(17)); translate([-s(7.5),0,0]) cube([s(15),yw-s(36),s(17)]); translate([-s(9),s(9),0]) cube([s(18),yw-s(45),s(34)]); }
  translate([s(x[1]-13),s(26),0]) difference() { cube([s(13),yw-s(26),s(33)]); translate([s(6),s(10),s(33)-.8]) cylinder(d=s(9), h=2); }
}
module closet(k, x) at_floor() side(k) {                                                            // solid, with the outline of a door
  difference() {
    translate([s(x[0]),s(aisle),0]) cube([s(x[1]-x[0]),yw-s(aisle),40]);
    translate([s(x[0]+4),s(aisle)-1,s(6)]) difference() { cube([s(x[1]-x[0]-8),1.35,s(66)]); translate([.45,-1,.45]) cube([s(x[1]-x[0]-8)-.9,4,s(66)-.9]); }
  }
}
module baggage(k, x) at_floor() side(k) difference() {                                              // shelves for large bags
  translate([s(x[0]),s(aisle+1),0]) cube([s(x[1]-x[0]),yw-s(aisle+1),s(58)]);
  for (z=[4,31]) translate([0,0,s(z)]) rotate([90,0,90]) translate([0,0,s(x[0]+2.5)]) linear_extrude(s(x[1]-x[0]-5)) polygon([[0,0],[s(aisle+14),0],[s(aisle+14),s(8)],[s(aisle+1),s(23)],[0,s(23)]]);
}
module furniture() {
  cross_wall(x_blk, 14.5);
  cross_wall(Lb-x_blk, 14.5);
  if (cafe) furniture_cafe(); else furniture_coach();
}
module furniture_coach() {
  for (i=[0:rows-1], k=[-1,1]) bench(row0+i*pitch, k, n=(long && i==0 && k==1) ? 1 : 2);            // Amfleet II: a single seat, with room for a wheelchair beside it
  if (long) { restroom(-1, [x_blk,143]);  restroom(1, [x_blk,111]);  baggage(1, [113,133]); }
  else for (k=[-1,1]) restroom(k, [x_blk,row0-4]);
  xr = row0 + (rows-1)*pitch + (long ? 34 : 29);                                                    // behind the last row
  if (long) { for (k=[-1,1]) closet(k, [Lb-x_blk,Lb-9]);  baggage(1, [xr+2,Lb-x_blk]);  baggage(-1, [xr+2,Lb-x_blk]); }
  else baggage(-1, [xr+2,Lb-x_blk]);
}
// ---- Cafe car, after the floor plan of a lounge car and photos of the snack bar (RESEARCH.md). One booth at each window
bar_x = [387.5, 570.5];              // walls at the ends of the snack bar
module booth(x, k) {                                                                                // two benches for two, face to face, and a table
  for (m=[0,1]) at_floor(x) mirror([m,0,0]) side(k) translate([0,yw,0]) rotate([90,0,0]) for (g=[0,.25]) {
    translate([0,0,g]) linear_extrude(2*s(sw)-2*g) translate([-s(37.5),0]) polygon(booth_p(g>0 ? 0 : 1.1));
    if (g==0) for (z=[0,2*s(sw)-.5]) translate([0,0,z]) linear_extrude(.5) translate([-s(37.5),0]) polygon(booth_p(0));
  }
  at_floor(x) side(k) translate([0,yw,0]) rotate([90,0,0]) linear_extrude(2*s(sw)+.4) scale(s(1))   // the leg widens to the top at 45 degrees, to print without supports
    polygon([[-2,0],[2,0],[2,16.5],[13,27.5],[13,29.5],[-13,29.5],[-13,27.5],[-2,16.5]]);
}
function booth_p(r) = [[0,0],[0,40-r],[3.5,40-r],[5-r,33],[6.5-r,18.5-r],[22,19-r],[24.5-r,17.5],[24.5-r,14],[20,8],[20,0]] * s(1);
module ring_wall(t) difference() { children(); offset(delta=-t) children(); }
module snack_bar() at_floor() {
  a = bar_x[0]+1;  b = bar_x[1]-6.5;                                                                // up to where the halves of the tray meet
  // back wall: counter, and cupboards over it
  translate([s(a),0,0]) rotate([90,0,90]) linear_extrude(s(b-a)) polygon([[yw,0],[s(31),0],[s(31),s(36)],[s(47),s(36)],[s(47),s(53)],[s(41),s(59)],[s(41),40],[yw,40]]);
  for (i=[0:8]) {
    translate([s(a+26+i*14),s(31)-.3,s(4)]) cube([s(12.5),1,s(28)]);                                // doors
    if (i<8) translate([s(a+30+i*15),s(41)-.3,s(60.5)]) cube([s(13.5),1,s(14)]);
  }
  for (x=[[a,a+23],[b-21,b]]) {                                                                     // tall cupboards at the ends, with an oven
    difference() {
      translate([s(x[0]),s(17),0]) cube([s(x[1]-x[0]),yw-s(17),40]);
      translate([s(x[0]+3),s(17)-1,s(41)]) cube([s(x[1]-x[0]-6),1.5,s(13)]);
      for (z=[37,58]) translate([s(x[0]),s(17)-1,s(z)]) cube([s(x[1]-x[0]),1.35,.45]);
    }
  }
  // front counter: it bends back to the cupboards at both ends
  front = [[a+12,17.5],[a+37,-11],[b-27,-11],[b-10,17.5]] * s(1);
  difference() {
    linear_extrude(s(42)) polygon(concat(front, [[b-18,17.5],[b-32,5],[a+42,5],[a+21,17.5]] * s(1)));
    for (x=[a+60,b-55]) translate([s(x),s(-12),-1]) cube([.45,.65,30]);                             // joints in the front
  }
  translate([s(a+70),s(-9),0]) cube([s(16),s(12),s(47)]);                                           // register
  side(-1) translate([s(a+44),yw-s(16),0]) difference() { cube([s(38),s(16)+1,s(36)]); translate([s(18.2),-1,-1]) cube([.45,1.35,30]); for (x=[9,29]) translate([s(x),s(8),s(36)-.6]) cylinder(d=s(8), h=2, $fn=24); }     // trash
}
module furniture_cafe() {
  for (x=win_x, k=[-1,1]) booth(x, k);
  for (x=bar_x) cross_wall(x, 15);
  snack_bar();
  restroom(-1, [x_blk,144]);
  closet(1, [x_blk,144]);                                                                           // storage
  closet(1, [892,Lb-x_blk]);  baggage(-1, [892,Lb-x_blk]);
}
module tray2d(g=0) intersection() { plan(.4); translate([-5,-yw-g]) square([400,2*(yw+g)]); }
module interior() difference() {
  union() {
    intersection() { furniture(); under_ceiling(); linear_extrude(100) tray2d(e); }
    translate([0,0,zf]) linear_extrude(i_fl) tray2d();
  }
  for (i=[0,1], k=[-1,1]) side(k) let(a=s(x_scr[i])-boss[0]/2-.4, b=a+boss[0]+.8)                   // screw blocks. Right out to the end of the tray: a strip .8 mm wide was left there
    translate([i==0 ? -5 : a,boss[1]-.4,zf-1]) cube([i==0 ? b+5 : open_end ? 30 : b-a,10,60]);
  for (m=mid) side(m[1]) let(a=s(m[0])-mid_boss[0]/2-.3, b=a+mid_boss[0]+.6, j=s(x_half))           // the same in the middle. On to the joint of the halves if that is near: again no strip
    translate([a,mid_boss[1]-.35,zf-1]) cube([(b<j && b>j-1.5 ? j+.01 : b)-a,10,60]);
  for (x=x_coup) translate([x,0,zf-1]) cylinder(d=2.6, h=2.6);                                      // coupler screws
}
// Cut square across, in the leg room between two rows, or beside the rear wall of the snack bar. Only the floor crosses there
open_end = true;                                             // the tray ends right behind the last screw blocks. Not on the Metroliner, where the cab follows
x_half   = cafe ? bar_x[1]-4.5 : row0 + floor((Lb/2-row0)/pitch)*pitch - (long ? 8.5 : 6);
half_gap = 0;                                                // for a control in the checks
module half(front) intersection() {
  children();
  translate([front ? -10 : s(x_half)+half_gap,-50,0]) cube([front ? s(x_half)+10 : 300,100,100]);
}

// ================= Truck =================
// Budd Pioneer III, after the exploded view in DOT/FRA/ORD-96/01, page A1-4: two side beams with a round housing for the rubber ring of the bearing
// at each end, joined in the middle by arms to the center bearing. Two brake discs on each axle, with calipers hung from brackets on the frame. The
// bearings are inside the wheels, so the wheels are in plain view. Here frame and brakes are one piece, and the axles snap in from below.
// Origin: pivot at rail level. Printed upside down it stands on its brake brackets and the center plate.
tr_y = 6.45;                                                 // half width over the frame, mm: the wheels are 14.4 apart
xa   = s(wheelb)/2;
module mx() for (i=[-1,1]) scale([i,1,1]) children();
// Bearing hole with its snap-in mouth
module mouth_2d(r, m, fl) let(za=wheel_d/2) { translate([0,za]) circle(r=r); polygon([[-m,za],[-m,za-fl],[-r*1.12,za-fl-1.2],[-r*1.12,0],[r*1.12,0],[r*1.12,za-fl-1.2],[m,za-fl],[m,za]]); }
module beam_2d() let(za=wheel_d/2) {
  mx() offset(-.5) offset(.5) {
    difference() { translate([xa,za]) circle(r=3.6); translate([xa-5,0]) square([10,za-1.9]); }      // housing, cut level below the axle
    polygon([[-.1,z_dip],[4.3,z_dip],[4.3+z_piv-z_dip,z_piv],[xa+1.4,z_piv],[xa+3.2,za+1],[xa-3,za-1.7],[5,3.9],[-.1,3.9]]);                 // beam and brake bracket
  }
}
module arm_2d() mx() polygon([[-.1,4],[-.1,z_dip],[4.3,z_dip],[4.3+z_piv-z_dip,z_piv],[xa+1.4,z_piv],[xa+2.6,z_piv-1.2],[xa+2.6,wheel_d/2],[xa-3,wheel_d/2],[8.6,5.4],[5.5,4]]);
// jd: diameter of what turns in it. grip: how much narrower than that the mouth is, so the axle snaps past it. land: height of the narrowest
// part, two or three layers so that it prints at full width; 0 = a sharp edge
module truck(jd=journal_d, grip=clip_grip, land=.25) truck_core(jd, grip, land);
module truck_core(jd, grip, land) {
  za = wheel_d/2;  r = jd/2+.15;  m = (jd-grip)/2;  fl = land > 0 ? sqrt(r*r-m*m)+land : r*.5;  st = 2.2;
  difference() {
    union() {
      for (k=[-1,1]) side(k) {
        translate([0,tr_y,0]) rotate([90,0,0]) linear_extrude(st) difference() { beam_2d(); for (i=[-1,1]) translate([i*xa,0]) mouth_2d(r, m, fl); }
        translate([0,tr_y+.3,0]) rotate([90,0,0]) linear_extrude(.4) for (i=[-1,1]) translate([i*xa,0]) difference() {   // rim of the housing
          intersection() { translate([0,za]) difference() { circle(r=3.6); circle(r=2.9); } translate([-5,za-1.9]) square(10); }
          mouth_2d(r, m, fl);
        }
        translate([0,2.35,0]) rotate([90,0,0]) linear_extrude(1.1) difference() {                    // caliper arms and brake discs
          union() { arm_2d(); for (i=[-1,1]) translate([i*xa,za]) circle(r=3.75); }
          for (i=[-1,1]) translate([i*xa,0]) { translate([0,za]) circle(r=2.15); translate([-2.15,0]) square([4.3,za]); }
        }
        mx() translate([8.1,1.0,za+1.6]) cube([1.5,4.5,z_piv-za-1.6]);                               // caliper brackets: tie the arms to the side beams
        mx() hull() { translate([0,0,4]) cylinder(d=4, h=z_dip-4); translate([5.2,tr_y-1.4,4]) cylinder(d=2.4, h=z_dip-4); }   // arms to the center bearing
      }
      translate([-2.4,-tr_y+1,4]) cube([4.8,2*tr_y-2,z_dip-4]);
      translate([0,0,4]) cylinder(d=bowl_d, h=z_piv-4);
      translate([0,0,4]) cylinder(d=8, h=z_dip-4);
    }
    translate([0,0,-1]) cylinder(d=screw_clear, h=20);
    translate([0,0,-1]) cylinder(d=screw_head, h=1+z_seat);
  }
}

// ================= Wheels =================
// Wheel, back face at z=0, flange first. Tread and flange as on the LIRR M3 and R46 models, at 36 in
module tread($fn=128) {
  cylinder(d1=wheel_d+.9, d2=wheel_d+1.4, h=.3);
  translate([0,0,.3]) cylinder(d=wheel_d+1.4, h=.3);
  translate([0,0,.6]) cylinder(d1=wheel_d+1.2, d2=wheel_d, h=.3);
  cylinder(d=wheel_d, h=2.6);
}
wheel_gap = 14.4;                                            // between the backs of the wheels
socket    = 2.1;                                             // depth of the recess in the back of each wheel: leaves .5 behind it
lobe      = .1;                                              // the recess grips the axle along three lines, and is this much wider between them: room for glue and air
// Dished plate, hub, and the end of the axle standing out of it. solid: without the recess, as when glued up
module wheel(solid=false) difference() {
  union() {
    difference() {
      tread();
      translate([0,0,1.9]) difference() { cylinder(d1=wheel_d-2.6, d2=wheel_d-1.4, h=.8); translate([0,0,-1]) cylinder(d=4.8, h=3); }
    }
    cylinder(d=2.4, h=2.9);
  }
  if (!solid) {
    translate([0,0,-1]) linear_extrude(1+socket) polygon([for (a=[0:3:357]) ((journal_d+axle_fit)/2 + lobe*(1-cos(3*a))/2)*[cos(a),sin(a)]]);
    translate([0,0,-e]) cylinder(d1=journal_d+.95, d2=journal_d+.25, h=.35);       // against the squashed first layer
  }
}
// Axle: both ends go into the recesses, down to the bottom, which sets the gauge. The dimples hold glue and clear a sagging recess
module axle() difference() {
  l = wheel_gap+2*socket;
  union() { cylinder(d1=journal_d-.6, d2=journal_d, h=.3); translate([0,0,.3]) cylinder(d=journal_d, h=l-.6); translate([0,0,l-.3]) cylinder(d1=journal_d, d2=journal_d-.6, h=.3); }
  for (z=[-1,l-.3]) translate([0,0,z]) cylinder(d=1.8, h=1.3);
}
// For one truck: 4 wheels and 2 axles
module wheels() {
  for (i=[0,1], j=[0,1]) translate([i*14, j*14, 0]) wheel();
  for (i=[0,1]) translate([28+i*7, 7, 0]) axle();
}
// The same for one truck, to screw together: 4 wheels and 2 hollow axles. The axle butts against the backs of the wheels, which sets the gauge,
// and an M2 x 6 pan head self-tapping screw goes in through each wheel
module hollow_wheel() difference() {
  union() {
    difference() { tread(); translate([0,0,2.6+min(-.5,hub_out)]) cylinder(d=wheel_d-1.6, h=2); }
    cylinder(d=journal_d, h=2.6+hub_out);
  }
  translate([0,0,-1]) cylinder(d=wheel_hole, h=9);
}
module hollow_axle() difference() {
  cylinder(d=journal_d, h=wheel_gap);
  translate([0,0,-1]) cylinder(d=axle_bore, h=wheel_gap+2);
}
module wheels_hollow() {
  for (i=[0,1], j=[0,1]) translate([i*14, j*14, 0]) hollow_wheel();
  for (i=[0,1]) translate([28+i*6, 7, 0]) hollow_axle();
}
// Snap-on sleeves, which bring the bare axle of a bought wheelset up to the 3.6 mm that the regular truck takes.
// Two for each of two shaft sizes: 3/32 in, and 2.0 mm (marked with a notch in the rim). A slot along each lets it click over the axle.
sleeve_l = 13.8;                                             // wheels are 14.2 to 14.6 apart, back to back
module sleeve(d, notch=false) difference() {
  cylinder(d=3.6, h=sleeve_l);
  translate([0,0,-1]) cylinder(d=d+.15, h=20);
  translate([0,-(d-.3)/2,-1]) cube([5,d-.3,20]);
  if (notch) translate([-5,-.4,sleeve_l-.8]) cube([5,.8,2]);
}
module wheels_metal() for (i=[0,1]) { translate([0,i*7,0]) sleeve(metal_d); translate([7,i*7,0]) sleeve(2.0, true); }

// One wheelset as put together
module axle_rod(d, len, tip) rotate([90,0,0]) { cylinder(d=d, h=len-2*tip, center=true); for (k=[0,1]) mirror([0,0,k]) translate([0,0,len/2-tip-e]) cylinder(d1=d, d2=.1, h=tip+e); }
module wheelset() rotate([90,0,0]) {
  cylinder(d=journal_d, h=wheel_gap+1, center=true);
  for (k=[0,1]) mirror([0,0,k]) translate([0,0,wheel_gap/2]) wheel(solid=true);
}
// Screwed together, with the heads of the screws: 5 mm across and up to 1.7 high
module hollow_wheelset() rotate([90,0,0]) {
  cylinder(d=journal_d, h=wheel_gap, center=true);
  for (k=[0,1]) mirror([0,0,k]) translate([0,0,wheel_gap/2]) { hollow_wheel(); translate([0,0,.5]) cylinder(d=wheel_hole+.1, h=1); translate([0,0,2.6+hub_out-e]) cylinder(d=5, h=1.7+e); }
}
// A bought one, for the checks: RP-25 code 110 wheels, 14.5 mm apart, on a straight shaft with 55 degree points 1.018 in apart
module metal_wheelset(d=metal_d, len=25.86) {
  axle_rod(d, len, len>21 ? d*.96 : .1);
  rotate([90,0,0]) for (k=[0,1]) mirror([0,0,k]) translate([0,0,7.25]) { cylinder(d=wheel_d+1.42, h=.75); cylinder(d=wheel_d, h=2.79); }
}
// What the ends of pointed axles sweep as a truck turns 13 degrees each way, plus .25 mm all round
module tip_sweep() for (t=trucks, i=[-1,1], k=[-1,1]) translate([s(t),0,0]) for (a=[-13:2.6:10.4]) hull() for (b=[a,a+2.6])
  rotate(b) translate([i*xa,k*9.5,wheel_d/2]) rotate([-90*k,0,0]) { cylinder(d=metal_d+.5, h=1.4, $fn=24); cylinder(d1=metal_d+.5, d2=.6, h=3.7, $fn=24); }

// ================= Output =================
// tools/build.py works the big parts out once, saves them exactly (nef3) in the folder pre, and reuses them for everything else.
// fresh: a part to work out again all the same, for the controls that change its size
pre = "";  fresh = "";
car = cafe ? "cafe" : long ? "long" : "short";
module the_shell()   if (pre=="" || fresh=="shell") shell(); else import(str(pre, "/shell_", car, ".nef3"));
module the_chassis() if (pre=="" || fresh=="chassis") chassis(); else import(str(pre, "/chassis_", car, ".nef3"));
module the_interior() if (pre=="" || fresh=="interior") interior(); else import(str(pre, "/interior_", car, ".nef3"));
module trucks_on(a=0) for (i=[0,1]) translate([s(trucks[i]),0,0]) rotate(a) children();
module axles() for (i=[-1,1]) translate([i*xa,0,wheel_d/2]) children();
module extras(push=0) {}                                     // what else goes on: nothing here, the pantograph on the Metroliner
module assembly() {
  color("silver") the_shell();
  color("#444") the_chassis();
  color("#456") the_interior();
  color("#555") extras();
  trucks_on() { color("#333") truck(); color("#987") axles() wheelset(); }
}
// Whole car fused into one solid, for sharing and viewing. Parts overlap by a few hundredths of a
// millimeter so that they join, and the bearings are filled. Not meant to be taken apart.
module assembled() {
  the_shell();
  translate([0,0,.02]) the_chassis();
  translate([0,0,-.01]) the_interior();
  extras(.05);
  trucks_on() translate([0,0,.03]) {
    truck();
    axles() { wheelset(); for (k=[-1,1]) translate([0,k*(tr_y-1.1),0]) rotate([90,0,0]) cylinder(d=journal_d+.6, h=1.2, center=true); }
  }
}
module diag() rotate(plate_angle) translate([-s(Lb)/2,0,0]) children();
function is(name) = part == name;
if (has(part, "assembly_"))       assembly();
else if (has(part, "assembled_")) assembled();
else if (has(part, "save_shell")) render() shell();
else if (has(part, "save_chassis")) render() chassis();
else if (has(part, "save_interior")) render() interior();
else if (has(part, "save_running")) render() running();
else if (has(part, "shell_"))     diag() translate([0,0,-s(z_sill)]) the_shell();
else if (has(part, "chassis_") && !has(part, "check")) diag() rotate([180,0,0]) translate([0,0,-zf]) the_chassis();       // turned over: flat floor on the bed
else if (has(part, "interior_") && has(part, "_front")) translate([0,0,-zf]) half(true) the_interior();
else if (has(part, "interior_") && has(part, "_rear"))  translate([-s(x_half),0,-zf]) half(false) the_interior();
else if (is("truck"))         rotate([180,0,0]) translate([0,0,-z_piv]) truck();             // turned over as well
else if (is("wheels"))        wheels();
else if (is("wheels_hollow")) wheels_hollow();
else if (is("truck_metal"))   rotate([180,0,0]) translate([0,0,-z_piv]) truck(metal_d, .23, 0);     // for bought wheelsets, straight on their axles
else if (is("wheels_metal"))  wheels_metal();                                               // sleeves for bought wheelsets in the regular truck
// interference checks: each should come out empty. touch() tests its first child against each of the others: the same as against all of them fused, but faster
else if (is("check_chassis"))  intersection() { the_shell(); translate([0,0,-.02]) the_chassis(); }
else if (is("check_insert"))   intersection() { the_shell(); for (z=[1,3]) translate([0,0,-z]) the_chassis(); }
else if (is("check_interior")) touch() { translate([0,0,.02]) the_interior(); the_shell(); the_chassis(); }
else if (is("check_halves"))   difference() { the_interior(); half(true) the_interior(); half(false) the_interior(); }       // the halves make up the whole tray
else if (is("check_lower"))    for (z=lower) intersection() { the_shell(); translate([0,0,-z]) the_interior(); }   // tray on its way up into the shell
else if (is("check_swing"))    for (a=swing) touch() { trucks_on(a) the_running(); translate([0,0,.02]) the_chassis(); the_shell(); }
else if (is("check_axles"))    intersection() {
  if (gear=="metal" || gear=="flush") truck(metal_d); else truck();
  axles() on_axle();
}
else if (is("check_sleeve"))   intersection() {            // sleeves on their axles, between the wheels
  for (i=[0,1]) translate([i*20,0,0]) rotate([90,0,0]) translate([0,0,-sleeve_l/2]) sleeve(i==0 ? metal_d : 2.0);
  for (i=[0,1]) translate([i*20,0,0]) metal_wheelset(i==0 ? metal_d : 2.0);
}
else if (is("check_screws"))   touch() {                   // screws in place, with the way in for a screwdriver as wide as the head
  union() {
    at_screws() translate([0,0,z_cb]) screw();
    for (t=trucks) translate([s(t),0,z_seat]) screw();
  }
  the_shell();  the_chassis();  the_interior();  trucks_on() truck();
}
else if (is("check_glue"))     intersection() {            // the axle, in both of its wheels. push: shifts it along, for the control
  translate([0,0,-socket+.01+push]) scale([1,1,(wheel_gap+2*socket-.02)/(wheel_gap+2*socket)]) axle();
  union() { mirror([0,0,1]) wheel(); translate([0,0,wheel_gap]) wheel(); }
}
module touch() for (i=[1:$children-1]) intersection() { children(0); children(i); }
push = 0;
head_d = 5;                                                  // for check_screws
// The core of the thread is thinner than its hole, so whatever this touches is really in the way
module screw() { cylinder(d=1.5, h=screw_l); translate([0,0,-20.02]) cylinder(d=head_d, h=20); }
lower = [5];  swing = [12];
gear = "printed";   // running gear in the checks: printed, hollow (with screws), metal (truck_metal), sleeve (bought ones in the regular truck), flush (axles without points)
module on_axle() {
  if (gear=="printed") wheelset();
  else if (gear=="hollow") hollow_wheelset();
  else if (gear=="flush") metal_wheelset(len=20.24);
  else metal_wheelset();
  if (gear=="sleeve") rotate([90,0,0]) cylinder(d=3.6, h=sleeve_l, center=true);
}
rolling = "";                                                // which car's trucks these are, in the name of that file
module the_running() if (pre=="" || fresh=="running") running(); else import(str(pre, "/running_", rolling, gear, ".nef3"));
module running() { if (gear=="metal" || gear=="flush") truck(metal_d); else truck(); axles() on_axle(); }
