// Budd Metroliner coach (1967-69), Pennsylvania, Penn Central, and Amtrak: as built, and as rebuilt by General Electric in 1979-80.
// Parametric HO model for 3D printing, made for a 0.4 mm nozzle.
//
// The Amfleet took over the Metroliner's body, windows, and truck spacing. So this file takes amfleet.scad and replaces only what is different: the
// cab end, the half windows, the roof, the trucks, the equipment, and the seats. Units, axes, and confidence marks are as explained there. See
// RESEARCH.md, "The Metroliner". The car stands on X = 0 at its blind end; the cab is at the other. k = -1 is the engineer's side, the right.
//
// Coaches 800 to 830. They ran in pairs, coupled blind end to blind end: print two.
rebuilt = false;   // false: as built, flat roof.  true: with the housing on the roof
cab_door = [921.5, 949.5];                                         // side door at the cab end  [M]
include <amfleet.scad>
part = "assembly_metroliner"; // [assembly_metroliner, assembly_metroliner_rebuilt, assembled_metroliner, assembled_metroliner_rebuilt, shell_metroliner, shell_metroliner_rebuilt, chassis_metroliner, chassis_metroliner_rebuilt, interior_metroliner_front, interior_metroliner_rear, interior_metroliner_rebuilt_front, interior_metroliner_rebuilt_rear, truck, truck_metal, pantograph]
hump = rebuilt || has(part, "rebuilt");
car  = hump ? "metroliner_rebuilt" : "metroliner";
rolling = "metroliner_";

// ---- Prototype dimensions (inches) ----
half_x   = [106, 142];                                             // the narrow window by the blind end, both sides  [M]
cab_win  = [954, 971, 81, 110];                                    // the engineer's side window, only on the right  [M]
x_shell  = 951.5;                                                  // where the painted nose begins  [M]
band     = [79, 113.4];                                            // between the moldings, which carried the red pinstripes  [M]
ribs_lo  = [for (i=[0:8]) 50+2.95*i];                              // [M]
ribs_hi  = [for (i=[0:6]) 118.4+2.9*i];                            // [M]
intakes  = concat([75, 95, 877, 897], hump ? [857] : []);          // [M]
plate    = [458, 490, 58.5, 66.5];                                 // number  [M]
vents    = [[740, 792], [192, 244]];                               // air outlets in the side, closed on the rebuilt cars  [M]
x_scr    = [door_x, (cab_door[0]+cab_door[1])/2];
mid      = hump ? [[436,1],[477,-1]] : [[378,1],[468,-1]];         // screws near the middle
open_end = false;

// ================= Body: the Amfleet's section with a nose =================
// The nose in plan at each height: x of the middle and of the corner. It is faceted, with a crease at 77.6 in. Measured on 817 and 826
nose_z = [[28,994.3,989.3],[43,995.5,990.5],[49,996,991],[77.6,998,993.6],[134,989.9,987],[141,987,984.5],[145,984,981],[148.5,978,975],[151,968,965],[152,955,952]];
function nose_c(z) = lookup(z, [for (n=nose_z) [n[0],n[1]]]);
function nose_e(z) = lookup(z, [for (n=nose_z) [n[0],n[2]]]);
nose_y = 26;  nose_r = 5.5;                                        // the middle panel, as wide as the door; rounding of the corners
x_nose = 950;
// Outline in plan at height z (inches) for half width w, moved out by g, and sideways by d; in mm, one side
function nose_p(z, w, g, d) = let(r=min(nose_r, w), c=s(nose_c(z))+g, x=s(nose_e(z))+g, m=s(min(nose_y, w-r)), q=s(r))
  concat([[c,m]], [for (a=[0:15:90]) [x-q+q*cos(a), s(w)+d-q+q*sin(a)]], [[s(x_nose),s(w)+d]]);
function nose_w(z) = lookup(z, [for (p=sect) [p[1],p[0]]]);          // half width, right up to the top
function nose_n(z) = unit([2, nose_w(z-1)-nose_w(min(H,z+1))]);             // which way is out from the section: sideways, up
nose_h = concat([for (p=sect_c) p[1]], [43, 49, 77.6, 134, 141, 145]);
module nose(g=0, zb=s(z_sill)) intersection() {
  let(p=[for (z=nose_h) let(w=max(.1,nose_w(z)), n=nose_n(z)) for (q=nose_p(z, w, g, g*n[0]), k=[-1,1]) [q[0], k*max(.01,q[1]), s(z)+g*n[1]]]) hull() polyhedron(p, [[for (i=[0:len(p)-1]) i]]);
  translate([0,-50,zb]) cube([400,100,100]);
}
module body(g=0, zb=s(z_sill)) { along_mm([-g,s(x_nose)+.1]) sec(g, zb);  nose(g, zb); }
module inside(c=0) { along_mm([x_in-c,s(x_nose)+.1]) sec(-wall+c, zf);  nose(-wall+c, zf); }
module plan(c=0) let(y=s(halfw(z_sill))-wall-c, n=nose_p(z_sill, halfw(z_sill), -wall-c, -wall-c)) polygon(concat([[x_in+c,-y]], [for (i=[len(n)-1:-1:0]) [n[i][0],-n[i][1]]], n, [[x_in+c,y]]));

// ================= Shell =================
module door_shapes() { door_2d(); rbox(cab_door[0], cab_door[1], z_floor, 127, 5); }
module door_wins(g=0) offset(g) { door_win_2d(); rbox(925, 943.5, 85.5, 105, 4); }
module wins_2d(g=0) offset(g) { for (x=win_all) win_2d(x); rbox(half_x[0], half_x[1], win_z[0], win_z[1], 3.5); }
module glass_2d() { for (x=win_all) panes_2d(x); rbox(half_x[0]+1.3, half_x[1]-1.3, win_z[0]+1.3, win_z[1]-1.3, 2.2); }
module cab_win_2d(g=0) offset(g) rbox(cab_win[0], cab_win[1], cab_win[2], cab_win[3], 4);
module sign_glass_2d() rbox(75, 94, 91, 97.4, 1);                  // destination sign  [M]
module roof_light_2d(g=0) for (x=[[924,937],[15,28]]) offset(g) rbox(x[0], x[1], 135, 139.6, 1);       // over the doors  [M]
module vents_2d(g=0) for (v=vents) offset(delta=s(g)) rbox(v[0], v[1], 49, 67.5, .3);
module class_2d(g=0) if (hump) for (x=[[886,902],[52,68]]) offset(delta=s(g)) rbox(x[0], x[1], 117, 125.5, .3);    // small plates beside the doors  [M]
module one_plate(g) offset(delta=s(g)) rbox(plate[0], plate[1], plate[2], plate[3], .5);
module at_x(x, w=line) translate([s(x)-w/2,0]) square([w,60]);
module trim() {
  difference() {
    union() { along([44.5,914]) trims_2d();  along([3,x_shell-9]) roof_2d();  along([905,x_shell-9]) ribs_2d([133,135.9]); }
    both_sides() {
      offset(s(2.5)) door_shapes();  one_plate(1);  class_2d(1.2);  roof_light_2d(s(2));
      if (hump) for (v=vents, x=v) rbox(x-.75, x+.75, 48, 70, .1); else vents_2d(1);                                       // closed: only the joints are left  [M]
    }
    if (hump) grid_hump(.6);
  }
  intersection() {
    body(relief);
    union() {
      translate([-5,-50,0]) cube([5+s(2.6),100,100]);                                               // collar at the blind end
      both_sides() {
        roof_light_2d(line);
        offset(line) door_shapes();
        difference() { at_x(41.5); translate([0,s(129)]) square([20,50]); }
        difference() { at_x(916.5); translate([s(900),s(130)]) square([20,50]); }
        rbox(921.5, 949.5, 46.5, 50.2, .2);                                                         // sill below the cab end door
      }
      translate([s(x_shell)-line/2,-50,0]) cube([line,100,100]);                                    // edge of the nose
      translate([-5,-s(27),s(145)]) cube([5+s(255),s(54),20]);                                      // smooth roof under the pantograph
    }
  }
  for (j=[1:3], d=j==3 ? [0] : [0,-.12*(3-j)]) intersection() {                                     // these grow out in steps
    body(relief*j/3);
    translate([0,0,d]) { both_sides() { wins_2d(line);  one_plate(0);  class_2d();  if (!hump) vents_2d(); }  one_side(-1) cab_win_2d(line); }
  }
  intersection() { body(.6);  for (x=intakes, k=[-1,1]) side(k) translate([s(x-6.5),s(40),s(133.8)]) cube([s(13),20,s(9.4)]); }
}

// ---- Nose: everything here is drawn on the face, y to the right as seen from the car's own back ----
module on_face(g0, g1) intersection() { difference() { nose(g1); nose(g0); }  along([980,1010]) children(); }
module eng_win_2d(g=0) offset(g) rbox(-55, -30.5, 90.5, 110.5, 4);
module door_win2_2d(g=0) offset(g) rbox(-20.5, -5, 90.5, 110.5, 4);
module seams_2d() {
  for (y=[-26,0,26]) translate([s(y)-line/2,s(51)]) square([line,s(134-51)]);
  translate([-s(26)-line/2,s(134)-line/2]) square([s(52)+line,line]);
}
module nose_board_2d(g=0) offset(delta=g) rbox(35, 56, 94, 109, .8);                                 // number, lit from behind
module nose_add() {
  on_face(-1, .3) { eng_win_2d(line);  door_win2_2d(line);  nose_board_2d();  for (k=[-1,1]) translate([k*s(45),s(132)]) circle(d=s(9)); }
  difference() {                                                                                    // headlights: three lamps behind one glass
    translate([0,0,0]) along([965,988.6]) translate([0,s(144.9)]) rrect(s(45), s(9.6), s(2.5));
    along([987,990]) translate([0,s(145)]) rrect(s(39), s(6), s(1.6));
  }
  for (y=[-12.5,0,12.5]) translate([s(986),s(y),s(145)]) rotate([0,90,0]) cylinder(d=s(5.4), h=s(2.2), $fn=32);
  inch([992,1001], [-42,42], [z_sill,50]);                                                          // buffer beam
  for (k=[-1,1]) side(k) intersection() {                                                           // grab irons at the corners
    nose(.5);
    union() { translate([s(980)-.25,0,s(51)]) cube([.5,60,s(23)]);  for (z=[51,72.5]) translate([s(980)-.6,0,s(z)]) cube([1.2,60,s(1.6)]); }
  }
}
module nose_cut() {
  along([970,1010]) { eng_win_2d(-.05);  door_win2_2d(-.05); }
  on_face(-.35, 1) { difference() { seams_2d(); door_win2_2d(line); }  difference() { nose_board_2d(-.35); nose_board_2d(-.8); }  for (k=[-1,1]) translate([k*s(45),s(132)]) circle(d=s(5)); }
}

// ---- The housing that General Electric put on the roof for the resistors and the air intake ----
// Base on the shoulders of the roof, slanted sides, a slope at the front with mesh, and a flat peak. Measured on 880 and 856, from both
hump_s = [[132, 54.7, 775, 262], [168, 33, 702, 278], [171.5, .1, 698, 280]];                       // height, half width, front, rear  [M]
module grid_hump(g=0) hull() polyhedron([for (h=hump_s, k=[-1,1], x=[h[2]*s(1)+g, h[3]*s(1)-g]) [x, k*(s(h[1])+g), s(h[0])+(h[0]>150 ? g : 0)]], [[for (i=[0:11]) i]]);
function hump_y(z) = lookup(z, [for (h=hump_s) [h[0],h[1]]]);         // half width at a height
module sunk(g) difference() { children(); grid_hump(-g); }
module housing() difference() {
  grid_hump();
  for (k=[-1,1]) side(k) along([308,687]) scale(s(1)) for (z=[141.5:3.2:160])                       // louvers: each slat grows out at 45 degrees, to print without supports
    polygon([[hump_y(z)+2,z], [hump_y(z)-1.8,z], [hump_y(z+.6)-1.8,z+.6], [hump_y(z+1.75),z+1.75], [hump_y(z)+2,z+1.75]]);
  sunk(.45) difference() {                                                                          // mesh in the front, in seven panels
    inch([690,775], [-31,31], [154.5,165.5]);
    for (y=[-22.1:8.84:22.2]) inch([680,780], [y-1,y+1], [130,180]);
  }
  for (x=[[312,398],[406,492],[500,586],[594,680]]) sunk(.35) difference() {                        // grilles on top
    inch(x, [-26,26], [160,180]);
    for (a=[x[0]+5:5:x[1]-3]) inch([a,a+line/s(1)], [-30,30], [150,180]);
  }
}
// ---- Pantograph, folded: a deck with its insulators, and a flat frame that goes on their pegs, as on the M2 in the LIRR M3 project ----
pan_x = [55, 250];  pan_y = 22;  z_pad = 156;                      // [M][S]
pins  = [64, 241];                                                 // two pins on the pad go into holes in the deck
ins_x = [100, 215];  ins_y = 15;  z_ins = 172;                     // insulators; with the frame on them it comes to 14 ft 10 in, a figure from one weak source
deck_t = .8;
module on_roof() {
  inch([pan_x[0]+2,pan_x[1]-2], [-pan_y+2,pan_y-2], [149,z_pad]);
  for (x=pins) translate([s(x),0,s(z_pad)-1]) cylinder(d=1.6, h=1.7);
  if (hump) { housing();  hull() { inch([904,926], [-9,9], [150,151]); inch([912,918], [-6,6], [150,161]); } }      // wedge with the horn  [M]
  else for (k=[-1,1]) side(k) hull() { inch([922,940], [4,9], [149,153]); inch([937,940], [3.5,9.5], [149,156.5]); }     // horns  [M][S]
}
module insulator() {
  h = s(z_ins-z_pad)-deck_t;
  cylinder(d=1.5, h=h);
  for (i=[0:2]) translate([0,0,h*(.04+.31*i)]) { cylinder(d1=1.5, d2=2.7, h=.5); translate([0,0,.5]) cylinder(d=2.7, h=.2); translate([0,0,.7]) cylinder(d1=2.7, d2=1.5, h=.3); }
  cylinder(d=1.0, h=h+.8);                                         // peg
}
module pan_deck() difference() {
  union() {
    inch(pan_x, [-pan_y,pan_y], [0,deck_t/s(1)]);
    for (k=[-1,1], i=[0:3]) translate([s(pan_x[0]),k*(s(pan_y)-.25-i*.9)-.23,0]) cube([s(pan_x[1]-pan_x[0]),.46,deck_t+.3]);         // walkway
    for (x=ins_x, k=[-1,1]) translate([s(x),k*s(ins_y),deck_t]) insulator();
    translate([0,0,deck_t-.01]) { inch([120,165], [-7,7], [0,7]); inch([178,204], [-5,5], [0,5]); }  // air cylinder, springs
  }
  for (x=pins) translate([s(x),0,-1]) cylinder(d=1.9, h=3);
}
module bar2d(a, b, w=1) hull() for (p=[a,b]) translate(p*s(1)) circle(d=w, $fn=24);
module pan_frame() difference() {
  union() {
    linear_extrude(1.1) {
      for (k=[-1,1]) scale([1,k]) {
        bar2d([ins_x[0],ins_y], [ins_x[1],ins_y]);  bar2d([ins_x[0],ins_y], [84,8]);                 // base frame
        bar2d([165,8], [60,4], 1.2);                               // lower arm, to the knee
        bar2d([60,4], [240,24]);                                   // upper arm, wider toward the head
        for (x=ins_x) translate([s(x),s(ins_y)]) circle(d=2.6);
      }
      for (x=ins_x) bar2d([x,-ins_y], [x,ins_y]);
      bar2d([60,-5], [60,5], 1.8);  bar2d([165,-ins_y], [165,ins_y]);  bar2d([84,-8], [84,8]);
    }
    linear_extrude(1.6) for (k=[-1,1]) scale([1,k]) {              // head: two strips, with horns
      for (x=[235,246]) { bar2d([x,0], [x,28]); bar2d([x,28], [240.5,39]); }
      bar2d([235,24], [246,24]);
    }
  }
  for (x=ins_x, k=[-1,1]) translate([s(x),k*s(ins_y),-1]) cylinder(d=1.25, h=4);
}
module pantograph() { translate([-s(pan_x[0]),0,0]) pan_deck();  translate([-s(pan_x[0])+1,21,0]) pan_frame(); }
module extras(push=.05) { translate([0,0,s(z_pad)-push]) pan_deck();  translate([0,0,s(z_ins)-push-.02]) pan_frame(); }

// The vault ends over the cab: there it comes down toward the nose, 30 degrees too, because the roof does
module above(up=0) translate([0,0,up]) {
  along([-20,Lb+20]) above_2d();
  rotate([90,0,0]) linear_extrude(60, center=true) scale(s(1)) let(x0=985, z0=129, d=(z_crown+1-z0)/tan(rise)) polygon([[x0-d,z_crown+1],[x0-d,175],[x0+40,175],[x0+40,z0-40*tan(rise)]]);
}
rack_x = [[108, 896]];
fins   = [228, 308, 388, 479, 570, 650, 730, 810];
module shell() difference() {
  union() {
    difference() {
      union() { body();  trim();  nose_add();  on_roof(); }
      cavity();
      difference() { both_sides() wins_2d(); body(-relief, 0); }                                    // window frames, sunk; the glass is right through
      both_sides() { glass_2d();  door_shapes(); }
      one_side(-1) cab_win_2d(-.05);
      nose_cut();
      difference() { both_sides() { sign_glass_2d();  roof_light_2d(-.15); }  body(-.1, 0); }
      if (!hump) difference() {                                                                     // panes and mesh of the air outlets
        both_sides() for (v=vents, a=[0,1], b=[0,1]) let(w=(v[1]-v[0])/2) difference() {
          rbox(v[0]+2+a*w, v[0]+w-2+a*w, 51+b*8.4, 57.4+b*8.4, .2);
          for (i=[1:3]) translate([0,s(51+b*8.4+i*2.2)-.2]) square([400,.4]);
        }
        body(-.05, 0);
      }
      end_cut();
      along_mm([-5,5]) end_win_2d();
      along_mm([-5,.35]) ring(line) end_door_2d();
      difference() { for (x=intakes, j=[-1.5:1.5]) translate([s(x)+j*.8-.2,-30,s(135)]) cube([.4,60,s(7)]); body(.15); }       // mesh of the air intakes
    }
    end_trim();
    difference() {                                                                                  // sunk door leaves
      intersection() { body(-.5, zf+e); both_sides() offset(.15) door_shapes(); }
      body(-1.6, 0);
      both_sides() door_wins(line/2);
    }
    difference() {                                                                                  // rubber frame around the window in the door
      intersection() { body(-.25); both_sides() difference() { door_wins(line); door_wins(); } }
      body(-1, 0);
    }
    for (x=x_scr, k=[-1,1]) translate([s(x),k*(s(halfw(z_floor))-.1),zf-.4]) cube([s(door_w),1.0,.8], center=true);   // door sills
    ceiling();
    mounts();
  }
  screw_holes();
}

// ================= Chassis =================
// Underfloor equipment, measured: as built, the right side on 817 and the left on 826; rebuilt, the left side on 880. The right side of the rebuilt car
// is taken to be as it was. Boxes that reach in among the wheels are cut short: a model truck has to swing.   docs/chassis_labels names them
module panel(k, x, zb, zt=38) ebox(k, [x[0]+1,x[1]-1], [46,48.3], zb+2, zt);
module box_panels(k, x, zb, n) { ebox(k, x, [18,47], zb);  w=(x[1]-x[0])/n;  for (i=[0:n-1]) panel(k, [x[0]+i*w,x[0]+(i+1)*w], zb); }
module vent_row(k, x, z, n=8) let(w=(x[1]-x[0])/n) for (i=[0:n-1]) ebox(k, [x[0]+i*w,x[0]+(i+.62)*w], [47.5,49.4], z, z+5);
module fan(k, x, zb) { ebox(k, x, [16,44], zb);  for (p=[x[0],x[1]-3]) ebox(k, [p,p+3], [40,48.5], zb);                       // screen in a frame
  side(k) hull() { inch(x, [47,48.5], [zb,zb+2.5]); inch(x, [40,44], [zb,zb+9]); }  ebox(k, x, [40,48.5], 36); }
module equipment() {
  inch([250,742], [-12,12], [31,z_cbi+.5]);                                                         // center spine: stiffens the floor
  inch([452,540], [-20,20], [14,z_cbi+.5]);                                                         // main transformer, under the middle of the car  [D]
  // right
  box_panels(-1, [217,256], 13, 2);
  box_panels(-1, [267,385], 14, 2);
  box_panels(-1, [423,458], 15, 1);
  ebox(-1, [487,494], [30,46], 22);
  box_panels(-1, [515,610], 13, 2);  vent_row(-1, [522,604], 17, 9);
  box_panels(-1, [625,639], 13, 1);  box_panels(-1, [639,713], 13, 1);  box_panels(-1, [713,762], 13, 1);  vent_row(-1, [644,708], 17, 7);
  if (hump) left_rebuilt(); else left_built();
}
module left_built() {
  ebox(1, [739,756], [20,47], 13);
  box_panels(1, [694,737], 13, 4);
  box_panels(1, [665,688], 12, 1);
  ebox(1, [631,663], [18,40], 14);  ebox(1, [636,656], [38,45], 15, 34);                            // switch box in an open bay
  box_panels(1, [592,630], 12, 1);
  box_panels(1, [470,589], 12, 3);
  ebox(1, [430,457], [18,47], 12);  panel(1, [430,457], 12);  fan(1, [388,431], 12);
  fan(1, [289,354], 12);
  tank(1, [212,264], 38, 28, 13);
}
module left_rebuilt() {
  box_panels(1, [682,735], 12, 2);  for (x=[684:7:730]) ebox(1, [x,x+2], [48,50], 14, 38);
  box_panels(1, [608,677], 12, 1);
  box_panels(1, [520,606], 12, 2);
  ebox(1, [446,490], [22,42], 24);
  box_panels(1, [352,417], 12, 1);  for (x=[357:8:410]) ebox(1, [x,x+3], [48,50], 14, 38);
  pipe(1, [300,356], 40, 30, 5);  pipe(1, [300,356], 40, 19, 5);
  box_panels(1, [248,300], 12, 1);
  tank(1, [211,246], 38, 27, 12);
}
// ---- Trucks: General Steel's General 70. Its bolster, springs, and anchor rods hang from the body, like the Amfleet's; the frame is outside the wheels ----
// Both trucks have the brackets of the anchor rods toward the blind end [P], so they are not mirrored
module at_truck(i) translate([s(trucks[i]),0,0]) children();
y_spr = 46;                                                        // [D]
module truck_gear() {
  bolster();
  for (k=[-1,1]) side(k) {
    hull() { inch([-10,10], [35,50], [21.5,27]); inch([-7,7], [38,51], [21.5,33]); }                 // end of the bolster
    translate([0,s(y_spr),s(28.5)]) cylinder(d1=s(20), d2=s(18), h=s(3.6));
    translate([0,s(y_spr),s(29)]) cylinder(d=s(13), h=z_cb-s(29)+.2);                                // coil spring
    for (i=[0:3]) translate([0,s(y_spr),s(32+i*3)]) { cylinder(d1=s(13), d2=s(16), h=s(.9)); translate([0,0,s(.9)]) cylinder(d=s(16), h=s(.6)); translate([0,0,s(1.5)]) cylinder(d1=s(16), d2=s(13), h=s(.9)); }
    difference() {                                                                                  // V bracket with its opening. It leans out at the top, to print without supports
      union() {
        hull() { inch([-55,-19], [49,53.8], [42,z_cbi+.5]); inch([-51,-20], [53.8,57.5], [36.8,37.8]); }
        hull() { inch([-51,-20], [53.8,57.5], [36.8,37.8]); inch([-33,-24], [53.8,58], [16.5,24]); }
      }
      hull() { for (x=[-44,-29]) translate([s(x),0,s(37)]) rotate([-90,0,0]) cylinder(d=s(5), h=60, $fn=24); translate([s(-30),0,s(28)]) rotate([-90,0,0]) cylinder(d=s(4), h=60, $fn=24); }
    }
    inch([-55,-19], [44,52.5], [40,z_cbi+.5]);                                                        // its foot under the sill
    lying([-33,-24], 56, z_rod, 7);                                                                 // anchor rod
    bar([-28,56,z_rod], [4,53,z_rod+1], 1.2);
    inch([-1,9], [48,55.2], [17.5,27]);                                                             // its lug on the bolster
  }
}
module end_skirt_2d() intersection() {                                                              // below the door at the cab end, rising to the nose  [M]
  scale(s(1)) polygon([[912,60],[912,42],[915,34],[920,29.5],[931,29.5],[989,41],[989,60]]);
  square([400,s(z_sill)-gap_sk]);
}
module skirts() {
  difference() {
    intersection() {
      union() { along_mm([0,60]) sec(0, 0);  difference() { body(0, 0); cube([500,200,300], center=true); } }
      both_sides() { skirt_2d(true);  end_skirt_2d(); }
      for (k=[-1,1]) side(k) translate([0,s(49.6),0]) cube([400,10,40]);
    }
    for (k=[-1,1]) side(k) difference() { translate([s(door_x+16),0,0]) cube([.4,60,60]); along_mm([-1,60]) sec(-.3, 0); }           // trap door joint
  }
  for (k=[-1,1]) side(k) {
    intersection() { union() { inch([8,64], [49.6,70], [40,z_cbi+1]);  inch([916,975], [48,70], [38,z_cbi+1]); }  linear_extrude(60) plan(clr); }      // ties them to the floor
    for (x=[[4.5,16],[910,920.5]]) { for (p=x) bar([p,53,33+(p==910?6:0)], [p,53,17.5], 1.0);  bar([x[0],53,17.5], [x[1],53,17.5], 1.0); }              // steps
    inch([9,17], [19.5,27], [32,z_cbi+.5]);                                                         // sockets at the blind end
  }
  pilot();
}
module pilot() {
  intersection() {
    union() {
      for (k=[-1,1]) side(k) {
        translate([s(977),0,0]) rotate([90,0,90]) linear_extrude(1.35) scale(s(1)) polygon([[20,50],[20,6],[38,6],[38,10],[48,17],[55,24],[55,41],[50,41],[50,50]]);
        hull() { inch([955,980], [44,49], [40,z_cbi+.5]);  inch([972,980], [44,49], [19,30]); }     // wing behind it
        for (y=[38.5,46,53.5]) translate([s(980),s(y),s(36)]) rotate([0,90,0]) cylinder(d=s(6.6), h=s(4.6), $fn=32);                // two white lights and a red one
      }
      inch([977,981.6], [-36,36], [6,10]);                                                          // tie bar
    }
    union() { translate([0,-50,0]) cube([400,100,s(z_sill)-gap_sk]);  linear_extrude(60) plan(clr); }
  }
}

// The frame, joined to the Amfleet's inner one by arms between the wheels. The inner one carries the axles, as there: so both take the same wheels.
// metal: with slots from below for the points of bought axles
fr_y = 11.1;                                                       // inside of the frame, mm: clear of the screws in the wheels
module outer_2d() intersection() {                                                                  // cast frame, arched over the axle boxes
  mx() scale(s(1)) polygon([[-.1,19.5],[26,19.5],[39.5,33.5],[59,33.5],[62.5,30],[62.5,23.5],[41,23.5],[33,12],[-.1,12]]);
  translate([-50,0]) square([100,z_piv]);
}
module equalizer_2d() mx() for (p=[[[57,26.5],[46.5,26.5]],[[46.5,26.5],[41,21]],[[41,21],[36,12.5]],[[36,12.5],[29,9]],[[29,9],[0,9]]]) hull() for (q=p) translate(q*s(1)) circle(d=s(7.4), $fn=32);
module truck(jd=journal_d, grip=clip_grip, land=.25) {
  metal = jd < 3;  w = metal ? 15.5 : 12;
  truck_core(jd, grip, land);
  for (k=[-1,1]) side(k) difference() {
    union() {
      translate([0,fr_y+.8,0]) rotate([90,0,0]) linear_extrude(.8) outer_2d();
      translate([0,fr_y+1.35,0]) rotate([90,0,0]) linear_extrude(.95) equalizer_2d();
      mx() {
        translate([xa-s(w)/2,fr_y,s(11.5)]) cube([s(w),1.35,s(18)]);                                // axle box, with its cap
        if (!metal) translate([xa,fr_y,s(18)]) rotate([-90,0,0]) cylinder(d1=s(10), d2=s(8), h=1.8);
        translate([s(28.7),fr_y+.6,s(9)]) { cylinder(d=s(8), h=s(12)); for (i=[0:2]) translate([0,0,s(3.6+2.8*i)]) cylinder(d1=s(8), d2=s(10.4), h=s(1.2)); for (i=[0:2]) translate([0,0,s(4.8+2.8*i)]) cylinder(d1=s(10.4), d2=s(8), h=s(1.2)); }     // spring
      }
      translate([-4.4,tr_y-1.2,s(12)]) cube([8.8,fr_y-tr_y+1.4,s(7.5)]);                            // arms
    }
    if (metal) mx() hull() for (z=[-3,wheel_d/2+.15]) translate([xa,fr_y-.5,z]) rotate([-90,0,0]) cylinder(d=metal_d+.45, h=4, $fn=32);
  }
}

// ================= Interior =================
// Two seats on each side of the aisle, 76 as built and 72 after the rebuilding. No floor plan was found: 19 rows are one at the half window and two at
// each of the others. What fills the rest is a guess: restrooms at the blind end as on the Amfleet, lockers behind the cab
row0  = 107;
rows  = hump ? 18 : 19;
pitch = hump ? 43 : 41;
x_bulk = 905;                                                      // between the seats and the vestibule at the cab end
module furniture() {
  cross_wall(x_blk, 14.5);  cross_wall(x_bulk, 14.5);
  for (i=[0:rows-1], k=[-1,1]) bench(row0+i*pitch, k);
  for (k=[-1,1]) restroom(k, [x_blk,row0-4]);
  closet(1, [879,x_bulk]);  baggage(-1, [879,x_bulk]);
  cab();
}
module cab() {                                                     // the engineer sits at the right; the passage to the next train is in the middle
  cross_wall(952.5, 15);
  at_floor() side(-1) {
    difference() {                                                 // desk
      hull() { inch([973,988], [17,58], [0,30]);  inch([976,988], [17,58], [0,37]); }
      for (y=[24,34,44]) translate([s(975.2),s(y),s(33.5)]) sphere(d=s(5), $fn=24);
    }
    inch([979,988], [30,50], [30,39.5]);                           // instruments
    translate([s(963),s(42),0]) { cylinder(d=s(9), h=s(12));  translate([0,0,s(9)]) cylinder(d1=s(9), d2=s(17), h=s(6));  translate([-s(8.5),-s(8.5),s(14.9)]) cube([s(15),s(17),s(4)]);  translate([-s(8.5),-s(8.5),s(15)]) cube([s(3.2),s(17),s(22)]); }   // seat
  }
  closet(1, [962,988]);
}

// ---- Output ----
module the_running() if (pre=="" || fresh=="running") running(); else import(str(pre, "/running_", rolling, gear, ".nef3"));
if (part=="pantograph") pantograph();
else if (part=="check_extras") intersection() { the_shell(); extras(push); }
push = -.01;
