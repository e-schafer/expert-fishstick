// =====================================================================
//  Éjecteur à lame flottante pour Ender 5 Pro (Klipper)
//  Lame indépendante de la tête, guidée sur un rail MGN12 fixé au bâti,
//  entraînée par le moteur d'extrudeur d'origine (courroie GT2).
//
//  Repère (mm) :
//    x = 0 : bord gauche du verre      y = 0 : bord avant du verre
//    z = 0 : dessus du verre au moment du raclage (patins soulevés de `soulevement`)
//  La lame avance vers -Y (vers l'avant) : elle pousse tout hors du plateau.
//
//  Export d'une pièce (orientation d'impression, posée en z = 0) :
//    openscad -D 'piece="etrier"' -o ../stl/lame/etrier.stl lame_ejecteur.scad
//  Pièces : patin (segment = 1..n), etrier, butee, plaque_chariot,
//           support_moteur, support_renvoi, support_fin_course
//  Vues   : assemblage (etat = raclage | parc | depart), dessus, coupe
// =====================================================================

/* [Sélection] */
piece = "assemblage"; // [assemblage, dessus, coupe, patin, etrier, butee, plaque_chariot, support_moteur, support_renvoi, support_fin_course]
// Segment de patin exporté (1 = côté guidage)
segment = 1;
etat = "raclage"; // [raclage, parc, depart]
// Côté du guidage (droite = tout en miroir, pièces comprises)
cote = "gauche"; // [gauche, droite]
// Position de l'arête dans l'état « raclage » (Y verre)
y_raclage = 90;
etiquettes = true;

/* [Relevés machine : À MESURER avant impression] */
verre_x = 235;
verre_y = 235;
verre_ep = 4;
// Position machine (Klipper) du coin avant gauche du verre
verre_x0_machine = -7.5;
verre_y0_machine = -7.5;
// Bord gauche du verre -> face intérieure des montants gauches
ecart_cote = 60;
// Montants 2040 : largeur en X, profondeur en Y
montant_x = 20;
montant_y = 40;
// Bord avant du verre -> face arrière du montant avant gauche
ecart_avant = 45;
// Entre montant avant et montant arrière (= longueur du longeron)
longeron_l = 350;
// Z machine où le premier patin touche le verre (LAME_CONTACT)
z_touche = 100;
z_max_machine = 300;

/* [Patins] */
n_segments = 2;
// Débord de la lame de chaque côté du verre
debord = 5;
jeu_segments = 0.6;
// Joint oblique entre segments (0 = droit)
angle_joint = 30;
h_corps = 20;
p_corps = 30;
// Inclinaison de la face avant (depuis la verticale, vers l'arrière)
angle_face = 30;
l_tige = 15;
l_aile = 21;
h_aile = 7;
// Poche de lest ouverte sur le dessus (fer plat 10 mm, tige M8, grenaille…)
lest_l = 10.4;
lest_p = 24;
lest_marge = 8;

/* [Étriers] */
jeu = 0.3;
ep_levre = 4;
ep_paroi = 4;
ep_plafond = 6;
// Débattement vertical libre du patin dans l'étrier
course = 8;
// Soulèvement des patins pendant le raclage (patin porté par son poids)
soulevement = 3;
chanfrein_entree = 1;

/* [Course et zone] */
// Dos de l'ensemble -> bord avant du verre, au parc
marge_avant = 5;
// Dos de l'ensemble -> bord arrière du verre, au départ
marge_arriere = 3;
// Marge entre l'arête au départ et la limite de zone éjectable
marge_zone = 5;
pos_min = -3;

/* [Guidage et chariot] */
profil = 20;
ep_plaque = 8;
rail_w = 12;
rail_h = 8;
chariot_w = 27;
chariot_l = 45.4;
chariot_h = 13;
chariot_h1 = 3;
chariot_entraxe = 20;
plaque_demi_y = 23;
// Décalage du chariot vers l'arrière par rapport à l'axe du bras
dy_chariot = 3;
jeu_butee = 0.3;
ep_butee = 8;
aile_butee = 16;
ep_aile_butee = 6;
z_butee_bas = 2;

/* [Entraînement] */
dents_poulie = 20;
pas_courroie = 2;
largeur_courroie = 6;
// Dessous de la plaque de chariot -> axe de la courroie
dz_courroie = 7;
// Face extérieure des montants -> brin intérieur de la courroie
ecart_brin = 20;
pince_l = 30;
pince_x = 14;
fente_pince = 1.5;
nema = 42.3;
nema_l = 40;
nema_entraxe = 31;
nema_centrage = 22.5;
ep_etagere = 6;
// Dessus de l'étagère moteur -> axe de la courroie
dz_etagere = 12;
ep_support = 5;

/* [Fins de course] */
came_l = 24;
came_meplat = 14;
came_ep = 4;
// Décalage de la came vers l'arrière par rapport au chariot
dy_came = 8;
ep_fc = 5;
mr_l = 20;
mr_h = 10;
mr_e = 6.4;
mr_entraxe = 9.5;
// Hauteur des trous du micro-rupteur au-dessus de son corps
mr_z_trous = 3;
mr_reglage = 1.5;

/* [Visserie] */
d_m5 = 5.5;
d_tete_m5 = 10;
h_tete_m5 = 3.2;
d_m3 = 3.4;
d_m2 = 2.4;

/* [Hidden] */
$fn = 64;
eps = 0.01;

// ---------------------------------------------------------------------
//  Cotes dérivées
// ---------------------------------------------------------------------
o = (l_aile - l_tige) / 2;
fente = l_tige + 2 * jeu;
canal = l_aile + 2 * jeu;
W = canal + 2 * ep_paroi;
z_levre = ep_levre;
z_aile_bas = z_levre - jeu;             // dessous de l'aile, patin suspendu (repère étrier)
z_plafond = z_aile_bas + h_aile + course;
H_etrier = z_plafond + ep_plafond;
h_tige = z_aile_bas + course + 1;
h_patin = h_corps + h_tige + h_aile;
y_tige = p_corps - 2 - l_tige / 2;
recul = h_corps * tan(angle_face);
y_aile_ar = y_tige + l_aile / 2;

L_tot = verre_x + 2 * debord;
L_seg = (L_tot - (n_segments - 1) * jeu_segments) / n_segments;
x_lame_g = -debord;
x_lame_d = verre_x + debord;

z_etrier = h_corps + course + 1 - soulevement;
z_bras = z_etrier + H_etrier;
z_plaque = z_bras - ep_plaque;
z_longeron_haut = z_plaque - chariot_h;
z_longeron = z_longeron_haut - profil;
h_ensemble = z_bras + profil + soulevement;   // dessous du patin -> dessus du bras, patin suspendu
z_touche_min = ceil(h_ensemble + 5);
z_contact = z_touche - soulevement;

arriere_ensemble = y_tige + W / 2;
y_parc = -marge_avant - arriere_ensemble;
y_depart = verre_y - marge_arriere - arriere_ensemble;
s_depart = y_depart - y_parc;
pos_max = s_depart + 1;
zone_y_verre = y_depart - marge_zone;
zone_y_machine = zone_y_verre + verre_y0_machine;
hauteur_max = z_max_machine - z_touche - 5;

x_montant_int = -ecart_cote;
x_montant_ext = x_montant_int - montant_x;
x_rail = x_montant_int - montant_x / 2;
y_longeron0 = -ecart_avant;
y_longeron1 = y_longeron0 + longeron_l;
rail_l = longeron_l;
y_m = y_longeron0 - montant_y / 2;
y_r = y_longeron1 + montant_y / 2;

r_poulie = dents_poulie * pas_courroie / (2 * PI);
x_brin = x_montant_ext - ecart_brin;
x_moteur = x_brin - r_poulie;
z_courroie = z_plaque - dz_courroie;
z_etagere1 = z_courroie - dz_etagere;
z_etagere0 = z_etagere1 - ep_etagere;
z_sup_haut = z_plaque - 2.7;

x_butee_g1 = x_lame_g - jeu_butee;
x_butee_g0 = x_butee_g1 - ep_butee;
x_butee_d0 = x_lame_d + jeu_butee;
x_butee_d1 = x_butee_d0 + ep_butee;
x_plaque_ext = x_brin - 6;
x_plaque_int = x_butee_g1;
x_bras_g = x_rail + chariot_w / 2 + 1;
x_bras_d = x_butee_d1 + aile_butee + 2;
bras_l = x_bras_d - x_bras_g;
x_vis_plaque = [x_butee_g0 - 10.5, x_butee_g0 - 30.5];

// Repère mobile : arête à y = 0
y_chariot = y_tige + dy_chariot;
y_came = y_chariot + dy_came;
x_came = x_montant_int + ep_fc + mr_e / 2;
z_came = z_longeron_haut + 0.3;
z_mr0 = z_longeron_haut - 12.7;

function y_arete(s) = y_parc + s;
y_galet_av = y_arete(0) + y_came - (came_meplat / 2 + 1);
y_galet_ar = y_arete(s_depart) + y_came + 3;

courroie_l = 2 * (y_r - y_m) + 2 * PI * r_poulie + pince_l;

function xs(k) = x_lame_g + k * (L_seg + jeu_segments) - jeu_segments / 2;
function xg(i, y) = i == 1 ? x_lame_g : xs(i - 1) + (y - p_corps / 2) * tan(angle_joint) + jeu_segments / 2;
function xd(i, y) = i == n_segments ? x_lame_d : xs(i) + (y - p_corps / 2) * tan(angle_joint) - jeu_segments / 2;
function patin_long(i) = max(xd(i, -1), xd(i, y_aile_ar + 1)) - min(xg(i, -1), xg(i, y_aile_ar + 1));

// ---------------------------------------------------------------------
//  Contrôles de conception
// ---------------------------------------------------------------------
assert(n_segments >= 2, "au moins 2 segments : un patin de 245 mm ne tient pas sur le plateau");
assert(L_seg <= 190, str("étrier trop long pour le plateau : ", L_seg));
for (i = [1:n_segments]) assert(patin_long(i) <= 190, str("patin ", i, " trop long : ", patin_long(i)));
assert(soulevement + 2 <= course, "le soulèvement doit laisser 2 mm de course libre");
assert(soulevement >= 2, "soulèvement trop faible pour absorber l'écart entre segments");
assert(p_corps > recul + l_tige + 2, "corps trop court pour la face inclinée et la tige");
assert(h_aile >= o + 2, "aile trop mince au-dessus des chanfreins");
assert(lest_p < h_tige + h_aile + h_corps - 3, "poche de lest trop profonde");
assert(z_touche >= z_touche_min, str("z_touche doit être >= ", z_touche_min, " (5 mm sous la buse)"));
assert(hauteur_max >= 50, "course Z restante trop faible");
assert(rail_l <= longeron_l, "rail plus long que le longeron");
assert(y_arete(pos_min) + y_chariot - chariot_l / 2 >= y_longeron0, "chariot hors du rail au parc");
assert(y_arete(pos_max) + y_chariot + chariot_l / 2 <= y_longeron0 + rail_l, "chariot hors du rail au départ");
assert(y_arete(pos_min) + y_chariot - plaque_demi_y >= y_longeron0 + 1, "la plaque de chariot touche le montant avant : réduire marge_avant ou augmenter dy_chariot");
assert(y_arete(pos_min) + y_chariot - pince_l / 2 >= y_m + r_poulie + 5, "pince de courroie trop près de la poulie moteur");
assert(y_arete(pos_max) + y_chariot + pince_l / 2 <= y_r - r_poulie - 15, "pince de courroie trop près du renvoi");
assert(x_moteur + nema / 2 <= x_montant_ext - 5 + 0.5, "moteur trop près du montant");
assert(x_plaque_int - (x_rail + chariot_w / 2) >= 25, "pas assez de place pour visser le bras sur la plaque");
assert(abs(y_came - y_chariot) + came_l / 2 <= plaque_demi_y, "came hors de la plaque");
assert(y_galet_av - mr_l / 2 - 13 >= y_longeron0 + 1, "support de fin de course avant contre le montant");
assert(zone_y_verre >= 50, "zone éjectable trop courte");
assert(z_came > z_mr0 + mr_h, "came trop basse");
assert(z_sup_haut < z_plaque - 2, "support moteur trop haut");

echo(str("LAME L_seg=", L_seg, " h_patin=", h_patin, " W=", W, " H_etrier=", H_etrier));
echo(str("LAME hauteurs: etrier=", z_etrier, " bras=", z_bras, " plaque=", z_plaque,
         " longeron=", z_longeron, "..", z_longeron_haut, " h_ensemble=", h_ensemble));
echo(str("KLIPPER position_min=", pos_min, " position_max=", pos_max, " s_depart=", s_depart,
         " rotation_distance=", dents_poulie * pas_courroie));
echo(str("KLIPPER z_touche=", z_touche, " z_touche_min=", z_touche_min, " z_contact=", z_contact,
         " hauteur_max=", hauteur_max));
echo(str("KLIPPER zone: X ", verre_x0_machine, "..", verre_x0_machine + verre_x,
         " Y <= ", zone_y_machine));
echo(str("ACHATS bras 2020=", bras_l, " longeron 2020=", longeron_l, " rail=", rail_l,
         " courroie=", courroie_l));
echo(str("POSITIONS arete parc=", y_parc, " depart=", y_depart, " galet avant y=", y_galet_av,
         " galet arriere y=", y_galet_ar, " moteur x=", x_moteur, " y=", y_m));

// ---------------------------------------------------------------------
//  Utilitaires
// ---------------------------------------------------------------------
module profil_x(l) { rotate([90, 0, 90]) linear_extrude(l) children(); }

module boite(a, b) { translate(a) cube([b[0] - a[0], b[1] - a[1], b[2] - a[2]]); }

module goutte2d(r) {
    circle(r);
    polygon([[r * cos(45), r * sin(45)], [0, r / sin(45)], [-r * cos(45), r * sin(45)]]);
}

module trou_x(d, l) { rotate([0, 90, 0]) cylinder(d = d, h = l, center = true); }

// ---------------------------------------------------------------------
//  Patin (repère mobile, patin soulevé : dessous en z = 0)
// ---------------------------------------------------------------------
module profil_patin() {
    polygon([[0, 0], [p_corps, 0], [p_corps, h_corps], [recul, h_corps]]);
    translate([y_tige - l_tige / 2, h_corps - eps]) square([l_tige, h_tige + 2 * eps]);
    v0 = h_corps + h_tige;
    polygon([[y_tige - l_tige / 2, v0], [y_tige + l_tige / 2, v0],
             [y_tige + l_aile / 2, v0 + o], [y_tige + l_aile / 2, v0 + h_aile],
             [y_tige - l_aile / 2, v0 + h_aile], [y_tige - l_aile / 2, v0 + o]]);
}

module patin(i) {
    y0 = -1; y1 = y_aile_ar + 1;
    yl0 = y_tige - lest_l / 2; yl1 = y_tige + lest_l / 2;
    lx0 = max(xg(i, yl0), xg(i, yl1)) + lest_marge;
    lx1 = min(xd(i, yl0), xd(i, yl1)) - lest_marge;
    difference() {
        intersection() {
            translate([x_lame_g - 50, 0, 0]) profil_x(L_tot + 100) profil_patin();
            translate([0, 0, -1]) linear_extrude(h_patin + 2)
                polygon([[xg(i, y0), y0], [xd(i, y0), y0], [xd(i, y1), y1], [xg(i, y1), y1]]);
        }
        boite([lx0, yl0, h_patin - lest_p], [lx1, yl1, h_patin + 1]);
    }
}

// ---------------------------------------------------------------------
//  Étrier (profil en C à lèvres ; repère mobile)
// ---------------------------------------------------------------------
module cavite_fente() { translate([-fente / 2, -1]) square([fente, z_levre + o + 1]); }
module cavite_canal() {
    polygon([[-fente / 2, z_levre], [fente / 2, z_levre], [canal / 2, z_levre + o],
             [canal / 2, z_plafond], [-canal / 2, z_plafond], [-canal / 2, z_levre + o]]);
}

module etrier_local(l) {
    c = chanfrein_entree;
    difference() {
        translate([0, 0, 0]) profil_x(l) translate([-W / 2, 0]) square([W, H_etrier]);
        translate([-1, 0, 0]) profil_x(l + 2) { cavite_fente(); cavite_canal(); }
        for (xe = [0, l]) for (k = [0, 1]) hull() {
            translate([xe - eps, 0, 0]) profil_x(2 * eps) offset(delta = c)
                if (k == 0) cavite_fente(); else cavite_canal();
            translate([xe + (xe == 0 ? c : -c) - eps, 0, 0]) profil_x(2 * eps)
                if (k == 0) cavite_fente(); else cavite_canal();
        }
        for (xv = [l / 4, 3 * l / 4]) {
            translate([xv, 0, z_plafond - eps]) cylinder(d = d_tete_m5, h = h_tete_m5 + eps);
            translate([xv, 0, z_plafond]) cylinder(d = d_m5, h = ep_plafond + 1);
        }
    }
}

module etrier(k) {
    x0 = x_lame_g + (k - 1) * (L_seg + jeu_segments);
    translate([x0, y_tige, z_etrier]) etrier_local(L_seg);
}

// ---------------------------------------------------------------------
//  Butée droite (lame verticale + aile vissée sous le bras)
// ---------------------------------------------------------------------
module butee() {
    difference() {
        union() {
            boite([x_butee_d0, y_tige - W / 2, z_butee_bas], [x_butee_d1, y_tige + W / 2, z_bras]);
            boite([x_butee_d1 - eps, y_tige - W / 2, z_bras - ep_aile_butee],
                  [x_butee_d1 + aile_butee, y_tige + W / 2, z_bras]);
        }
        translate([x_butee_d1 + aile_butee / 2, y_tige, z_bras - ep_aile_butee - 1])
            cylinder(d = d_m5, h = ep_aile_butee + 2);
    }
}

// ---------------------------------------------------------------------
//  Plaque de chariot : butée gauche, came et pince de courroie intégrées
// ---------------------------------------------------------------------
module came() {
    r = (came_l - came_meplat) / 2;
    translate([x_came - came_ep / 2, y_came, 0]) profil_x(came_ep)
        polygon([[-came_l / 2, z_came + r], [-came_meplat / 2, z_came], [came_meplat / 2, z_came],
                 [came_l / 2, z_came + r], [came_l / 2, z_plaque + eps], [-came_l / 2, z_plaque + eps]]);
}

module pince() {
    xf = x_brin - 0.3;
    z0 = z_courroie - largeur_courroie / 2 - 1.5;
    z1 = z_courroie + largeur_courroie / 2;
    difference() {
        boite([x_plaque_ext, y_chariot - pince_l / 2, z0], [x_plaque_ext + pince_x, y_chariot + pince_l / 2, z_plaque + eps]);
        boite([xf - fente_pince / 2, y_chariot - pince_l / 2 - 1, z0 - 1], [xf + fente_pince / 2, y_chariot + pince_l / 2 + 1, z1]);
    }
    // nervures dans les creux des dents (dents tournées vers -X, côté poulie)
    intersection() {
        boite([x_plaque_ext, y_chariot - pince_l / 2, z0], [x_plaque_ext + pince_x, y_chariot + pince_l / 2, z1]);
        for (yv = [-pince_l / 2 + 1 : pas_courroie : pince_l / 2 - 1])
            translate([xf - fente_pince / 2, y_chariot + yv, z0]) cylinder(r = 0.5, h = z1 - z0, $fn = 12);
    }
}

module plaque_chariot() {
    difference() {
        union() {
            boite([x_plaque_ext, y_chariot - plaque_demi_y, z_plaque], [x_plaque_int, y_chariot + plaque_demi_y, z_bras]);
            boite([x_butee_g0, y_tige - W / 2, z_butee_bas], [x_butee_g1, y_tige + W / 2, z_plaque + eps]);
            came();
            pince();
        }
        for (dx = [-1, 1], dy = [-1, 1])
            translate([x_rail + dx * chariot_entraxe / 2, y_chariot + dy * chariot_entraxe / 2, z_plaque - 1])
                cylinder(d = d_m3, h = ep_plaque + 2);
        for (xv = x_vis_plaque) translate([xv, y_tige, z_plaque - 1]) cylinder(d = d_m5, h = ep_plaque + 2);
    }
}

// ---------------------------------------------------------------------
//  Support moteur (face extérieure du montant avant + longeron)
// ---------------------------------------------------------------------
// Trou vertical d'axe Z, toit en pointe vers -X (pièces imprimées couchées sur leur face x max)
module trou_z_goutte(d, l) { translate([0, 0, -l / 2]) linear_extrude(l) rotate(90) goutte2d(d / 2); }

module support_moteur() {
    xp0 = x_montant_ext - ep_support;
    z_vis = (z_etagere1 + z_sup_haut) / 2;
    y_bas = y_m + nema / 2 + 1.5;   // au-delà du moteur, la plaque descend sur le longeron
    difference() {
        union() {
            boite([xp0, y_m - 24, z_etagere0], [x_montant_ext, y_longeron0 + 20, z_sup_haut]);
            boite([xp0, y_bas, z_longeron + 1], [x_montant_ext, y_longeron0 + 20, z_sup_haut]);
            boite([x_moteur - nema / 2 - 2, y_m - 24, z_etagere0], [x_montant_ext, y_m + 24, z_etagere1]);
            // gousset avant
            translate([0, y_m - 24, 0]) rotate([90, 0, 0]) mirror([0, 0, 1]) linear_extrude(4)
                polygon([[xp0 + eps, z_etagere1 - eps], [xp0 + eps, z_sup_haut], [xp0 - 25, z_etagere1 - eps]]);
        }
        translate([x_moteur, y_m, z_etagere0 + ep_etagere / 2]) trou_z_goutte(nema_centrage, ep_etagere + 2);
        for (dx = [-1, 1], dy = [-1, 1])
            translate([x_moteur + dx * nema_entraxe / 2, y_m + dy * nema_entraxe / 2, z_etagere0 + ep_etagere / 2])
                trou_z_goutte(d_m3, ep_etagere + 2);
        for (yv = [y_m - 10, y_m + 10]) translate([x_montant_ext - ep_support / 2, yv, z_vis])
            trou_x(d_m5, ep_support + 2);
        translate([x_montant_ext - ep_support / 2, y_longeron0 + 12, z_longeron + profil / 2])
            trou_x(d_m5, ep_support + 2);
    }
}

// ---------------------------------------------------------------------
//  Support de renvoi (face extérieure du montant arrière + longeron)
// ---------------------------------------------------------------------
// Lumière de tension (±4 mm en Y), toit en pignon à 45° vers -X
module lumiere_axe(l) {
    r = d_m5 / 2;
    translate([0, 0, -l / 2]) linear_extrude(l) hull() {
        for (dy = [-4, 4]) translate([0, dy]) circle(r);
        translate([-4 - r * sqrt(2), 0]) square(0.02, center = true);
    }
}

module support_renvoi() {
    xp0 = x_montant_ext - ep_support;
    difference() {
        union() {
            boite([xp0, y_longeron1 - 20, z_courroie - 20], [x_montant_ext, y_r + 20, z_courroie + 20]);
            for (z0 = [z_courroie - 10, z_courroie + 5]) hull() {
                boite([xp0 - eps - 1, y_r - 12, z0], [xp0 + eps, y_r + 12, z0 + 5]);
                translate([x_moteur, y_r, z0]) cylinder(r = 12, h = 5);
            }
        }
        translate([x_moteur, y_r, z_courroie]) lumiere_axe(40);
        for (dy = [-10, 10], dz = [-15, 15]) translate([x_montant_ext - ep_support / 2, y_r + dy, z_courroie + dz])
            trou_x(d_m5, ep_support + 2);
        translate([x_montant_ext - ep_support / 2, y_longeron1 - 12, z_longeron + profil / 2])
            trou_x(d_m5, ep_support + 2);
    }
}

// ---------------------------------------------------------------------
//  Support de micro-rupteur (face intérieure du longeron)
//  Repère local : x = 0 face d'appui du rupteur, x = -ep_fc contre le longeron,
//  y = 0 centre du rupteur, z absolu
// ---------------------------------------------------------------------
module support_fin_course() {
    zt = z_mr0 + mr_z_trous;
    difference() {
        boite([-ep_fc, -plaque_demi_y, z_longeron], [0, plaque_demi_y, z_longeron_haut]);
        for (yv = [-17.5, 17.5]) translate([-ep_fc / 2, yv, z_longeron + profil / 2]) trou_x(d_m5, ep_fc + 2);
        for (yv = [-mr_entraxe / 2, mr_entraxe / 2]) {
            hull() for (dz = [-mr_reglage, mr_reglage])
                translate([-ep_fc / 2, yv, zt + dz]) trou_x(d_m2, ep_fc + 2);
            // logement d'écrou M2 coulissant, côté longeron
            boite([-ep_fc - 1, yv - 2.2, zt - mr_reglage - 2.6], [-ep_fc + 2, yv + 2.2, zt + mr_reglage + 2.6]);
        }
    }
}

module micro_rupteur() {
    color("black") boite([0, -mr_l / 2, z_mr0], [mr_e, mr_l / 2, z_mr0 + mr_h]);
    color("silver") boite([1, -mr_l / 2 + 1, z_mr0 + mr_h], [mr_e - 1, mr_l / 2 - 3, z_mr0 + mr_h + 0.5]);
    color("silver") translate([mr_e / 2, 0, z_came + 2.5 - 0.5]) rotate([0, 90, 0]) cylinder(r = 2.5, h = 3, center = true);
}

// ---------------------------------------------------------------------
//  Assemblage
// ---------------------------------------------------------------------
module profile2020(a, b) { color("silver", 0.9) boite(a, b); }

module equipage_mobile() {
    for (i = [1:n_segments]) color(i % 2 ? "darkorange" : "orange") patin(i);
    for (k = [1:n_segments]) color("royalblue") etrier(k);
    color("steelblue") butee();
    color("mediumseagreen") plaque_chariot();
    profile2020([x_bras_g, y_tige - profil / 2, z_bras], [x_bras_d, y_tige + profil / 2, z_bras + profil]);
    color("dimgray") boite([x_rail - chariot_w / 2, y_chariot - chariot_l / 2, z_longeron_haut + chariot_h1],
                           [x_rail + chariot_w / 2, y_chariot + chariot_l / 2, z_plaque]);
}

module poulie(x, y) {
    color("gold") translate([x, y, z_courroie - largeur_courroie / 2 - 1]) cylinder(r = r_poulie, h = largeur_courroie + 2);
    color("gold") for (dz = [-largeur_courroie / 2 - 1.5, largeur_courroie / 2 + 0.5])
        translate([x, y, z_courroie + dz]) cylinder(r = r_poulie + 2.5, h = 1);
}

module courroie() {
    e = 1.4;
    color("#222") {
        for (xb = [x_moteur + r_poulie, x_moteur - r_poulie])
            boite([xb - e / 2, y_m, z_courroie - largeur_courroie / 2], [xb + e / 2, y_r, z_courroie + largeur_courroie / 2]);
        for (p = [[y_m, 90], [y_r, -90]]) translate([x_moteur, p[0], z_courroie - largeur_courroie / 2])
            rotate(p[1]) rotate_extrude(angle = 180) translate([r_poulie - e / 2, 0]) square([e, largeur_courroie]);
    }
}

module bati() {
    z0 = z_longeron - 45; z1 = z_bras + profil + 25;
    xd0 = verre_x + ecart_cote;
    for (xm = [[x_montant_ext, x_montant_int], [xd0, xd0 + montant_x]])
        for (ym = [[y_longeron0 - montant_y, y_longeron0], [y_longeron1, y_longeron1 + montant_y]])
            color("gainsboro", 0.6) boite([xm[0], ym[0], z0], [xm[1], ym[1], z1]);
    profile2020([x_montant_ext, y_longeron0, z_longeron], [x_montant_int, y_longeron1, z_longeron_haut]);
    for (ye = [y_longeron0, y_longeron1 - 20]) color("silver") boite([x_montant_ext + 2, ye, z_longeron - 3], [x_montant_int - 2, ye + 20, z_longeron]);
    color("dimgray") boite([x_rail - rail_w / 2, y_longeron0, z_longeron_haut], [x_rail + rail_w / 2, y_longeron0 + rail_l, z_longeron_haut + rail_h]);
    color("lightblue", 0.55) boite([0, 0, -verre_ep], [verre_x, verre_y, 0]);
    color("gray") boite([0, 0, -verre_ep - 3], [verre_x, verre_y, -verre_ep]);
}

module entrainement() {
    color("mediumpurple") support_moteur();
    color("mediumpurple") support_renvoi();
    color("#333") boite([x_moteur - nema / 2, y_m - nema / 2, z_etagere0 - nema_l], [x_moteur + nema / 2, y_m + nema / 2, z_etagere0]);
    color("silver") translate([x_moteur, y_m, z_etagere0]) cylinder(d = 5, h = z_courroie + 6 - z_etagere0);
    poulie(x_moteur, y_m);
    poulie(x_moteur, y_r);
    color("silver") translate([x_moteur, y_r, z_courroie - 15]) cylinder(d = 5, h = 30);
    courroie();
    for (yg = [y_galet_av, y_galet_ar]) translate([x_montant_int + ep_fc, yg, 0]) {
        color("tomato") support_fin_course();
        micro_rupteur();
    }
}

module etiquette(t, p, r = 0, s = 6) {
    if (etiquettes) color("black") translate(p) rotate(r) linear_extrude(0.6) text(t, size = s, halign = "center", valign = "center");
}

module assemblage(ya) {
    bati();
    entrainement();
    translate([0, ya, 0]) equipage_mobile();
}

y_etat = etat == "parc" ? y_parc : etat == "depart" ? y_depart : y_raclage;

module vue_dessus() {
    assemblage(y_parc);
    color("limegreen", 0.45) boite([0, 0, 0.1], [verre_x, zone_y_verre, 0.3]);
    color("red", 0.45) boite([0, zone_y_verre, 0.1], [verre_x, verre_y, 0.3]);
    translate([0, 0, z_bras + profil + 5]) {
        etiquette(str("Zone ejectable : Y machine <= ", zone_y_machine), [verre_x / 2, zone_y_verre / 2]);
        etiquette("hors zone : aucune piece ici", [verre_x / 2, (zone_y_verre + verre_y) / 2], s = 5);
        etiquette("Lame au parc", [verre_x / 2, y_parc - 12], s = 5);
        etiquette(str("Arete au depart : y verre = ", y_depart), [verre_x / 2, y_depart + 5], s = 4);
        etiquette("Moteur", [x_moteur, y_m - 35], s = 5);
        etiquette("Renvoi", [x_moteur, y_r + 25], s = 5);
        etiquette("Rail MGN12", [x_rail - 25, (y_longeron0 + y_longeron1) / 2], 90, 5);
    }
}

module etiquette_yz(t, y, z, s = 2.2) {
    if (etiquettes) color("black") translate([62, y, z]) rotate([90, 0, 90]) linear_extrude(0.3)
        text(t, size = s, valign = "center");
}

// Coupe à x = 60 vue depuis +X : l'avant (sens de raclage) est à gauche
module vue_coupe() {
    xc = 60;
    module tranche(c) { color(c) intersection() { children(); boite([xc - 1, -60, -10], [xc + 1, 80, 80]); } }
    tranche("darkorange") patin(1);
    tranche("royalblue") etrier(1);
    tranche("silver") boite([x_bras_g, y_tige - profil / 2, z_bras], [x_bras_d, y_tige + profil / 2, z_bras + profil]);
    tranche("lightblue") boite([0, -25, -verre_ep], [verre_x, 70, 0]);
    etiquette_yz("<- sens de raclage", -24, -8);
    etiquette_yz(str("verre (z=0), patin souleve de ", soulevement), 30, -8);
    etiquette_yz(str("face ", angle_face, " deg"), -14, 8);
    etiquette_yz(str("patin ", p_corps, " x ", h_patin, " + lest"), y_tige + W / 2 + 3, h_corps / 2);
    etiquette_yz(str("etrier : bas z=", z_etrier, ", course ", course), y_tige + W / 2 + 3, z_etrier + 4);
    etiquette_yz(str("bras 2020 z=", z_bras, "..", z_bras + profil), y_tige + W / 2 + 3, z_bras + profil / 2);
    etiquette_yz(str("vis M5 + ecrou T, tete chambree"), y_tige + W / 2 + 3, z_bras - 4);
}

// ---------------------------------------------------------------------
//  Pièces en orientation d'impression
// ---------------------------------------------------------------------
module piece_impression() {
    if (piece == "patin") {
        i = segment;
        translate([-(xg(i, 0) + xd(i, 0)) / 2, -p_corps / 2, 0]) patin(i);
    } else if (piece == "etrier") {
        translate([-L_seg / 2, 0, H_etrier]) rotate([180, 0, 0]) translate([0, 0, 0]) etrier_local(L_seg);
    } else if (piece == "butee") {
        translate([-(x_butee_d0 + x_butee_d1 + aile_butee) / 2, y_tige, z_bras]) rotate([180, 0, 0]) butee();
    } else if (piece == "plaque_chariot") {
        translate([-(x_plaque_ext + x_plaque_int) / 2, y_chariot, z_bras]) rotate([180, 0, 0]) plaque_chariot();
    } else if (piece == "support_moteur") {
        translate([0, -(y_m + y_longeron0) / 2, x_montant_ext]) rotate([0, 90, 0])
            translate([0, 0, -(z_longeron + z_sup_haut) / 2]) support_moteur();
    } else if (piece == "support_renvoi") {
        translate([0, -y_r, x_montant_ext]) rotate([0, 90, 0]) translate([0, 0, -z_courroie]) support_renvoi();
    } else if (piece == "support_fin_course") {
        translate([-(z_longeron + z_longeron_haut) / 2, 0, 0]) rotate([0, 90, 0]) support_fin_course();
    }
}

module selon_cote() {
    if (cote == "droite") translate([verre_x, 0, 0]) mirror([1, 0, 0]) children();
    else children();
}

if (piece == "assemblage") selon_cote() assemblage(y_etat);
else if (piece == "dessus") selon_cote() vue_dessus();
else if (piece == "coupe") vue_coupe();
else if (cote == "droite") mirror([1, 0, 0]) piece_impression();
else piece_impression();
