# Optimisation de la Creality Ender 5 Pro

Guide d'amélioration d'une Ender 5 Pro avec, comme moyens disponibles, **un vieux laptop** (qui devient le cerveau de l'imprimante) et **des outils pour fabriquer des pièces**.

Les optimisations sont classées par domaine, puis reprises dans une [feuille de route priorisée](#12-feuille-de-route-priorisée) à la fin. Les prix et les vitesses sont des ordres de grandeur.

## État de la machine

Mise à jour du 28 novembre 2026.

| Modification | État |
|---|---|
| Jambes de force du plateau | **Installé** |
| Direct drive actuel | **Installé** ; Micro Swiss NG REVO commandé, installation en attente |
| BLTouch | **Installé** |
| Klipper sur le laptop | Prochaine étape, si ce n'est pas déjà fait |

Ces trois modifications changent la masse de la tête, la géométrie du plateau et la prise d'origine en Z. Elles ne donnent leur plein effet qu'une fois **mises en service** :

1. Contrôles mécaniques après montage ([section 3](#3-remise-à-niveau-mécanique-gratuit)).
2. `printer.cfg` adapté à la sonde et au nouvel extrudeur ([section 5.1](#51-ajouts-à-printercfg)).
3. Calibrations dans l'ordre de la [section 5.2](#52-ordre-de-calibration) : sonde, vis, maillage, puis extrudeur, Pressure Advance et rétraction courte.
4. Input Shaper ([section 5.3](#53-input-shaper)), devenu prioritaire puisque la tête est plus lourde.

Si la machine tourne encore sous Marlin, les mêmes réglages existent (`M92 E` pour les pas de l'extrudeur, `M851` pour le décalage de la sonde, `G29` pour le maillage), mais ils seront à refaire après le passage à Klipper.

Les fichiers de configuration Klipper préparés pour la machine, avec leurs prérequis et leur guide de première mise en service, se trouvent dans le [dossier klipper](./klipper/README.md).

Pour choisir les matériaux et leurs marques, voir le [guide des filaments](./README-filaments.md).

### Commandes en cours

| Pièce | État et notes |
|---|---|
| [Micro Swiss NG REVO pour Ender 5 / 5 Pro / 5 Plus](https://www.3dprima.com/spare-parts-accessories/upgrades/extruder-upgrades/micro-swiss-ng-revo-direct-drive-extruder-for-creality-ender-5-5-pro-5-plus_29066_10994) | **Commandé**. Remplace le direct drive actuel et apporte l'extrudeur NG avec hotend E3D Revo et HeaterCore 24 V. |
| [Pack de buses E3D RapidChange Revo en laiton](https://www.3dprima.com/spare-parts-accessories/manufacturers/e3d/e3d-rapidchange-revo-brass-1-75mm-variety-nozzle-pack_27710_9171) | **Commandé**. Buses de 0,25, 0,60 et 0,80 mm ; elles sont spécifiques au système Revo. |

Après réception, vérifier que les deux commandes sont complètes et que le kit est bien la version Ender 5/5 Pro. Le montage et les réglages ci-dessous ne s'appliquent qu'après installation.

## Sommaire

1. [Points de départ et limites de la machine](#1-points-de-départ-et-limites-de-la-machine)
2. [Sécurité avant tout](#2-sécurité-avant-tout)
3. [Remise à niveau mécanique (gratuit)](#3-remise-à-niveau-mécanique-gratuit)
4. [Le laptop comme hôte Klipper](#4-le-laptop-comme-hôte-klipper)
5. [Configuration et calibration Klipper](#5-configuration-et-calibration-klipper)
6. [Extrusion et hotend](#6-extrusion-et-hotend)
7. [Plateau et axe Z](#7-plateau-et-axe-z)
8. [Mouvement X/Y et électronique](#8-mouvement-xy-et-électronique)
9. [Refroidissement, bruit et enceinte](#9-refroidissement-bruit-et-enceinte)
10. [Slicer et filament](#10-slicer-et-filament)
11. [Pièces à fabriquer soi-même](#11-pièces-à-fabriquer-soi-même)
12. [Feuille de route priorisée](#12-feuille-de-route-priorisée)
13. [Ressources](#13-ressources)

---

## 1. Points de départ et limites de la machine

| Élément | Configuration actuelle | Limite principale |
|---|---|---|
| Volume | 220 × 220 × 300 mm | — |
| Cinématique | Cartésienne, châssis cubique, le plateau ne bouge qu'en Z | Le portique X (avec son moteur) est lourd à déplacer en Y |
| Axe Z | Plateau en porte-à-faux **renforcé par des jambes de force**, 2 tiges lisses, 1 vis trapézoïdale | Une seule vis d'entraînement ; le défaut de planéité restant est compensé par le maillage |
| Nivellement | **BLTouch** | Décalages et maillage à calibrer |
| Extrusion | **Direct drive** | Tête plus lourde : accélérations à revalider par l'Input Shaper |
| Hotend | Hotend actuel jusqu'au montage du **Micro Swiss NG REVO commandé** | Vérifier le hotend actuel avant de dépasser 240 °C. Le Revo livré avec le NG utilise son HeaterCore 24 V et est prévu jusqu'à 300 °C avec le capteur adapté. |
| Carte mère | Creality V4.2.2 (TMC2208) ou V4.2.7 (TMC2225), 32 bits | Pilotes en mode autonome, non réglables par logiciel |
| Firmware | Marlin Creality | Accélérations basses (~500 mm/s²), pas de compensation de résonance |

À vérifier avant de commencer : **ouvrir le boîtier électronique et lire la référence de la carte**. Les tout premiers exemplaires (2019) ont une carte 8 bits V1.1.5 ; la procédure de flashage Klipper est alors différente.

Trois leviers apportent l'essentiel du gain :

1. **Klipper sur le laptop** : vitesse, qualité, confort d'utilisation, pour 0 €. C'est le levier qui reste à actionner.
2. **Rigidifier le plateau** : fait (jambes de force), complété par le BLTouch.
3. **Extrusion** : direct drive actuel installé ; le Micro Swiss NG REVO commandé apportera le nouvel extrudeur et un hotend tout métal. Le débit restera à mesurer après montage.

---

## 2. Sécurité avant tout

- **Protection thermique** : Klipper l'active par défaut (`verify_heater`). Ne jamais la désactiver.
- **Borniers à vis** : les fils étamés d'origine se desserrent en chauffant. Couper l'étamage et sertir des **embouts de câblage**, puis resserrer.
- **Connecteur du lit** : contrôler qu'il n'a pas bruni. Ajouter un serre-câble pour que le câble ne travaille pas au niveau des soudures.
- **Sélecteur de tension de l'alimentation** : vérifier qu'il est sur 230 V.
- **PTFE** : au-delà de 240 à 250 °C il se dégrade et dégage des fumées toxiques. Limiter `max_temp` à 250 tant que le hotend contient du PTFE jusqu'à la buse. Vérifier ce point sur le direct drive installé : certains sont tout métal, d'autres non.
- **Faisceau de la tête** : avec le direct drive et le BLTouch, davantage de fils bougent avec la tête. Les brider près de la tête (décharge de traction) et vérifier qu'ils ne frottent ni ne se tendent sur toute la course.
- **Détecteur de fumée** au-dessus de l'imprimante, et prise connectée pour couper l'alimentation à distance.
- **Batterie du laptop** : si elle est gonflée, la retirer et faire tourner le laptop sur secteur.

---

## 3. Remise à niveau mécanique (gratuit)

À faire avant toute calibration logicielle, sinon on compense des défauts mécaniques.

- **Équerrage du châssis** : desserrer, plaquer les profilés sur une surface plane, contrôler à l'équerre, resserrer en croix.
- **Équerrage du portique X** : amener le portique en butée, vérifier que les deux côtés touchent en même temps. Sinon desserrer une poulie de l'arbre Y, recaler, resserrer.
- **Poulies** : une vis sans tête de chaque poulie doit porter sur le méplat de l'arbre. Une goutte de frein-filet faible.
- **Courroies** : tendues, sans excès. Une tension excessive fatigue l'arbre traversant du moteur Y.
- **Galets excentriques** : régler pour supprimer le jeu, mais le galet doit encore pouvoir tourner à la main avec une légère résistance.
- **Vis Z** : desserrer l'écrou laiton d'un quart de tour pour qu'il s'aligne seul, nettoyer puis lubrifier (graisse PTFE ou lithium). Vérifier le serrage du coupleur moteur.
- **Tiges Z** : nettoyer, une goutte d'huile fine.
- **Arrivée du filament** : avec le direct drive, le long tube Bowden n'a plus lieu d'être. Vérifier que le filament arrive par le haut sans coude serré et que la bobine se déroule sans tirer sur la tête.
- **Jambes de force** : faire monter et descendre le plateau sur toute la course, d'abord à la main moteurs coupés, pour vérifier l'absence de point dur. Si le plateau force, desserrer les jambes, laisser le chariot s'aligner sur les tiges, resserrer.
- **Tête** : aucun jeu sur le direct drive ni sur le support du BLTouch en tirant à la main. Pointe de la sonde rentrée : plus haute que la buse. Pointe sortie : plus basse que la buse.
- **Buse** : resserrer à chaud (environ 230 °C), sans forcer.
- **Support** : poser l'imprimante sur une surface lourde et rigide (dalle béton sur mousse) ; cela réduit le bruit et les vibrations parasites.

---

## 4. Le laptop comme hôte Klipper

Klipper déporte les calculs sur un ordinateur ; la carte de l'imprimante ne fait plus qu'exécuter. Un vieux laptop est bien plus puissant qu'un Raspberry Pi et apporte un écran, un clavier, une webcam et une batterie qui sert d'onduleur.

### 4.1 Système

1. Installer une distribution légère sans bureau : **Debian** ou **Ubuntu Server** (64 bits).
2. Créer un utilisateur dédié, activer SSH, fixer l'adresse IP (réservation DHCP sur la box).
3. Empêcher la mise en veille à la fermeture du capot, dans `/etc/systemd/logind.conf` :

   ```ini
   HandleLidSwitch=ignore
   HandleLidSwitchExternalPower=ignore
   HandleLidSwitchDocked=ignore
   ```

   Puis :

   ```bash
   sudo systemctl restart systemd-logind
   sudo systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target
   ```

### 4.2 Klipper, Moonraker et l'interface web

Le script KIAUH installe tout par menu :

```bash
sudo apt update && sudo apt install -y git
cd ~ && git clone https://github.com/dw-0/kiauh.git
./kiauh/kiauh.sh
```

Installer dans l'ordre : **Klipper**, **Moonraker**, **Mainsail** (ou Fluidd). En option :

- **KlipperScreen** : transforme l'écran du laptop en panneau de contrôle.
- **Crowsnest** : diffuse la webcam du laptop (surveillance, timelapse).
- **moonraker-timelapse**, **Spoolman** (suivi des bobines), **Obico** (détection d'échecs).

### 4.3 Flasher la carte (V4.2.2 / V4.2.7)

```bash
cd ~/klipper
make menuconfig
```

Réglages : processeur **STM32F103**, **bootloader 28KiB**, interface **Serial (on USART1 PA10/PA9)**.

```bash
make
```

1. Copier `out/klipper.bin` sur une carte SD formatée en FAT32.
2. Le renommer avec un nom **différent du dernier fichier flashé** et finissant par `.bin` (par exemple `klipper-2026-11-27.bin`).
3. Éteindre l'imprimante, insérer la carte, rallumer, attendre une dizaine de secondes.

L'écran d'origine reste vide tant que Klipper n'est pas configuré ; c'est normal.

### 4.4 Connexion

Relier le laptop à l'imprimante en USB, puis :

```bash
ls /dev/serial/by-id/*
```

Reporter le chemin dans la section `[mcu]` de `printer.cfg`. Partir du fichier fourni par Klipper : `~/klipper/config/printer-creality-ender5pro-2020.cfg`.

Problèmes courants :

- **Aucun périphérique listé sous Ubuntu** : le paquet `brltty` accapare la puce série CH340. `sudo apt remove brltty`, puis rebrancher.
- **La carte reste alimentée par l'USB imprimante éteinte** : masquer la broche 5 V du câble USB avec un morceau d'adhésif.

Le retour au firmware d'origine reste possible à tout moment en flashant le `.bin` Creality par carte SD.

---

## 5. Configuration et calibration Klipper

### 5.1 Ajouts à `printer.cfg`

Valeurs de départ prudentes, à affiner avec les calibrations ci-dessous. Elles tiennent compte du BLTouch et du direct drive.

```ini
[printer]
kinematics: cartesian
max_velocity: 200
max_accel: 2500
square_corner_velocity: 5.0
max_z_velocity: 5
max_z_accel: 100

[extruder]
max_temp: 250              # hotend actuel; voir réglages Revo après montage
pressure_advance: 0.0      # à calibrer

[firmware_retraction]
retract_length: 0.8        # direct drive : 0,5 à 1,5 mm
retract_speed: 35
unretract_speed: 35

[gcode_arcs]
resolution: 0.1

[exclude_object]

[bltouch]
sensor_pin: ^PB1
control_pin: PB0
x_offset: 0                # à mesurer : position de la sonde par rapport à la buse
y_offset: 0
z_offset: 0                # à calibrer avec PROBE_CALIBRATE

[safe_z_home]
home_xy_position: 110, 110 # centre du lit, corrigé des décalages de la sonde
z_hop: 10

[bed_mesh]
speed: 120
horizontal_move_z: 5
mesh_min: 20, 20           # coordonnées de la sonde, pas de la buse
mesh_max: 200, 200
probe_count: 5, 5

[screws_tilt_adjust]       # position de la buse quand la sonde est au-dessus de chaque vis
screw1: 30, 30
screw2: 190, 30
screw3: 190, 190
screw4: 30, 190
screw_thread: CW-M4
```

Modifications à faire dans les sections existantes du fichier de base :

- **`[stepper_z]`** : remplacer `endstop_pin: ^PA7` par `endstop_pin: probe:z_virtual_endstop`, supprimer la ligne `position_endstop`, ajouter `position_min: -3`.
- **Après montage du Micro Swiss NG REVO**, régler `rotation_distance: 8` comme valeur de départ (400 pas/mm avec moteur 200 pas et 16 micropas), puis calibrer par extrusion lente de 100 mm. Cette valeur est spécifique à l'extrudeur NG : ne pas réutiliser celle de l'extrudeur précédent ni l'exemple d'un Sprite.
- **`[extruder]`, capteur de température** : le HeaterCore Revo standard utilise `sensor_type: ATC Semitec 104NT-4-R025H42G`. Après son installation, remplacer le type de capteur de l'ancien hotend par celui correspondant au HeaterCore effectivement livré. Régler `max_temp: 300` uniquement avec ce HeaterCore et cette thermistance ; ne jamais dépasser la limite de la pièce la moins bien classée.
- **Tension du HeaterCore** : le kit commandé comprend un HeaterCore 24 V ; raccorder conformément à sa notice et au schéma de la carte. Vérifier la tension de l'alimentation avant mise sous tension.
- **`[extruder]`, `dir_pin`** : si l'extrudeur tourne à l'envers, ajouter ou retirer le `!`.
- **Courant du moteur d'extrudeur** : les direct drive utilisent souvent un petit moteur qui demande moins de courant que celui d'origine. Sur la carte Creality, il se règle au potentiomètre (Vref) ; suivre la valeur du fabricant, sinon le moteur chauffe.

Les broches `PB1` et `PB0` sont celles du connecteur BLTouch à 5 broches des cartes V4.2.2 et V4.2.7. Si les deux fils de signal de la sonde sont branchés sur le connecteur de fin de course Z, utiliser `sensor_pin: ^PA7`.

Macro de démarrage (l'origine de l'Ender 5 est à l'arrière droit, en X220 Y220) :

```ini
[gcode_macro START_PRINT]
gcode:
    {% set BED = params.BED|default(60)|float %}
    {% set HOTEND = params.HOTEND|default(205)|float %}
    M140 S{BED}
    M104 S150
    G28
    M190 S{BED}
    BED_MESH_CALIBRATE ADAPTIVE=1
    M109 S{HOTEND}
    G92 E0
    G1 X10 Y5 Z0.3 F6000
    G1 X110 E12 F1200
    G92 E0

[gcode_macro END_PRINT]
gcode:
    G91
    G1 E-2 Z5 F1800
    G90
    G1 X220 Y220 F6000
    TURN_OFF_HEATERS
    M107
    M84
```

### 5.2 Ordre de calibration

| # | Réglage | Commande ou méthode |
|---|---|---|
| 1 | Fonctionnement de la sonde | **Avant le premier `G28`** : `BLTOUCH_DEBUG COMMAND=pin_down`, `BLTOUCH_DEBUG COMMAND=pin_up`, puis `QUERY_PROBE` |
| 2 | PID buse | `PID_CALIBRATE HEATER=extruder TARGET=210` puis `SAVE_CONFIG` (à refaire : le hotend a changé) |
| 3 | PID lit | `PID_CALIBRATE HEATER=heater_bed TARGET=60` puis `SAVE_CONFIG` |
| 4 | Décalages X/Y de la sonde | Mesurer la distance buse-sonde, reporter dans `x_offset` et `y_offset`, ajuster `safe_z_home` et `bed_mesh` |
| 5 | Décalage Z de la sonde | `G28`, `PROBE_CALIBRATE`, test de la feuille de papier, `ACCEPT`, `SAVE_CONFIG` |
| 6 | Répétabilité de la sonde | `PROBE_ACCURACY` : un écart de quelques centièmes au plus, sinon chercher un jeu dans le support |
| 7 | Nivellement des vis | `SCREWS_TILT_CALCULATE`, lit chaud, à répéter jusqu'à stabilisation |
| 8 | Maillage | `BED_MESH_CALIBRATE` : contrôler dans Mainsail que l'écart total est faible, signe que les jambes de force jouent leur rôle |
| 9 | Extrudeur | Demander 100 mm à vitesse lente, mesurer. `rotation_distance = ancienne × mesuré / demandé` |
| 10 | Débit (flow) | Test de débit du slicer |
| 11 | Température | Tour de température, par filament |
| 12 | Pressure Advance | `TUNING_TOWER COMMAND=SET_PRESSURE_ADVANCE PARAMETER=ADVANCE START=0 FACTOR=.005` |
| 13 | Rétraction | Tour de rétraction entre 0,2 et 2 mm, après le Pressure Advance |
| 14 | Input Shaper | Voir ci-dessous |
| 15 | Débit volumétrique maximal | Test du slicer, fixe la vitesse réellement atteignable |

Repère pour le Pressure Advance en direct drive : 0,02 à 0,1. Le décalage Z se retouche ensuite en cours d'impression avec le « babystepping » de l'interface, puis `Z_OFFSET_APPLY_PROBE` et `SAVE_CONFIG`.

### 5.3 Input Shaper

Compense les résonances du châssis et supprime le « ghosting ». C'est ce qui permet de monter l'accélération.

- **Sans capteur** : imprimer la tour de test `ringing_tower.stl` de la documentation Klipper, mesurer l'écart entre les ondulations, en déduire la fréquence par axe.
- **Avec capteur (recommandé, 15 à 25 €)** : un laptop n'a pas de port SPI, donc prendre un **accéléromètre USB** (ADXL345 sur carte USB, type KUSBA ou équivalent) ou un ADXL345 câblé sur un Raspberry Pi Pico. Puis `SHAPER_CALIBRATE` et `SAVE_CONFIG`.

Sur l'Ender 5, les axes X et Y ont des fréquences très différentes (le Y déplace tout le portique) : les régler séparément.

### 5.4 Gains attendus

D'origine, on imprime vers 50 à 60 mm/s avec 500 mm/s² d'accélération. Après Klipper, Pressure Advance et Input Shaper, 100 à 150 mm/s avec 2500 à 4000 mm/s² sont réalistes sur la mécanique d'origine. Le direct drive alourdit la tête : c'est la mesure de l'Input Shaper qui dira quelle accélération reste tenable. Au-delà, c'est le débit du hotend qui limite.

---

## 6. Extrusion et hotend

| Amélioration | État | Apport | Coût |
|---|---|---|---|
| **Direct drive actuel** | **Installé** ; Micro Swiss NG REVO commandé | TPU, rétractions courtes (0,5 à 1,5 mm), Pressure Advance faible | — |
| **Micro Swiss NG REVO** | **Commandé, pas encore installé** | Extrudeur direct drive et hotend tout métal E3D Revo, HeaterCore 24 V, compatible Ender 5/5 Pro | Voir commande ci-dessus |
| **Pack de buses Revo en laiton** | **Commandé** : 0,25 / 0,60 / 0,80 mm | Détail (0,25), pièces fonctionnelles (0,60), lignes plus larges (0,80) ; buses interchangeables à froid et à la main | Voir commande ci-dessus |
| **Buse Revo haut débit** | À envisager seulement si le test de débit le justifie | Augmente le débit ; vérifier la compatibilité avec le Revo et le HeaterCore du kit | Variable |
| **Buse acier trempé** | Selon besoin | Filaments chargés (carbone, phosphorescent, bois) | 5 à 25 € |
| **Chaussette silicone** | À faire | Température plus stable | 2 € |
| **Détecteur de fin de filament** | À faire | Pause automatique | 5 à 15 € |

Après installation du Micro Swiss NG REVO :

- Configurer `rotation_distance: 8` comme valeur de départ, puis calibrer, vérifier le sens de rotation et régler le courant du moteur selon la notice ([section 5.1](#51-ajouts-à-printercfg)).
- Régler le capteur du HeaterCore Revo et le `max_temp` conformément à sa fiche ; refaire le PID de la buse.
- Refaire Pressure Advance et rétraction ; partir d'environ 1 mm de rétraction.
- Refaire l'Input Shaper : la tête est plus lourde.
- Dans le slicer, ramener la rétraction sous 1,5 mm ([section 10](#10-slicer-et-filament)).
- Le TPU devient imprimable : vitesse lente (20 à 30 mm/s), rétraction minimale.
- Le HeaterCore Revo standard est spécifié jusqu'à 300 °C avec sa thermistance correspondante ; ne pas dépasser la limite de l'élément le moins bien classé.

---

## 7. Plateau et axe Z

C'était le point faible de l'Ender 5 ; les jambes de force et le BLTouch en traitent l'essentiel.

- **Jambes de force du plateau** — *installé*. Elles suppriment l'affaissement à l'avant. Après la pose : vérifier la course Z ([section 3](#3-remise-à-niveau-mécanique-gratuit)) et refaire entièrement le nivellement, l'ancien réglage des vis n'est plus valable.
- **BLTouch** — *installé*. Configuration dans la [section 5.1](#51-ajouts-à-printercfg), mise en service dans la [section 5.2](#52-ordre-de-calibration). La sonde ne remplace pas le réglage des vis : `SCREWS_TILT_CALCULATE` indique de combien tourner chaque molette, et le maillage ne compense que le défaut restant.
- **Entretoises silicone** ou ressorts raides à la place des ressorts d'origine : le réglage tient des semaines.
- **Plaque acier ressort PEI** (texturée ou lisse) sur base magnétique : meilleure accroche, décollage facile.
- **Isolation sous le lit** (liège ou mousse aluminisée adhésive) : chauffe plus rapide, moins de consommation.
- **Double axe Z** (seconde vis et second moteur, ou courroie de synchronisation) : solution définitive au porte-à-faux, mais plus lourde à réaliser.
- **Rails linéaires en Z** : à envisager seulement si les tiges ou douilles d'origine ont du jeu.

---

## 8. Mouvement X/Y et électronique

### Mécanique

- **Courroies de qualité** (GT2 renforcées fibre de verre) et **tendeurs** réglables.
- **Rails linéaires MGN12** en X, puis en Y : plus rigides et plus durables que les galets. Les supports peuvent être imprimés ou usinés.
- **Allègement de la tête** : un chariot plus léger autorise plus d'accélération.
- **Conversion CoreXY** (projet ZeroG **Mercury One.1**, conçu pour les Ender 5) : les deux moteurs X/Y deviennent fixes, le portique s'allège. C'est la transformation la plus ambitieuse : 300 à 500 mm/s et plus de 10 000 mm/s² deviennent possibles, au prix d'une reconstruction quasi complète (rails, courroies, moteur supplémentaire, pièces à imprimer en ABS/ASA).

### Électronique

- **Carte avec pilotes TMC2209 en UART** (par exemple BTT SKR Mini E3 V3, au format de la carte d'origine) : réglage des courants dans `printer.cfg`, mode silencieux ou couple au choix, prise en origine sans interrupteurs, sorties ventilateur supplémentaires. À prévoir surtout avant un double Z ou une conversion CoreXY.
- **Ventilateur de carte piloté** par Klipper (`[controller_fan]`) : il ne tourne que lorsque les moteurs sont actifs.
- **Prise connectée** (Tasmota, Shelly…) déclarée dans Moonraker : allumage et extinction depuis l'interface, coupure automatique en fin d'impression.
- **Éclairage LED** de la zone d'impression, utile pour la webcam.

---

## 9. Refroidissement, bruit et enceinte

### Refroidissement de la pièce

- **Conduit à double sortie avec ventilateur radial 5015** (Hero Me, Satsana ou conception maison) : meilleurs ponts et surplombs, indispensable pour imprimer vite en PLA.
- À imprimer en **PETG ou ASA**, pas en PLA (proximité du bloc chauffant).
- Choisir ou dessiner un conduit **compatible avec le Micro Swiss NG REVO après son montage** et qui laisse la place au BLTouch. Tout changement de conduit qui déplace la sonde impose de refaire ses décalages.

### Bruit

- Les ventilateurs sont la première source de bruit : remplacer ceux du hotend, de la carte et de l'alimentation par des modèles silencieux. **Attention à la tension** : la machine est en 24 V ; un ventilateur 12 V exige un convertisseur abaisseur.
- Pieds amortissants (TPU, balles de squash) et dalle béton.
- L'Input Shaper réduit aussi les vibrations transmises au meuble.

### Enceinte

Le châssis cubique se ferme facilement avec des panneaux (PMMA, polycarbonate, composite aluminium, contreplaqué) et une porte.

- Apport : ABS, ASA et nylon sans fissures ni décollement ; moins de bruit et de poussière.
- **Sortir l'alimentation et la carte mère** du volume chaud, ou au minimum les ventiler vers l'extérieur.
- Laisser l'enceinte **ouverte pour le PLA** (risque de bouchage par remontée de chaleur).
- Ajouter une **filtration** charbon actif + HEPA (type Nevermore) ou une extraction vers l'extérieur pour l'ABS/ASA.
- Les pièces imprimées en PLA présentes sur la machine se déformeront : les refaire en PETG, ASA ou ABS.
- Prévoir un chapeau au-dessus du châssis pour le débattement du faisceau de la tête et l'arrivée du filament.

---

## 10. Slicer et filament

- **OrcaSlicer** : profils Klipper, envoi direct vers Mainsail/Fluidd et tests de calibration intégrés (température, débit, Pressure Advance, débit volumétrique maximal, rétraction).
- G-code de démarrage à saisir dans OrcaSlicer :

  ```gcode
  START_PRINT BED=[bed_temperature_initial_layer_single] HOTEND=[nozzle_temperature_initial_layer]
  ```

  et `END_PRINT` en G-code de fin.
- Activer l'**étiquetage des objets** (pour `EXCLUDE_OBJECT`) et l'**arc fitting**.
- Renseigner le **débit volumétrique maximal** mesuré : le slicer bride alors lui-même la vitesse, sans sous-extrusion.
- Laisser le slicer gérer les accélérations par type de trajet (périmètres extérieurs plus doux que le remplissage).
- **Rétraction** : 0,5 à 1,5 mm en direct drive. Les profils « Ender 5 » fournis par les slicers supposent un Bowden (5 à 6 mm) : à corriger, une rétraction aussi longue risque de boucher le hotend.
- **Filament sec** : le PETG, le TPU et le nylon absorbent l'humidité (fils, bulles, surface rugueuse). Sécheur, puis stockage en boîte étanche avec dessiccant.
- **Buses commandées** : le pack Revo contient les diamètres 0,25, 0,60 et 0,80 mm. Utiliser les buses RapidChange Revo uniquement avec un hotend Revo ; elles ne se montent pas sur une buse MK8 standard. Sélectionner le diamètre correspondant dans le profil du slicer et recalibrer le débit volumétrique pour chaque diamètre/matériau.
- **Choix du diamètre** : 0,25 mm pour le détail (plus lent), 0,60 mm pour les pièces fonctionnelles, 0,80 mm pour les grandes lignes et pièces rapides. Le diamètre seul ne garantit pas la vitesse : le débit maximal du HeaterCore reste à mesurer.

---

## 11. Pièces à fabriquer soi-même

Déjà en place : jambes de force du plateau, support du direct drive, support du BLTouch.

| Pièce | Matériau conseillé | Intérêt |
|---|---|---|
| Panneaux et porte d'enceinte | PMMA, polycarbonate, composite alu, contreplaqué | ABS/ASA, bruit |
| Équerres de renfort du châssis | Aluminium ou acier | Rigidité, fréquences de résonance plus hautes |
| Conduit de ventilation 5015 | PETG, ASA | Refroidissement ; à adapter au direct drive et au BLTouch |
| Support d'accéléromètre sur la tête | PETG | Mesure de l'Input Shaper |
| Supports de rails MGN12 | Aluminium ou ASA | Conversion rails linéaires |
| Tendeurs de courroie | PETG, aluminium | Réglage fin |
| Boîtier d'électronique déporté | PETG, tôle | Sortie de l'enceinte, ventilation |
| Support de bobine sur roulements, guide-filament | PETG | Déroulement régulier |
| Chaîne porte-câbles, attaches | PETG | Fiabilité du câblage |
| Support du laptop, de la webcam, de l'accéléromètre | Au choix | Intégration |
| Pieds amortissants | TPU | Bruit |
| Boîte de séchage avec passe-fil | Boîte étanche + raccord pneumatique | Filament sec pendant l'impression |

Avant de couper : relever les cotes sur la machine, les Ender 5, 5 Pro et 5 Plus ne partagent pas toutes leurs pièces.

---

## 12. Feuille de route priorisée

### Étape 0 — Gratuit, une soirée

- [ ] Contrôles de sécurité ([section 2](#2-sécurité-avant-tout))
- [ ] Remise à niveau mécanique ([section 3](#3-remise-à-niveau-mécanique-gratuit))
- [ ] Contrôles après montage : course Z libre avec les jambes de force, faisceau de la tête, hauteur du BLTouch

### Étape 1 — Le laptop, 0 €

- [ ] Linux + KIAUH + Klipper + Moonraker + Mainsail
- [ ] Flashage de la carte, `printer.cfg` adapté au BLTouch et au direct drive ([section 5.1](#51-ajouts-à-printercfg)), macros
- [ ] Calibrations 1 à 13 de la [section 5.2](#52-ordre-de-calibration)
- [ ] OrcaSlicer configuré, webcam, KlipperScreen

### Étape 2 — Petits achats, 40 à 80 €

- [x] Jambes de force du plateau
- [x] Sonde de nivellement (BLTouch)
- [ ] Accéléromètre USB, puis Input Shaper (prioritaire depuis le direct drive)
- [ ] Entretoises silicone + plaque PEI
- [ ] Conduit 5015
- [ ] Embouts de câblage, chaussette silicone, buses de rechange

### Étape 3 — Matériaux et débit, 50 à 150 €

- [x] Direct drive actuel
- [ ] Installer le Micro Swiss NG REVO (**commandé**), vérifier le moteur, le capteur de température et le BLTouch
- [ ] Installer les buses Revo 0,25 / 0,60 / 0,80 mm (**commandées**) et créer les profils de diamètre correspondants
- [ ] Buse haut débit
- [ ] Enceinte + filtration
- [ ] Ventilateurs silencieux

### Étape 4 — Transformation, 150 € et plus

- [ ] Carte TMC2209 UART
- [ ] Rails linéaires
- [ ] Double axe Z
- [ ] Conversion CoreXY Mercury One.1

Règle de conduite : **une modification à la fois**, suivie d'une impression de référence (cube de calibration, Benchy), pour savoir ce qui a réellement amélioré ou dégradé le résultat. Sauvegarder `printer.cfg` avant chaque changement.

---

## 13. Ressources

- Documentation Klipper : <https://www.klipper3d.org/>
- Configuration de référence : <https://github.com/Klipper3d/klipper/blob/master/config/printer-creality-ender5pro-2020.cfg>
- KIAUH : <https://github.com/dw-0/kiauh>
- Mainsail : <https://docs.mainsail.xyz/>
- Guide de réglage d'Ellis : <https://ellis3dp.com/Print-Tuning-Guide/>
- Calibrations de Teaching Tech : <https://teachingtechyt.github.io/calibration.html>
- Support E3D Revo — débits volumétriques : <https://e3d-online.com/pages/revo-support-volumetric-flow-rates>
- HeaterCore E3D Revo : <https://e3d-online.com/products/revo-heatercore>
- OrcaSlicer : <https://github.com/SoftFever/OrcaSlicer>
- ZeroG Mercury One.1 : <https://github.com/ZeroGDesign/Mercury>
