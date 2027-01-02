# Ender 5 Pro – éjecteur à lame indépendante de la buse

En fin d'impression, une lame à patins flottants racle tout le verre de l'arrière vers l'avant : pièces, jupe et ligne de purge tombent devant le plateau. La lame roule sur son propre rail, fixé au châssis : la tête n'y participe pas et reste garée pendant le raclage. Les patins appuient sur le verre de leur seul poids.

Matériel de départ utilisé :

- **moteur d'extrudeur d'origine** (Creality 42-40, libéré par le Micro Swiss NG REVO) : il entraîne la lame par une courroie GT2 ;
- **Arduino** : second microcontrôleur Klipper. Il pilote le moteur par un TMC2209 et lit les deux contacts de position.

Le **Raspberry Pi 4** et la **Tinker Board** ne servent pas : l'hôte Klipper reste le portable (Mainsail sur `192.168.10.111`). Un second hôte n'apporterait rien, et la carte de l'imprimante n'a plus de pilote libre (X, Y, Z et E sont occupés).

Une [variante sans matériel](README-butoir.md) pousse les pièces avec un butoir fixé sur la tête. N'installer qu'une des deux : inclure soit `lame.cfg`, soit `ejector.cfg`.

**État : validé hors machine seulement.** Le modèle passe ses contrôles de cohérence, les 8 STL sont contrôlés et les macros ont été exécutées dans un simulateur Jinja hors dépôt (31 scénarios : cycle nominal, refus, pièce collée, câble coupé, moteur inversé, fin de course absent, origine refusée plateau haut…). Rien n'a été imprimé, monté ni essayé sur l'imprimante. Les cotes de la machine sont des **hypothèses à relever** avant toute impression ([relevés](#relevés-avant-impression)). Suivre la [mise en service](#mise-en-service) dans l'ordre.

## Principe

![Assemblage : rail sur le longeron gauche, bras en porte-à-faux, deux patins dans leurs étriers, lame au-dessus du verre](plans/lame_assemblage.png)

Cycle `LAME_EJECTER`, appelé par `END_PRINT_LAME` en fin d'impression :

1. Les chauffes sont coupées, la tête se gare en X220 Y220 et le plateau descend sous la lame, à `z_touche` + hauteur des pièces + 5 mm.
2. Attente que le plateau descende sous 30 °C, puis 60 s : sur le verre, les pièces se décollent en refroidissant.
3. La lame refait son origine sur le fin de course avant, puis recule au-dessus des pièces jusqu'au contact arrière (patins sur la bande arrière du verre, hors zone d'impression).
4. Le plateau remonte jusqu'à soulever les patins de 3 mm : ils reposent sur le verre par leur seul poids.
5. La lame revient au parc à 15 mm/s en raclant tout le verre. Le plateau redescend de 5 mm et Klipper vérifie que la lame est bien revenue au parc.

Pendant l'impression, la lame attend au parc, devant le bord avant du verre et au moins 5 mm sous le plan de la buse (26 mm avec `z_touche` = 100). Son moteur est alimenté dès le `G28` : elle ne peut pas glisser sous le plateau.

### Pourquoi le verre ne risque rien

- **Appui vertical limité au poids.** Les patins flottent dans leurs étriers (8 mm de course). Le plateau ne les soulève que de 3 mm : l'effort sur le verre est le poids du patin et de son lest, moins de 1 N sans lest et au plus 2,5 N avec un fer plat de 150 g ([nomenclature](#nomenclature)). Il ne dépend ni du réglage du Z, ni du maillage, ni de la planéité : la position du plateau peut s'écarter de −3 à +5 mm sans changer cet effort.
- **Effort horizontal limité.** La poussée dépend du courant du moteur (environ 25 N visés, réglés au Vref). Contre un obstacle, le moteur saute des pas au lieu de forcer, et Klipper constate que la lame n'est pas revenue au parc.
- **Patins en plastique.** Le PETG est bien plus tendre que le verre : c'est l'arête qui s'use, et elle se réimprime. Garder le verre propre : un grain dur coincé sous un patin pourrait rayer.
- **Face avant inclinée à 30°.** L'arête se glisse sous le pied des pièces, et la réaction plaque le patin sur le verre au lieu de le soulever.
- **Rien d'autre ne touche le verre.** Les butées latérales passent à 2 mm au-dessus de son niveau, au-delà de ses bords. La buse reste en haut, au garage.

![Vue de dessus, lame au parc : zone éjectable en vert, bande arrière interdite en rouge](plans/lame_dessus.png)

![Coupe d'un patin dans son étrier pendant le raclage ; l'avant, sens de raclage, est à gauche](plans/lame_profil.png)

## Fichiers

| Fichier | Rôle |
|---|---|
| [cad/lame_ejecteur.scad](cad/lame_ejecteur.scad) | Modèle paramétrable : relevés machine, pièces, vues, contrôles de cohérence (`assert`) et valeurs Klipper affichées par `echo`. |
| [cad/controle_lame.py](cad/controle_lame.py) | Contrôle des STL : maillage fermé, une seule pièce, taille ≤ 200 mm, surplombs, première couche, masse. |
| [stl/lame/](stl/lame/) | Les 8 pièces à imprimer, déjà orientées. |
| [plans/lame_assemblage.png](plans/lame_assemblage.png), [lame_dessus.png](plans/lame_dessus.png), [lame_profil.png](plans/lame_profil.png), [lame_entrainement.png](plans/lame_entrainement.png) | Vues d'ensemble, de dessus, en coupe et de l'entraînement. |
| [klipper/lame.cfg](klipper/lame.cfg) | Arduino, moteur, contacts et macros. |
| [README-butoir.md](README-butoir.md) | Variante par butoir de tête, avec ses fichiers (`carenage_butoir`, `butoir_tete`, `ejector.cfg`…). |

## Relevés avant impression

Le modèle repose sur des cotes supposées. Mesurer la machine, corriger la section « Relevés machine » de [lame_ejecteur.scad](cad/lame_ejecteur.scad), [régénérer](#régénérer) les STL, puis reporter les valeurs `echo` dans [lame.cfg](klipper/lame.cfg). Un `assert` bloque l'export si une cote rend l'ensemble incohérent.

| Paramètre | Valeur supposée | À mesurer |
|---|---|---|
| `verre_x`, `verre_y`, `verre_ep` | 235, 235, 4 | Dimensions du verre. |
| `verre_x0_machine`, `verre_y0_machine` | −7,5 et −7,5 | Position machine du coin avant gauche du verre : y amener la buse et lire X/Y dans Mainsail. |
| `ecart_cote` | 60 | Bord gauche du verre → face intérieure des montants gauches. |
| `montant_x`, `montant_y` | 20 et 40 | Section des montants verticaux gauches (2040, grande face dans l'axe Y). |
| `ecart_avant` | 45 | Bord avant du verre → face arrière du montant avant gauche. |
| `longeron_l` | 350 | Distance intérieure entre les montants gauches avant et arrière. |
| `z_max_machine` | 300 | Course Z active (`position_max`). |
| `z_touche` | 100 | Mesuré après montage avec `LAME_CONTACT` ([mise en service](#mise-en-service)). Utilisé par `lame.cfg` ; dans le modèle, il ne sert qu'aux contrôles et à `hauteur_max`. |

Valeurs produites avec ces hypothèses (sortie `echo` d'OpenSCAD) et report dans `lame.cfg` :

| Sortie `echo` | Valeur | Dans `lame.cfg` |
|---|---|---|
| `position_min`, `position_max` | −3, 238 | `[manual_stepper lame]` |
| `rotation_distance` | 40 | `[manual_stepper lame]` (poulie de 20 dents) |
| `s_depart` | 237 | `variable_s_depart` |
| `z_touche_min` | 79 | `variable_z_touche_min` |
| `hauteur_max` | 195 | `variable_hauteur_max` (190 retenu, plafonné aussi par la course Z) |
| zone : X −7,5..227,5, Y ≤ 184,2 | | `variable_zone_x_min`, `variable_zone_x_max`, `variable_zone_y_max` (184) |
| `bras 2020`, `longeron`, `rail`, `courroie` | 321,8 / 350 / 350 / 850 | Longueurs à acheter |

Dégagements à vérifier, plateau monté et descendu sur toute sa course :

- **Devant le verre** : la lame se gare entre le bord avant et le montant avant, de 15 mm à gauche à 32 mm à droite du verre. Rien de solidaire du plateau (support, molettes, câbles) ne doit dépasser de plus de 5 mm devant le bord avant.
- **À gauche** : rien de solidaire du plateau à plus de 5 mm du bord du verre dans la bande avant (de 40 mm devant le verre à 6 mm sur le verre, où se gare la plaque de chariot), ni à plus de 45 mm ailleurs (micro-rupteurs, longeron).
- **Sur le verre** : aucune pince à l'avant ni sur les côtés. Le [guide machine](../README.md) mentionne des pinces : les déplacer sur le bord arrière, à plus de 15 mm des coins, mâchoire de 7 mm au plus sur le verre et hauteur de 20 mm au plus. Les bandes de 5 à 14 mm au-delà des bords gauche et droit doivent rester libres dès 2 mm au-dessus du verre (butées latérales).
- **Hors du châssis** : faces extérieures des montants gauches libres pour les supports, et environ 48 mm de place à l'extérieur de ces montants pour le moteur et la courroie.
- **Moteur** : l'arbre doit dépasser d'au moins 22 mm de sa face pour recevoir la poulie.

## Nomenclature

Mécanique (longueurs pour les cotes supposées : reprendre les valeurs `ACHATS` de l'`echo` après relevés) :

| Qté | Article | Usage |
|---|---|---|
| 1 | Profilé 2020, 350 mm (`longeron_l`) | Longeron entre les montants gauches avant et arrière. |
| 1 | Profilé 2020, 321,8 mm | Bras porte-lame. |
| 1 | Rail MGN12 de 350 mm avec chariot MGN12H | Guidage de la lame. |
| 2 | Équerres 2020 avec vis | Longeron sous ses deux extrémités, contre les montants. |
| 1 | Poulie GT2 20 dents, alésage 5 mm, courroie de 6 mm | Arbre du moteur. |
| 1 | Galet de renvoi GT2 20 dents dentelé, alésage 5 mm | Support de renvoi (même diamètre que la poulie : brins parallèles). |
| 1 | Courroie GT2 6 mm, 850 mm | Boucle ouverte, deux extrémités dans la pince de la plaque. |
| 2 | Micro-rupteurs à levier et galet, 20 × 10 × 6,4 mm, trous M2 à 9,5 mm | Fin de course avant (parc) et contact arrière (départ). |
| 2 | Fers plats d'acier 10 × 20 mm coupés à 95 mm, environ 150 g chacun | Lest des patins (poches de 10,4 × 24 mm, longue de 100 mm pour le patin 2). Facultatif. |

Visserie (écrous T M5 pour rainure de 6 mm, de préférence à insertion par le dessus) :

| Qté | Article | Usage |
|---|---|---|
| 4 | M3 × 12 tête cylindrique (M3 × 10 si une vis touche le rail) | Plaque sur le chariot MGN12H. |
| 7 à 14 | M3 × 8 + écrous T M3 pour 2020 | Rail sur le longeron (un trou sur deux au minimum). |
| 4 | M3 × 10 | Moteur sous l'étagère du support moteur. |
| 2 | M5 × 12 + écrous T | Bras sur la plaque, vis par-dessous. |
| 4 | M5 × 8 ISO 7380 (tête bombée) + écrous T | Étriers sous le bras, vis passées par la fente de l'étrier. |
| 1 | M5 × 10 + écrou T | Butée droite sous le bras. |
| 3 | M5 × 10 + écrous T | Support moteur : 2 dans le montant avant, 1 dans le longeron. |
| 5 | M5 × 10 + écrous T | Support de renvoi : 4 dans le montant arrière, 1 dans le longeron. |
| 4 | M5 × 10 + écrous T | Supports de fin de course sur la face intérieure du longeron (2 chacun). |
| 1 | M5 × 30 + écrou frein + rondelles | Axe du galet de renvoi (rondelles pour combler les 10 mm entre les flasques). |
| 4 | M2 × 12 + écrous M2 | Micro-rupteurs (écrous dans les logements côté longeron). |

Électronique :

| Qté | Article | Usage |
|---|---|---|
| 1 | Moteur d'extrudeur d'origine (Creality 42-40) avec son câble, rallongé au besoin | Entraînement de la courroie. |
| 1 | Arduino Uno ou Nano (atmega328p) ; Mega 2560 ou Leonardo/Micro possibles ([broches](#câblage)) | Second microcontrôleur Klipper, en USB sur l'hôte. |
| 1 | Pilote TMC2209 en mode autonome (DRV8825 ou A4988 possibles) | Moteur de la lame. |
| 1 | Porte-fusible et fusible de 2 A | Sur le +24 V du pilote. |
| 1 | Condensateur électrolytique ≥ 100 µF / 35 V | Entre VM et GND, au plus près du pilote. |
| — | Fil 0,5 mm² pour le 24 V, fil fin pour les signaux, câble USB de données | Liaisons. |

## Pièces à imprimer

Les STL de [stl/lame/](stl/lame/) sont déjà orientés et n'ont besoin d'aucun support. [controle_lame.py](cad/controle_lame.py) a vérifié qu'ils sont fermés, d'un seul tenant, posés à plat et sans surplomb de plus de 50°, et qu'ils tiennent dans le plateau de 200 mm des profils Orca. Masse à 100 % de remplissage : 437 g.

| Fichier | Qté | Dimensions (mm) | Masse pleine en PETG | Remarque |
|---|---|---|---|---|
| [patin_1.stl](stl/lame/patin_1.stl) | 1 | 131,4 × 31,0 × 39,7 | 94,7 g | Segment gauche, côté guidage. Face de raclage sur le plateau. |
| [patin_2.stl](stl/lame/patin_2.stl) | 1 | 130,9 × 31,0 × 39,7 | 92,2 g | Segment droit. |
| [etrier.stl](stl/lame/etrier.stl) | 2 | 122,2 × 29,6 × 24,7 | 55,0 g | Imprimé à l'envers, plafond sur le plateau. |
| [plaque_chariot.stl](stl/lame/plaque_chariot.stl) | 1 | 100,7 × 46,0 × 48,7 | 65,6 g | Butée gauche, came et pince de courroie intégrées. |
| [butee.stl](stl/lame/butee.stl) | 1 | 24,0 × 29,6 × 48,7 | 18,1 g | Butée droite. |
| [support_moteur.stl](stl/lame/support_moteur.stl) | 1 | 29,3 × 64,0 × 49,5 | 23,2 g | |
| [support_renvoi.stl](stl/lame/support_renvoi.stl) | 1 | 40,0 × 60,0 × 38,4 | 22,7 g | |
| [support_fin_course.stl](stl/lame/support_fin_course.stl) | 2 | 20,0 × 46,0 × 5,0 | 5,3 g | |

Réglages proposés (à adapter à la bobine) :

- **PETG**, buse de 0,4 mm, couches de 0,2 mm, 4 parois, 5 couches pleines dessus et dessous, remplissage gyroïde de 40 %. Températures et ventilation : celles de la fiche du fabricant de la bobine. Le PLA convient pour un essai, mais il flue sous charge et ramollit près d'un plateau chaud.
- **PETG sur verre nu interdit** : il peut arracher des éclats du verre. Imprimer sur une couche de séparation (colle en bâton, laque) ou sur une plaque PEI.
- **Pas de bordure (brim) sur les patins** : la face posée sur le plateau est la face de raclage, et l'arête avant doit rester nette. Pas de bordure non plus sur les étriers, dont les lèvres guident les patins.
- Coutures (seams) à l'arrière des patins, pas sur l'arête.

Contrôles après impression :

- dessous de chaque patin plan : posé sur le verre, une cale de 0,2 mm ne passe nulle part sous l'arête ;
- arête vive, sans bavure ni pied d'éléphant qui dépasse vers l'avant (ébavurer au cutter, ne pas poncer la face de raclage en arrondi) ;
- chaque patin coulisse sur toute la longueur de chaque étrier, sans point dur, et monte et descend librement de 8 mm.

## Montage

![Entraînement : moteur sous son étagère sur le montant avant, galet de renvoi sur le montant arrière, rail, micro-rupteurs et came](plans/lame_entrainement.png)

Côté gauche de la machine, vu de face. « Avant » désigne le côté où se gare la lame et où tombent les pièces. Dès que la lame est montée, la ramener au parc à la main avant tout `G28` ou mouvement du plateau.

1. **Plateau.** Déplacer les pinces du verre sur le bord arrière, à plus de 15 mm des coins, mâchoire de 7 mm au plus sur le verre et hauteur de 20 mm au plus. Vérifier au peson que le verre ne glisse pas sous un effort de 30 N vers l'avant : la lame peut pousser jusqu'à environ 25 N. Jamais de butée devant le verre. Contrôler les [dégagements](#relevés-avant-impression).
2. **Longeron.** Insérer les écrous T qui seront inaccessibles ensuite (face extérieure : 1 pour le support moteur, 1 pour le renvoi ; face intérieure : 4 pour les supports de fin de course ; dessus : ceux du rail). Fixer le longeron entre les deux montants gauches par une équerre sous chaque extrémité. Hauteur provisoire : après `G28` puis `G1 Z100`, le dessus du longeron est à **32,7 mm au-dessus du verre**, à ±0,5 mm près entre l'avant et l'arrière. `z_touche` sera mesuré plus tard : cette cote le place près de 100.
3. **Rail.** Centrer le rail sur le dessus du longeron, extrémité avant affleurant l'extrémité avant du longeron, chariot en place (ne jamais le sortir du rail : les billes tomberaient). Serrer du centre vers les extrémités en gardant le rail droit (règle contre le bord du profilé). Le chariot doit rouler sans point dur.
4. **Supports de fin de course.** Sur la face intérieure du longeron, centrés à **28,2 mm** (avant) et **276,2 mm** (arrière) de son extrémité avant, 2 M5 chacun. Micro-rupteurs levier vers le haut, M2 × 12 dans les lumières de réglage (±1,5 mm), écrous M2 dans les logements côté longeron. Les régler à l'étape 9.
5. **Moteur.** Support moteur sur la face extérieure du montant avant gauche (2 M5) et du longeron (1 M5). Moteur sous l'étagère (4 M3 × 10), connecteur vers l'arrière ou l'extérieur. L'arbre doit dépasser d'au moins 22 mm. Poulie à la hauteur de la pince de courroie de la plaque, vis de pression sur le méplat de l'arbre.
6. **Renvoi.** Support sur la face extérieure du montant arrière gauche (4 M5) et du longeron (1 M5). Galet sur l'axe M5 × 30, centré entre les flasques par des rondelles, écrou frein serré sans bloquer la rotation.
7. **Plaque et bras.** Plaque sur le chariot (4 M3 × 12, plaque de 8 mm : 4 mm de filet). Si une vis touche le rail, passer en M3 × 10. Glisser dans la rainure inférieure du bras les 7 écrous T (2 plaque, 4 étriers, 1 butée droite), poser le bras sur la plaque et le fixer par-dessous (2 M5 × 12), perpendiculaire au rail (équerre).
8. **Étriers, lest, patins, butée.**
   1. Étrier 1 sous le bras, contre la languette de butée gauche de la plaque (jeu de 0,3 mm), vis M5 × 8 ISO 7380 passées par la fente : la tête se loge dans son chambrage.
   2. Étrier 2 à 0,6 mm de l'étrier 1 (cale de 0,6 mm), même alignement.
   3. Lest (facultatif) dans la poche de chaque patin, calé par un point de colle chaude ou de silicone, avant insertion : la poche est ensuite fermée par l'étrier.
   4. Engager le patin 1 par l'extrémité droite de l'étrier 2 et le pousser jusque dans l'étrier 1 : le passage d'un étrier à l'autre sans accroc confirme l'alignement. Puis le patin 2.
   5. Butée droite sous le bras (M5 × 10), à 0,3 mm du patin 2. Les deux butées retiennent les patins en X ; chaque patin doit flotter librement de 8 mm en hauteur.
9. **Courroie et contacts.** Première extrémité dans la fente de la pince de la plaque, dents dans les nervures ; brin intérieur jusqu'à la poulie moteur, brin extérieur jusqu'au galet de renvoi, retour par le brin intérieur jusqu'à la pince ; seconde extrémité dans la même fente. Tendre par la lumière du renvoi (±4 mm) jusqu'à ce que la courroie ne saute pas de dent en forçant à la main. Régler les micro-rupteurs, lame poussée à la main :
   - **avant** : enfoncé quand la plaque touche le montant avant ; il relâche environ 6 mm plus loin vers l'arrière, quand le dos des étriers est à 4 à 5 mm du bord avant du verre ;
   - **arrière** : clic quand le dos des étriers arrive à environ 7 mm du bord arrière du verre ; il reste enfoncé jusqu'en butée.
10. **Contrôle à la main.** Lame au parc, `G28` puis `G1 Z290` (plateau vide, tout en bas) : la lame parcourt toute la course sans point dur et rien ne touche. Les patins pendent de 8 mm sous les étriers. En fin de course avant, la plaque bute sur le montant avant, 5 mm après le parc : c'est la butée mécanique.

## Câblage

```text
Alimentation 24 V de l'imprimante                 Pilote TMC2209 (mode autonome)
  +24 V ──[ fusible 2 A ]──┬───────────────────── VM
  GND ─────────────────────┼──┬────────────────── GND (puissance)
                           └─┤├─┘ ≥ 100 µF / 35 V, au plus près du pilote
                                                  A1 A2 ── bobine A ┐ moteur d'extrudeur
                                                  B1 B2 ── bobine B ┘ Creality 42-40
Arduino Uno / Nano (USB vers l'hôte Klipper)
  D2  ─────────────────────────────────────────── STEP
  D3  ─────────────────────────────────────────── DIR
  D4  ─────────────────────────────────────────── EN
  5V  ─────────────────────────────────────────── VIO ── MS1 ── MS2
  GND ─────────────────────────────────────────── GND (logique) ── PDN_UART
  D9  ── NC   micro-rupteur avant (parc)     C ── GND
  D10 ── NC   micro-rupteur arrière (départ) C ── GND
```

- **Masse commune** : la masse de l'Arduino et celle du 24 V se rejoignent au pilote.
- **MS1 et MS2 à VIO** : 16 micro-pas (`microsteps: 16`). **PDN_UART à GND** : le TMC2209 réduit son courant à l'arrêt.
- **Contacts en NC** (commun C à la masse, NC à la broche, rappel interne) : un fil coupé se lit comme un contact enfoncé. Les macros le détectent : origine impossible, ou contact arrière enfoncé au parc.
- **Bobines** : repérer les paires à l'ohmmètre (quelques ohms entre les deux fils d'une même bobine). Ne jamais brancher ni débrancher le moteur sous tension.
- Un petit radiateur collé sur le pilote est conseillé.

Broches selon la carte (le premier nom est celui de `lame.cfg`, à remplacer pour une autre carte) :

| Fonction | Broche AVR (Uno/Nano) | Uno/Nano | Mega 2560 | Leonardo/Micro |
|---|---|---|---|---|
| STEP | `PD2` | D2 | `PE4` (D2) | `PD1` (D2) |
| DIR | `PD3` | D3 | `PE5` (D3) | `PD0` (D3) |
| EN | `!PD4` | D4 | `!PG5` (D4) | `!PD4` (D4) |
| Fin de course avant | `^PB1` | D9 | `^PH6` (D9) | `^PB5` (D9) |
| Contact arrière | `^PB2` | D10 | `^PB4` (D10) | `^PB6` (D10) |

Courant du moteur : **0,4 A efficaces au départ**, soit environ 25 N de poussée sur la courroie (poulie de rayon 6,37 mm), à ajuster au peson à la [mise en service](#mise-en-service). Ne pas dépasser 0,7 A. Le réglage se fait au potentiomètre du pilote, en mesurant Vref entre le potentiomètre et GND, moteur à l'arrêt :

| Pilote | Vref pour 0,4 A | Formule | Micro-pas 1/16 |
|---|---|---|---|
| TMC2209 (modules BTT, FYSETC courants) | 0,56 V | I efficace ≈ 0,71 × Vref (vérifier la fiche du module) | MS1 et MS2 à VIO |
| DRV8825 | 0,28 V | I crête = 2 × Vref | M2 à l'état haut, RESET relié à SLEEP |
| A4988 | 0,30 V (résistance 0,068 Ω) ou 0,45 V (R100, 0,1 Ω) | I crête = Vref / (8 × Rs) | MS1 à MS3 à l'état haut, RESET relié à SLEEP |

## Flash de l'Arduino

Sur l'hôte Klipper, avec une configuration de compilation séparée pour ne pas écraser celle de la carte de l'imprimante :

```bash
cd ~/klipper
make clean KCONFIG_CONFIG=config.ejecteur
make menuconfig KCONFIG_CONFIG=config.ejecteur   # Atmega AVR, atmega328p, 16 MHz
make KCONFIG_CONFIG=config.ejecteur
ls -l /dev/serial/by-path/                       # repérer l'Arduino (le brancher seul en plus de la carte)
sudo service klipper stop
make flash KCONFIG_CONFIG=config.ejecteur FLASH_DEVICE=/dev/serial/by-path/<chemin-de-l-arduino>
sudo service klipper start
```

- `make flash` appelle avrdude avec le protocole `arduino` à sa vitesse par défaut (115 200 bauds). Un Nano à ancien chargeur (« old bootloader ») se flashe à la main : `avrdude -patmega328p -carduino -b57600 -P/dev/serial/by-path/<chemin> -D -Uflash:w:out/klipper.elf.hex:i`.
- Mega 2560 : processeur `atmega2560`. Leonardo/Micro : `atmega32u4`, flash par le chargeur USB (double appui sur reset si besoin).
- Avant de recompiler pour la carte de l'imprimante, lancer `make clean`. Après chaque mise à jour de Klipper, reflasher aussi l'Arduino : Klipper refuse un microcontrôleur d'une autre version.

## Installation dans Klipper

1. Copier [lame.cfg](klipper/lame.cfg) dans `~/printer_data/config/` (gestionnaire de fichiers de Mainsail).
2. Remplacer `serial:` de `[mcu ejecteur]` par le chemin de l'Arduino. Si l'Arduino et la carte de l'imprimante sont deux CH340 (identifiant USB 1a86), leurs chemins `by-id` sont identiques : passer **les deux** `[mcu]` en `/dev/serial/by-path/`.
3. Ajouter `[include lame.cfg]` au `printer.cfg` **actif** (celui de l'imprimante, pas le modèle provisoire [ender-5/klipper/printer.cfg](../klipper/printer.cfg)). Ne pas inclure `ejector.cfg` en même temps.
4. Vérifier dans la configuration active :
   - `[exclude_object]` présent (nécessaire aux contrôles de zone) ;
   - aucune autre macro `G28` ni `[homing_override]` : `lame.cfg` redéfinit `G28` (`rename_existing: G28.1`). `[safe_z_home]` reste compatible ;
   - `position_max` de `[stepper_z]` égal à la course réelle (la hauteur de pièce admise en dépend).
5. Pour une autre carte qu'un Uno/Nano, adapter les broches ([câblage](#câblage)).
6. `FIRMWARE_RESTART`. Mainsail doit afficher le microcontrôleur `ejecteur` sans erreur. `variable_verifie` reste à `False` jusqu'à la fin de la mise en service.

## Mise en service

Plateau vide, verre en place, main près de l'arrêt d'urgence. Toutes les commandes se tapent dans la console de Mainsail.

1. **Contacts.** Pousser la lame au parc à la main (moteur coupé), puis `G28` et `G1 Z290` (plateau tout en bas). `QUERY_ENDSTOPS` doit indiquer `manual_stepper lame:TRIGGERED` et `QUERY_BUTTON BUTTON=lame_arriere` doit répondre `lame_arriere: RELEASED`. `LAME_COUPER` (le `G28` a alimenté le moteur), puis, lame poussée à la main à mi-course : fin de course avant `open`. Lame poussée jusqu'au fond : `lame_arriere: PRESSED`. Revenir à mi-course (environ 100 mm du parc).
2. **Sens du moteur.** `MANUAL_STEPPER STEPPER=lame SET_POSITION=100`, `MANUAL_STEPPER STEPPER=lame ENABLE=1`, puis `MANUAL_STEPPER STEPPER=lame MOVE=110 SPEED=5` : la lame doit **reculer** de 10 mm. Si elle avance : `LAME_COUPER`, inverser `dir_pin` (ajouter ou retirer `!`), `FIRMWARE_RESTART`, puis reprendre les étapes 1 et 2.
3. **Origine.** `LAME_ORIGINE` : la lame revient au parc, recule de 10 mm, puis refait lentement son origine. Réponse attendue : `Lame au parc, origine faite`. `LAME_CONTROLE_PARC` répond `Lame au parc`.
4. **Course.** `MANUAL_STEPPER STEPPER=lame MOVE=237 SPEED=20` : la lame va au départ sans rien toucher, `QUERY_BUTTON BUTTON=lame_arriere` répond `lame_arriere: PRESSED`. Les patins sont au-dessus de la bande arrière du verre. Puis `LAME_ORIGINE`.
5. **Effort.** Attacher une ficelle du bras au montant arrière, peson intercalé et ficelle tendue, lame vers le milieu de la course (`MANUAL_STEPPER STEPPER=lame MOVE=100 SPEED=20` avant d'attacher). Puis `MANUAL_STEPPER STEPPER=lame MOVE=80 SPEED=5` : relever l'effort maximal quand le moteur saute des pas. Viser **20 à 30 N**. Ajuster Vref par paliers de 0,1 A, sans dépasser 0,7 A. Détacher la ficelle, puis `LAME_ORIGINE` (la position est perdue après des pas sautés).
6. **Mesure de `z_touche`.** `LAME_CONTACT Z=110` si la hauteur du longeron a été réglée au [montage](#montage), sinon `LAME_CONTACT` seul (départ plateau en bas). La lame se place au milieu du verre. Monter le plateau (Z décroissant) jusqu'à environ 10 mm des patins, puis par pas de 1 mm et de 0,1 mm, jusqu'à pincer une feuille sous chaque patin, sans dépasser 3 mm après le premier contact. Noter le Z du **premier** contact (le plus grand). L'écart entre les deux patins doit rester inférieur à 1 mm, sinon reprendre l'horizontalité du longeron et du bras. Puis `LAME_CONTACT FIN=1`.
7. **Report.** Inscrire ce Z dans `variable_z_touche` de `lame.cfg` : il doit être au moins égal à `z_touche_min` (79) ; en dessous, le bras passerait à moins de 5 mm du plan de la buse : descendre le longeron et remesurer. Le reporter aussi dans `z_touche` du modèle pour que son `echo` donne la bonne `hauteur_max`. Si les relevés ont modifié le modèle, reporter ses autres valeurs `echo` ([relevés](#relevés-avant-impression)). Puis `FIRMWARE_RESTART`.
8. **Plan.** `G28`, puis `LAME_PLAN HEIGHT=20 ZONE=1` : affiche la zone, les Z de retour et de raclage et les blocages, sans aucun mouvement. Seul `mise en service non validee` doit apparaître dans les blocages.
9. **Essai à vide.** `LAME_ESSAI` : cycle complet sans attente, patins à 10 mm au-dessus du verre. Vérifier la descente du plateau, le recul jusqu'au contact arrière, la remontée, le retour et le message final.
10. **Validation.** Passer `variable_verifie: True`, puis `FIRMWARE_RESTART`, `G28` et `LAME_EJECTER WAIT=0 HEIGHT=0 ZONE=1` plateau vide : premier raclage réel. Les patins doivent frotter tout le verre sans le déplacer ni sauter. Faire ensuite une impression de quelques petits cubes en PLA avec `END_PRINT_LAME` ([utilisation](#utilisation)), en surveillant le cycle.

## Utilisation

Dans OrcaSlicer, créer des préréglages dérivés (les bundles du dépôt restent inchangés, voir [orca_profiles](../orca_profiles/README.md)) :

- **Imprimante → G-code de fin** : remplacer `END_PRINT` par `END_PRINT_LAME HEIGHT={max_layer_z}`.
- **Processus → Autres → « Exclude objects »** : à activer, car il est désactivé (`exclude_object = 0`) dans les quatre bundles. Sans emprise des objets, `LAME_EJECTER` refuse de racler.
- **Imprimante → « Bed exclude area »** (`bed_exclude_area`) : `0x184, 200x184, 200x200, 0x200`, pour qu'Orca ne place rien dans la bande arrière que la lame ne racle pas.
- La ligne de purge de `START_PRINT` (Y 5, X 10 à 110) est dans la zone : elle part avec les pièces.

En fin d'impression, `END_PRINT_LAME` coupe les chauffes, rétracte, descend le plateau de 5 mm puis lance `LAME_EJECTER`. L'attente du refroidissement peut durer longtemps : l'impression reste « en cours » dans Mainsail jusqu'à la fin du raclage, puis `M84` coupe les moteurs, lame comprise. Pas d'enchaînement automatique : avant chaque impression, vérifier que le plateau est vide et vider la zone de chute. L'utilisateur lance toujours lui-même l'impression suivante.

| Commande | Rôle |
|---|---|
| `END_PRINT_LAME HEIGHT=<mm>` | Fin d'impression avec raclage, à la place de `END_PRINT`. La hauteur retenue est la plus grande entre `HEIGHT` et le Z courant. |
| `LAME_EJECTER` | Cycle complet. Options : `HEIGHT` (hauteur des pièces, 190 par défaut), `TEMP` (30 °C), `DWELL` (60 s), `WAIT=0` (sans attente), `ZONE=1` (accepte l'absence d'emprise après contrôle visuel), `ESSAI=1`, `DRY=1`. |
| `LAME_PLAN` | Affiche la zone, les Z et les blocages, sans aucun mouvement (mêmes options). |
| `LAME_ESSAI` | Cycle à vide, sans attente, patins à 10 mm du verre. Seule commande de raclage acceptée tant que `variable_verifie` est `False`. |
| `LAME_ORIGINE` | Ramène la lame au parc et refait son origine. Exige Z référencé et au moins égal à `z_touche`. |
| `LAME_CONTROLE_PARC` | Vérifie que la lame est au parc, sans mouvement. |
| `LAME_COUPER` | Coupe le moteur de la lame pour la déplacer à la main. |
| `LAME_CONTACT [Z=<mm>]`, `LAME_CONTACT FIN=1` | Mesure de `z_touche` ([mise en service](#mise-en-service)). |
| `G28` | Refuse si la lame n'est pas au parc, puis l'y maintient moteur alimenté jusqu'au `M84`. |

Après une impression terminée par un `END_PRINT` ordinaire, le `M84` a déréférencé les axes : `LAME_EJECTER` refuse et la pièce se retire à la main. Ne jamais faire `G28` avec une pièce sur le plateau.

## Sécurités

Avant tout mouvement, `LAME_EJECTER` refuse si :

- la mise en service n'est pas validée (`variable_verifie: False`), sauf pour `LAME_ESSAI` ;
- X, Y ou Z ne sont pas référencés ;
- un objet étiqueté sort de la zone éjectable (X −7,5 à 227,5, Y ≤ 184) ou n'a pas d'emprise connue, ou aucun objet n'est étiqueté (sauf `ZONE=1`) ;
- la hauteur des pièces dépasse 190 mm ou la course Z ;
- `z_touche` est inférieur à `z_touche_min`, le soulèvement dépasse la course des patins, ou les limites du `[manual_stepper lame]` ne couvrent pas la course ;
- la lame n'est pas au parc, ou le contact arrière est enfoncé alors qu'elle y est (fil coupé).

Pendant le cycle :

- le plateau descend au-dessus des pièces (+5 mm) avant que la lame recule ; elle passe au-dessus d'elles ;
- si le contact arrière n'est pas atteint (obstacle, pas sautés), le plateau ne remonte pas et le cycle s'arrête ;
- les patins ne reçoivent que leur poids, et la poussée est limitée par le courant du moteur ;
- à la fin, le plateau redescend de 5 mm, et l'absence de retour au parc arrête tout avec un message.

En dehors du cycle : `G28` refuse si la lame n'est pas au parc, et le moteur la maintient au parc pendant l'impression. `LAME_ORIGINE` refuse si le plateau peut être sur le trajet. `END_PRINT_LAME` dégage la buse de 5 mm même si le raclage est refusé, après avoir coupé les chauffes.

## Reprise après une erreur

Une erreur arrête la macro : le reste du cycle et le `M84` ne sont pas exécutés et les moteurs restent alimentés. Lire le message en entier dans la console.

| Message (extrait) | Cause probable | Que faire |
|---|---|---|
| `mise en service non validee` | `variable_verifie: False`. | Terminer la [mise en service](#mise-en-service), ou retirer la pièce à la main. |
| `axes non references` | Redémarrage ou `M84` depuis la fin de l'impression. | Retirer la pièce à la main, sans `G28` avant. |
| `objet ... hors zone ejectable`, `hauteur de piece ... hors limites` | Pièce dans la bande arrière, trop haute ou hors des bords. | Retirer à la main. Régler la zone exclue dans Orca. |
| `aucun objet etiquete`, `sans emprise connue` | « Exclude objects » désactivé dans Orca. | L'activer. Ou, après contrôle visuel de la zone, `LAME_EJECTER ZONE=1 HEIGHT=<mm>`. |
| `lame absente du parc` | Lame déplacée, fin de course déréglé. | Ne pas bouger le plateau. Contrôler la trajectoire, puis `LAME_ORIGINE` si Z est référencé et au moins à `z_touche`, sinon `LAME_COUPER` et ramener la lame au parc à la main. |
| `contact arriere enfonce alors que la lame est au parc` | Fil du contact arrière coupé ou débranché (contact NC). | Vérifier le câblage avec `QUERY_BUTTON BUTTON=lame_arriere`. |
| `la lame n'a pas atteint le contact arriere` | Obstacle, pas sautés, came ou contact arrière déréglé. Plateau resté bas. | Contrôler la course, puis `LAME_ORIGINE`. |
| `la lame n'est pas revenue au parc` | Pièce collée, ou obstacle. Lame sur le verre. | Ne faire ni `G28` ni remonter le plateau. Dégager la pièce, puis `LAME_ORIGINE`. |
| `Origine de la lame impossible : fin de course avant toujours enfonce` | Came, câblage (fil coupé) ou moteur inversé. | `LAME_COUPER`, vérifier `QUERY_ENDSTOPS` en bougeant la lame à la main, sinon inverser `dir_pin`. |
| `No trigger on manual_stepper lame after full movement` | Le fin de course avant ne s'est jamais déclenché : rupteur déréglé ou en court-circuit. La lame a buté au montant. | `LAME_COUPER`, régler le rupteur ([montage](#montage), étape 9), puis `LAME_ORIGINE`. |
| `Origine refusee : plateau non reference ou plus haut que Z` | Le recul de 10 mm ferait passer la lame sous le plateau. | `G28` si la lame est au parc puis `G1 Z` indiqué ; sinon `LAME_COUPER` et ramener la lame au parc à la main. |
| `Referencer les axes (G28) plateau vide avant LAME_CONTACT`, `Z de depart ... hors limites` | Mesure lancée trop tôt ou Z hors limites. | `G28` plateau vide, Z de départ entre `z_touche_min` et la course Z. |

## Limites connues

- **Rien n'est encore validé sur la machine** : effort réel, décollement des pièces, maintien du verre et usure des patins restent à constater. Les macros sont testées en simulation seulement.
- La lame ne décolle que ce qui s'est décollé en refroidissant. Une pièce trop collée bloque le retour, et le cycle s'arrête sans forcer davantage que le courant du moteur.
- Les pièces très fines ou souples peuvent se plier sous l'arête au lieu de glisser. Les pièces hautes et étroites basculent vers l'avant.
- La bande arrière du verre (au-delà de Y 184 en coordonnées machine) n'est pas raclée : elle reçoit les patins au départ.
- Les pièces tombent devant le plateau, dans le bas du cadre ou hors de la machine. Prévoir un bac et vider la zone de chute : aucun câble ni ventilateur ne doit s'y trouver.
- `z_touche` est à remesurer après tout changement de verre, de `z_offset`, de hauteur du longeron ou d'usure visible des patins.
- Un patin usé se réimprime : surveiller l'arête.

## Régénérer

Depuis `ender-5/ender5pro_ejector_v2`, en bash. Sous PowerShell 7.3 ou plus, les options `-D 'piece="…"'` s'écrivent telles quelles, mais les boucles et la variable `$o` sont à adapter (tableau passé avec `@o`) :

```bash
for p in etrier butee plaque_chariot support_moteur support_renvoi support_fin_course; do
  openscad --hardwarnings -D "piece=\"$p\"" -o stl/lame/$p.stl cad/lame_ejecteur.scad
done
for s in 1 2; do
  openscad --hardwarnings -D 'piece="patin"' -D "segment=$s" -o stl/lame/patin_$s.stl cad/lame_ejecteur.scad
done
uv run cad/controle_lame.py
openscad -o /tmp/lame.echo cad/lame_ejecteur.scad && cat /tmp/lame.echo   # valeurs à reporter dans lame.cfg

o="--imgsize=1600,1100 --colorscheme=Tomorrow"
openscad $o --camera=60,90,20,58,0,32,820 --autocenter --viewall -o plans/lame_assemblage.png cad/lame_ejecteur.scad
openscad $o -D 'piece="dessus"' --camera=90,130,0,0,0,0,700 --projection=ortho --autocenter --viewall -o plans/lame_dessus.png cad/lame_ejecteur.scad
openscad $o -D 'etat="parc"' -D 'etiquettes=false' --camera=-95,-20,30,60,0,240,260 -o plans/lame_entrainement.png cad/lame_ejecteur.scad
openscad $o -D 'piece="coupe"' --render --backend=manifold --camera=400,22,30,60,22,30 --projection=ortho --viewall --autocenter -o plans/lame_profil.png cad/lame_ejecteur.scad
```

- Un `assert` arrête l'export si une cote rend l'ensemble incohérent : lire le message, corriger le relevé ou le paramètre.
- `--backend=manifold` demande une version récente d'OpenSCAD. Les fichiers du dépôt ont été produits avec OpenSCAD 2026.10.05 ; une autre version peut donner des images légèrement différentes.
- **Guidage à droite** : ajouter `-D 'cote="droite"'` à toutes les commandes. Tout passe en miroir, pièces comprises (le patin 1 est alors à droite). Les valeurs Klipper ne changent pas, sauf peut-être `dir_pin`. Les dégagements et le montage s'appliquent au côté droit.
