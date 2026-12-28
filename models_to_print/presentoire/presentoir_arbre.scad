// Présentoir organique pour des pendentifs percés, sans leurs attaches.
// Deux pièces principales : SOCLE + TRONC percé, plus des tiges traversantes imprimées à part.
// Chaque cheville porte une paire de pendentifs de chaque côté du présentoir.
// Impression sans support : tronc couché à plat, socle à plat.
// Rendu F6 : moteur Manifold recommandé (Préférences > Avancé).
//
// part = "assembly" : présentoir monté
//        "demo"     : présentoir + pendentifs d'exemple
//        "trunk"    : tronc seul, orienté pour l'impression
//        "base"     : socle seul, orienté pour l'impression
//        "check"    : intersection entre pendentifs et présentoir (doit être vide)
part = "assembly"; // [assembly, demo, trunk, base, pins, check]

/* [Pendentifs] */
pairs_min   = 40;  // capacité minimale visée
charm_d     = 26;  // encombrement maximal estimé d'un pendentif (photo avec règle)
hole_d      = 5.5; // trou minimum estimé ; vérifier qu'il est traversant
pin_d       = 3.0; // tige traversante, plus fine que les trous
charm_t     = 2.8; // épaisseur estimée d'un pendentif
pair_pitch  = 27;  // entraxe des chevilles le long d'une branche
pin_out     = 8;   // longueur de tige libre de chaque côté
socket_d    = 3.4; // diamètre des trous dans les branches
charm_gap   = 1.5; // jeu entre les pendentifs empilés sur une cheville

/* [Plateau d'impression] */
bed        = [200, 200]; // zone imprimable des profils Orca
bed_margin = 3;

/* [Tronc] */
w_trunk_bot = 22;   // largeur au pied
w_trunk_top = 7;
t_trunk_bot = 11;   // épaisseur bombée au pied
t_trunk_top = 6.5;
sway        = 4;    // ondulation du tronc
root_spread = 9;    // évasement des racines de chaque côté
root_h      = 20;

/* [Branches] */
first_level   = 22;   // hauteur de la première branche
rise          = 11;   // montée de chaque branche depuis le tronc
rise_k        = 10;   // longueur caractéristique de la courbe de montée
rise_var      = 0.12; // variation aléatoire de la montée (aspect naturel)
max_slope     = 0.3;  // pente maximale sous la paire la plus proche du tronc
w_branch_root = 15;
w_branch      = 7.6;
w_branch_tip  = 4.4;  // crosse après le dernier perçage
t_branch      = 5.5;  // épaisseur des branches
root_blend    = 16;   // longueur du raccord renforcé depuis l'axe du tronc
socket_wall   = 1.8;  // paroi radiale autour des trous, sur toute la profondeur
hook_r        = 3.5;  // crosse relevée en bout de branche
bud_d         = 5.5;  // bourgeon terminal
crown_taper   = 0.5;  // rétrécissement de la couronne vers le haut
crown_pow     = 2.2;
base_taper    = 0.12; // raccourcissement des branches basses
seed          = 7;

/* [Socle] */
base_a  = 80;   // demi-axe dans le plan de l'arbre
base_b  = 60;   // demi-axe avant/arrière
plate_h = 6;
edge_r  = 3;
stump_r = 20;   // rayon du dessus de la souche
stump_h = 22;
flare_r = 50;   // rayon du pied de la souche
n_roots = 6;

/* [Emboîtement] */
tenon_w   = 14;
tenon_t   = 10;
tenon_len = 14;
clearance = 0.2;  // jeu par côté
chamfer   = 0.8;
foot_comp = 0.4;  // chanfrein en pied du tenon (patte d'éléphant)

$fn = 20;

// ---------- valeurs dérivées ----------
socket_outer = socket_d + 2 * socket_wall;
tip_top   = hook_r + bud_d / 2;
tip_prot  = tip_top - w_branch_tip / 2;
sp        = charm_d + tip_prot + 2.5;  // dégagement vertical des pendentifs
y_lim     = bed[1] - 2 * bed_margin - tenon_len;      // hauteur imprimable au-dessus de l'épaulement
rise_max  = rise * (1 + rise_var);
n_levels  = floor((y_lim - first_level - rise_max - tip_top) / (sp / 2)) + 1;
y_last    = first_level + (n_levels - 1) * sp / 2;
trunk_top = y_last + rise + 2;
crown_top = trunk_top + 8 + 4.5 / 2;
W_max     = bed[0] / 2 - bed_margin - tip_top;
rv        = rands(-1, 1, 64, seed);

function clamp(x, a, b) = min(max(x, a), b);
function lerp(a, b, t) = a + (b - a) * t;
function smooth(t) = t * t * (3 - 2 * t);
function vsum(v, i = 0) = i < len(v) ? v[i] + vsum(v, i + 1) : 0;

// tronc
function xc(y)    = sway * sin(300 * clamp(y / trunk_top, 0, 1));
function tr_w(y)  = lerp(w_trunk_bot, w_trunk_top, pow(clamp(y / trunk_top, 0, 1), 0.8));
function tr_t(y)  = lerp(t_trunk_bot, t_trunk_top, clamp(y / trunk_top, 0, 1));
function tr_hw(y) = tr_w(y) / 2 + root_spread * max(0, 1 - y / root_h);

// branches : niveau i, abscisse curviligne u depuis l'axe du tronc
function L_y(i)    = first_level + i * sp / 2;
function L_s(i)    = i % 2 == 0 ? -1 : 1;
function L_f(i)    = n_levels > 1 ? i / (n_levels - 1) : 0;
function L_tip(i)  = W_max * (1 - crown_taper * pow(L_f(i), crown_pow)) * (1 - base_taper * pow(1 - L_f(i), 3));
function L_rise(i) = rise * (1 + rise_var * rv[i]);
function L_x0(i)   = xc(L_y(i));
function L_len(i)  = L_tip(i) - L_s(i) * L_x0(i);
function bx(i, u)   = L_x0(i) + L_s(i) * u;
function by(i, u)   = L_y(i) + L_rise(i) * (1 - exp(-u / rise_k));
function blend(u)   = smooth(clamp(u / root_blend, 0, 1));
function bw(i, u)   = lerp(w_branch_root, lerp(w_branch, socket_outer, u / L_len(i)), blend(u));
function bt(i, u)   = lerp(tr_t(L_y(i)), t_branch, blend(u));

// emplacements des chevilles : marge pour dégager le tronc et le bout de branche
function u_slope(i) = rise_k * ln(L_rise(i) / (rise_k * max_slope));
function u_trunk(i) = tr_hw(L_y(i)) + abs(xc(L_y(i)) - L_x0(i)) + charm_d / 2 + 2;
function u_min(i)   = max(u_slope(i), u_trunk(i));
function u_max(i)   = L_len(i) - 2;
function n_slots(i) = max(0, floor((u_max(i) - u_min(i)) / pair_pitch) + 1);
function slot_u(i, k) = u_max(i) - k * pair_pitch;

slots = [for (i = [0 : n_levels - 1]) n_slots(i)];
// Chaque emplacement porte une paire sur chacune des deux faces.
total = 2 * vsum(slots);
trunk_ext = [2 * (W_max + tip_top), tenon_len + max(y_last + rise_max + tip_top, crown_top)];

echo(str("Capacité : ", total, " paires (minimum ", pairs_min, ") ; chevilles par branche : ", slots,
         " ; branches : ", n_levels, " ; écart vertical par côté : ", sp, " mm",
         " ; tronc à plat max : ", trunk_ext, " mm"));
assert(hole_d > pin_d + 0.5, "Le trou du pendentif doit être plus grand que la tige");
assert(total >= pairs_min, str("Capacité insuffisante : ", total, " paires"));
assert(trunk_ext[0] <= bed[0] - 2 * bed_margin && trunk_ext[1] <= bed[1] - 2 * bed_margin,
       "Le tronc ne tient pas sur le plateau");
assert(u_slope(0) > 0 && min(slots) > 0, "Branche sans emplacement");

// ---------- primitives organiques ----------
// demi-ellipsoïde posé sur z = 0 : profil bombé imprimable sans support
module hemi() rotate_extrude($fn = 16) intersection() { circle(1, $fn = 16); square(1); }
module node(p) translate([p[0], p[1], 0]) scale([p[2] / 2, p[2] / 2, p[3]]) hemi();
module chain(pts) for (j = [0 : len(pts) - 2]) hull() { node(pts[j]); node(pts[j + 1]); }

// ---------- tronc ----------
module trunk_body() {
    chain([for (y = concat([for (y = [-3 : 4 : trunk_top - 1]) y], [trunk_top]))
           [xc(y), y, tr_w(y), tr_t(y)]]);
    for (s = [-1, 1]) chain([
        [xc(root_h), root_h, tr_w(root_h), tr_t(root_h)],
        [s * (w_trunk_bot / 2 + 1), 7, 10, t_trunk_bot * 0.85],
        [s * (w_trunk_bot / 2 + root_spread - 3), 3, 6, t_trunk_bot * 0.55]]);
    // couronne
    xt = xc(trunk_top);
    chain([[xt, trunk_top, w_trunk_top, t_trunk_top], [xt + 1, trunk_top + 6, bud_d, t_trunk_top]]);
    for (s = [-1, 1]) {
        chain([[xc(trunk_top - 2), trunk_top - 2, 5, t_branch], [xt + s * 8, trunk_top + 8, 4, t_branch * 0.9]]);
        node([xt + s * 8, trunk_top + 8, 4.5, t_branch]);
    }
}

function b_us(i) = let(L = L_len(i))
    concat([0, 1.5, 3, 5, 7.5, 10, 13, 17], [for (u = [22 : 5 : L - 2]) u], [L]);

module branch(i) {
    s = L_s(i);
    L = L_len(i);
    tip = [bx(i, L), by(i, L)];
    hook = [for (a = [22.5 : 22.5 : 90])
            [tip[0] + s * hook_r * sin(a), tip[1] + hook_r * (1 - cos(a)), w_branch_tip, t_branch]];
    chain(concat([for (u = b_us(i)) [bx(i, u), by(i, u), bw(i, u), bt(i, u)]], hook));
    node([tip[0] + s * hook_r, tip[1] + hook_r, bud_d, t_branch * 1.05]);
    // Le profil bombé seul s'amincit jusqu'à ouvrir les perçages sur le dessus.
    for (k = [0 : n_slots(i) - 1]) let(u = slot_u(i, k))
        translate([bx(i, u), by(i, u), 0])
            cylinder(d = socket_outer, h = t_branch, $fn = 40);
}

module tenon() hull() {
    translate([-tenon_w / 2, -tenon_len + chamfer, foot_comp])
        cube([tenon_w, tenon_len - chamfer + 0.01, tenon_t - foot_comp]);
    translate([-tenon_w / 2 + chamfer, -tenon_len, foot_comp])
        cube([tenon_w - 2 * chamfer, tenon_len + 0.01, tenon_t - foot_comp]);
    translate([-tenon_w / 2 + foot_comp, -tenon_len + chamfer, 0])
        cube([tenon_w - 2 * foot_comp, tenon_len - chamfer + 0.01, foot_comp]);
}

module trunk_piece() {
    difference() {
        intersection() {
            union() {
                trunk_body();
                for (i = [0 : n_levels - 1]) branch(i);
            }
            translate([-bed[0], 0, -1]) cube([2 * bed[0], 2 * bed[1], 50]);
        }
        for (i = [0 : n_levels - 1], k = [0 : n_slots(i) - 1])
            translate([bx(i, slot_u(i, k)), by(i, slot_u(i, k)), -1])
                cylinder(d = socket_d, h = 20);
    }
    tenon();
}

// ---------- socle ----------
function surf(r) = r <= stump_r ? stump_h : r >= flare_r ? plate_h
    : plate_h + (stump_h - plate_h) * smooth((flare_r - r) / (flare_r - stump_r));
function ell_r(a) = 1 / sqrt(pow(cos(a) / base_a, 2) + pow(sin(a) / base_b, 2));

module plate() scale([1, base_b / base_a, 1]) rotate_extrude($fn = 128)
    polygon(concat([[0, 0], [base_a, 0]],
                   [for (a = [0 : 10 : 90]) [base_a - edge_r + edge_r * cos(a), plate_h - edge_r + edge_r * sin(a)]],
                   [[0, plate_h]]));

module mound() rotate_extrude($fn = 96)
    polygon(concat([[0, 0], [flare_r + 0.5, 0], [flare_r + 0.5, plate_h - 0.5]],
                   [for (r = [flare_r : -1.5 : stump_r + 0.1]) [r, surf(r)]],
                   [[stump_r, stump_h], [0, stump_h]]));

module root_node(p) translate([p[0], p[1], 0]) {
    cylinder(d = p[2], h = p[3] - 0.35 * p[2]);
    translate([0, 0, p[3] - 0.35 * p[2]]) scale([1, 1, 0.7]) sphere(d = p[2]);
}

module root(a0, curl) {
    r0 = stump_r - 4;
    re = 0.85 * ell_r(a0);
    pts = [for (j = [0 : 6]) let(f = j / 6, r = lerp(r0, re, f), a = a0 + curl * pow(f, 1.5))
           [r * cos(a), r * sin(a), lerp(9, 3, f), min(stump_h - 0.5, surf(r) + lerp(4, 0.8, f))]];
    for (j = [0 : len(pts) - 2]) hull() { root_node(pts[j]); root_node(pts[j + 1]); }
}

module mortise() {
    mw = tenon_w + 2 * clearance;
    mt = tenon_t + 2 * clearance;
    translate([-mw / 2, -mt / 2, stump_h - tenon_len - 1]) cube([mw, mt, tenon_len + 2]);
    translate([0, 0, stump_h - chamfer])
        linear_extrude(chamfer + 0.01, scale = [(mw + 2 * chamfer) / mw, (mt + 2 * chamfer) / mt])
            square([mw, mt], center = true);
}

module base_piece() difference() {
    union() {
        plate();
        mound();
        for (j = [0 : n_roots - 1]) root(360 / n_roots * j + 30 + 8 * rv[40 + j], 14 * rv[50 + j]);
    }
    mortise();
}

// ---------- assemblage et pendentifs d'exemple ----------
module trunk_asm() translate([0, tenon_t / 2, stump_h]) rotate([90, 0, 0]) trunk_piece();

module flower_shape() {
    union() {
        circle(d = 12);
        for (a = [0 : 60 : 300]) rotate(a) translate([7, 0]) circle(d = 10);
    }
}

module rod_local(i, k) {
    u = slot_u(i, k);
    translate([bx(i, u), by(i, u), bt(i, u) / 2])
        cylinder(d = pin_d, h = bt(i, u) + 2 * pin_out, center = true);
}

module rods_asm() translate([0, tenon_t / 2, stump_h]) rotate([90, 0, 0])
    for (i = [0 : n_levels - 1], k = [0 : n_slots(i) - 1]) rod_local(i, k);

module print_rods() for (n = [0 : vsum(slots) - 1])
    translate([(n % 6) * 7, floor(n / 6) * 7, 0])
        cylinder(d = pin_d, h = t_branch + 2 * pin_out);

module charm_shape(style) {
    if (style == 0) {
        difference() {
            translate([5, -2]) flower_shape();
            circle(d = hole_d);
        }
    } else if (style == 1) {
        difference() { circle(d = charm_d); circle(d = hole_d); }
    } else {
        difference() {
            offset(r = 2) offset(r = -2) polygon([[-11, -8], [11, -8], [0, 11]]);
            scale([0.75, 1.2]) circle(d = hole_d);
        }
    }
}

module charm(style) linear_extrude(charm_t) charm_shape(style);

module charm_pair(i, k, side) {
    u = slot_u(i, k);
    x = bx(i, u);
    y = by(i, u);
    z0 = bt(i, u) / 2;
    style = (i + k) % 3;
    for (n = [0 : 1]) {
        if (side > 0)
            translate([x, y, z0 + bt(i, u) / 2 + charm_gap + n * (charm_t + charm_gap)])
                charm(style);
        else
            translate([x, y, z0 - bt(i, u) / 2 - charm_gap - (n + 1) * charm_t - n * charm_gap])
                charm(style);
    }
}

module charms_local() for (i = [0 : n_levels - 1], k = [0 : n_slots(i) - 1], side = [-1, 1])
    charm_pair(i, k, side);

module charms_asm() translate([0, tenon_t / 2, stump_h]) rotate([90, 0, 0]) charms_local();

if (part == "assembly") {
    color("BurlyWood") base_piece();
    color("SaddleBrown") trunk_asm();
} else if (part == "demo") {
    color("BurlyWood") base_piece();
    color("SaddleBrown") trunk_asm();
    color("SaddleBrown") rods_asm();
    color("HotPink") charms_asm();
} else if (part == "trunk") {
    translate([0, tenon_len, 0]) trunk_piece();
} else if (part == "base") {
    base_piece();
} else if (part == "pins") {
    print_rods();
} else if (part == "check") {
    intersection() {
        union() { base_piece(); trunk_asm(); rods_asm(); }
        charms_asm();
    }
}
