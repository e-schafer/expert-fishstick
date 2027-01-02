# Optimisation de la Creality Ender 5 Pro

Guide d'amélioration d'une Ender 5 Pro avec, comme moyens disponibles, **un vieux laptop** (qui devient le cerveau de l'imprimante) et **des outils pour fabriquer des pièces**.

Les optimisations sont classées par domaine, puis reprises dans une [feuille de route priorisée](#12-feuille-de-route-priorisée) à la fin. Les prix et les vitesses sont des ordres de grandeur.

## État de la machine

Configuration Klipper [restaurée et vérifiée sur le portable](klipper/README.md#état-du-portable) le 1er janvier 2027 pour la buse de 0,8 mm. Aucun mouvement, essai de chauffe ou test d'impression lors de la restauration.

| Modification                                 | État                                                                                                                               |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Jambes de force du plateau                   | **Installé**                                                                                                                       |
| Direct drive et hotend Micro Swiss NG REVO   | **Installés** avec rallonge moteur ; test à vide et extrusion courte réussis, calibrations restantes                               |
| BLTouch                                      | **Installé** ; cinq fils visibles sur `BL_T`, décalages mesurés X −44 / Y −14 mm ; tests manuels de la pointe et du signal réussis |
| Plateau en verre Creality                    | **Installé** ; Z calibré, maillages à froid, à 55 °C et à 60 °C enregistrés ; réglage des vis à vérifier                           |
| Carte mère                                   | **Creality V4.2.2**, microcontrôleur **STM32F103RET6** confirmés                                                                   |
| Klipper, Moonraker et Mainsail sur le laptop | **Installés** ; Klipper `ready` après redémarrage, PID, Z et trois maillages restaurés                                           |

Le portable sous Linux Mint utilise l'adresse **192.168.10.111** ; Mainsail est accessible à [http://192.168.10.111/](http://192.168.10.111/) lorsque l'hôte est allumé. Le 11 décembre, après une erreur de thermistance de buse à environ −44 °C (`ADC out of range`), l'utilisateur a resserré un raccord de thermistance ; les lectures sont ensuite redevenues plausibles. Vérifier les températures à froid et les raccordements avant une nouvelle chauffe.

Les modèles sont dans `~/ender-5-klipper/` ; la configuration active calibrée est dans `~/printer_data/config/`. Ne pas l'écraser avec le modèle local : elle contient notamment les PID, le Z et les maillages enregistrés.

### Réalisé et prochaines étapes

- **Réalisé** : PID buse à 210 °C et plateau à 55 °C, maillage `default` à 55 °C, `rotation_distance` 7,600 vérifié, cube de 20 mm jugé parfait, tour de vitesse et test combiné de supports imprimés. Les deux supports retirés se sont détachés facilement ; les trois autres restent à examiner.
- **Profils** : les profils des quatre sauvegardes ont été restaurés dans OrcaSlicer sans groupe horodaté. La copie locale « Hote local » de la buse 0,8 mm a été retirée d’Orca ; les réglages d’hôte de ce preset ne sont pas inclus dans la sauvegarde sans connexion. Leurs réglages et limites sont détaillés dans le [guide des profils](orca_profiles/README.md).
- **Avant la prochaine impression** : après les défauts du 31 décembre, vérifier à froid les raccordements de la chauffe et les températures, puis [tester le BLTouch](klipper/README.md#première-mise-en-service--ordre-impératif) **avant tout homing**. Vérifier les dégagements, le Z et le maillage adapté au plateau (`default` a été mesuré à 55 °C). Surveiller la prochaine chauffe. Au redémarrage du 1er janvier, la limite de 300 mm/s et les facteurs vitesse/débit à 100 % ont été confirmés.
- **À calibrer** : débit et débit volumétrique maximal par buse et filament, température, Pressure Advance, rétraction et Input Shaper. Les vitesses nominales de 300 mm/s des profils 0,4 / 0,6 / 0,8 mm et les [plafonds de débit par filament et buse](orca_profiles/README.md#filaments) ne sont pas validés. Tester progressivement et surveiller ; les anciennes impressions ne démontrent pas ces limites.
- **À vérifier** : les trois supports restants, les vis du plateau, les décalages X/Y de la sonde, les courses et la cause des changements non sollicités de profil de maillage. Pour le PETG ou toute autre température de plateau, créer et charger un maillage adapté.

Ces trois modifications changent la masse de la tête, la géométrie du plateau et la prise d'origine en Z. Elles ne donnent leur plein effet qu'une fois **mises en service** :

1. Contrôles mécaniques après montage ([section 3](#3-remise-à-niveau-mécanique-gratuit)).
2. `printer.cfg` adapté à la sonde et au nouvel extrudeur ([section 5.1](#51-ajouts-à-printercfg)).
3. Calibrations dans l'ordre de la [section 5.2](#52-ordre-de-calibration) : sonde, vis, maillage, puis extrudeur, Pressure Advance et rétraction courte.
4. Input Shaper ([section 5.3](#53-input-shaper)), devenu prioritaire puisque la tête est plus lourde.

Si la machine tourne encore sous Marlin, les mêmes réglages existent (`M92 E` pour les pas de l'extrudeur, `M851` pour le décalage de la sonde, `G29` pour le maillage), mais ils seront à refaire après le passage à Klipper.

Les fichiers de configuration Klipper préparés pour la machine, avec leurs prérequis et leur guide de première mise en service, se trouvent dans le [dossier klipper](./klipper/README.md).

Pour choisir les matériaux et leurs marques, voir le [guide des filaments](./README-filaments.md).

L'agent Copilot [Impression 3D](../.github/agents/impression-3d.agent.md) peut analyser un modèle, préparer son tranchage dans OrcaSlicer et transférer le G-code approuvé vers Moonraker. Il redemande la confirmation du filament chargé et de la buse montée avant chaque tranchage et chaque transfert, ainsi qu'après un changement signalé. Il ne lance ni ne pilote l'impression.

### Matériel acheté

| Pièce                                                                                                                                                                                                                   | État et notes                                                                          |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| [Micro Swiss NG REVO pour Ender 5 / 5 Pro / 5 Plus](https://www.3dprima.com/spare-parts-accessories/upgrades/extruder-upgrades/micro-swiss-ng-revo-direct-drive-extruder-for-creality-ender-5-5-pro-5-plus_29066_10994) | **Installé**. Vérifier le câblage, le capteur et les réglages avant chauffe.           |
| [Pack de buses E3D RapidChange Revo en laiton](https://www.3dprima.com/spare-parts-accessories/manufacturers/e3d/e3d-rapidchange-revo-brass-1-75mm-variety-nozzle-pack_27710_9171)                                      | **Commandé**. Buses de 0,25, 0,60 et 0,80 mm ; elles sont spécifiques au système Revo. |

Le statut de réception du pack de buses n'est pas confirmé ; vérifier le diamètre de la buse effectivement montée.

Les pièces à commander pour la conversion Mercury One.1 et le double Z sont regroupées dans la [liste à commander](README-a-commander.md).

## Sommaire

- [Optimisation de la Creality Ender 5 Pro](#optimisation-de-la-creality-ender-5-pro)
    - [État de la machine](#état-de-la-machine)
        - [Réalisé et prochaines étapes](#réalisé-et-prochaines-étapes)
        - [Matériel acheté](#matériel-acheté)
    - [Sommaire](#sommaire)
    - [1. Points de départ et limites de la machine](#1-points-de-départ-et-limites-de-la-machine)
    - [2. Sécurité avant tout](#2-sécurité-avant-tout)
    - [3. Remise à niveau mécanique (gratuit)](#3-remise-à-niveau-mécanique-gratuit)
    - [4. Le laptop comme hôte Klipper](#4-le-laptop-comme-hôte-klipper)
        - [4.1 Système](#41-système)
        - [4.2 Klipper, Moonraker et l'interface web](#42-klipper-moonraker-et-linterface-web)
        - [4.3 Flasher la carte (V4.2.2 / V4.2.7)](#43-flasher-la-carte-v422--v427)
        - [4.4 Connexion](#44-connexion)
    - [5. Configuration et calibration Klipper](#5-configuration-et-calibration-klipper)
        - [5.1 Ajouts à `printer.cfg`](#51-ajouts-à-printercfg)
            - [Mesurer les décalages X/Y du BLTouch](#mesurer-les-décalages-xy-du-bltouch)
        - [5.2 Ordre de calibration](#52-ordre-de-calibration)
        - [Tests de surplomb et de vitesse préparés](#tests-de-surplomb-et-de-vitesse-préparés)
            - [Test de vitesse étendu demandé](#test-de-vitesse-étendu-demandé)
        - [5.3 Input Shaper](#53-input-shaper)
        - [5.4 Gains attendus](#54-gains-attendus)
    - [6. Extrusion et hotend](#6-extrusion-et-hotend)
    - [7. Plateau et axe Z](#7-plateau-et-axe-z)
    - [8. Mouvement X/Y et électronique](#8-mouvement-xy-et-électronique)
        - [Mécanique](#mécanique)
        - [Électronique](#électronique)
    - [9. Refroidissement, bruit et enceinte](#9-refroidissement-bruit-et-enceinte)
        - [Refroidissement de la pièce](#refroidissement-de-la-pièce)
        - [Bruit](#bruit)
        - [Enceinte](#enceinte)
    - [10. Slicer et filament](#10-slicer-et-filament)
    - [11. Pièces à fabriquer soi-même](#11-pièces-à-fabriquer-soi-même)
    - [12. Feuille de route priorisée](#12-feuille-de-route-priorisée)
        - [Étape 0 — Gratuit, une soirée](#étape-0--gratuit-une-soirée)
        - [Étape 1 — Le laptop, 0 €](#étape-1--le-laptop-0-)
        - [Étape 2 — Petits achats, 40 à 80 €](#étape-2--petits-achats-40-à-80-)
        - [Étape 3 — Matériaux et débit, 50 à 150 €](#étape-3--matériaux-et-débit-50-à-150-)
        - [Étape 4 — Transformation, 150 € et plus](#étape-4--transformation-150--et-plus)
    - [13. Ressources](#13-ressources)

---

## 1. Points de départ et limites de la machine

| Élément              | Configuration actuelle                                                                           | Limite principale                                                                          |
| -------------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Volume               | 220 × 220 × 300 mm                                                                               | —                                                                                          |
| Cinématique          | Cartésienne, châssis cubique, le plateau ne bouge qu'en Z                                        | Le portique X (avec son moteur) est lourd à déplacer en Y                                  |
| Axe Z                | Plateau en porte-à-faux **renforcé par des jambes de force**, 2 tiges lisses, 1 vis trapézoïdale | Une seule vis d'entraînement ; le défaut de planéité restant est compensé par le maillage  |
| Nivellement          | **BLTouch**                                                                                      | Z calibré et maillages à froid et à chaud enregistrés ; X/Y et réglage des vis à confirmer |
| Extrusion            | **Direct drive**                                                                                 | Tête plus lourde : accélérations à revalider par l'Input Shaper                            |
| Hotend               | **Micro Swiss NG REVO installé**, thermistance Creality 100K confirmée                           | Vérifier les limites du HeaterCore et calibrer avant utilisation.                          |
| Surface d'impression | **Plateau en verre Creality installé**                                                           | Décalage Z calibré ; vérifier le nivellement, la tenue et le dégagement des fixations.     |
| Carte mère           | **Creality V4.2.2**, STM32F103RET6                                                               | Pilotes et câblage à vérifier sur la carte                                                 |
| Firmware             | **Klipper flashé et communication série vérifiée**                                               | Configuration de l'imprimante et calibrations encore nécessaires                           |

La référence **STM32F103RET6** a été relevée sur la puce. Le BLTouch fonctionnait avant les modifications ; les photos montrent cinq fils sur le connecteur dédié `BL_T`. Vérifier le fonctionnement de la sonde sous Klipper avant le homing Z.

Trois leviers apportent l'essentiel du gain :

1. **Klipper sur le laptop** : installé avec Moonraker et Mainsail ; connexion USB série rétablie et Klipper prêt.
2. **Rigidifier le plateau** : fait (jambes de force), complété par le BLTouch.
3. **Extrusion** : Micro Swiss NG REVO et rallonge moteur installés ; `rotation_distance` calibré et vérifié. La mesure du débit reste à faire.

---

## 2. Sécurité avant tout

- **Protection thermique** : Klipper l'active par défaut (`verify_heater`). Ne jamais la désactiver.
- **Borniers à vis** : les fils étamés d'origine se desserrent en chauffant. Couper l'étamage et sertir des **embouts de câblage**, puis resserrer.
- **Connecteur du lit** : contrôler qu'il n'a pas bruni. Ajouter un serre-câble pour que le câble ne travaille pas au niveau des soudures.
- **Sélecteur de tension de l'alimentation** : vérifier qu'il est sur 230 V.
- **Température** : le Revo standard est donné jusqu'à 300 °C, mais vérifier la référence du HeaterCore et de sa thermistance ainsi que les limites de chaque composant avant de modifier `max_temp`.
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
- **Buse Revo** : changer et serrer à la main uniquement après refroidissement complet, selon la notice E3D ; ne pas appliquer la procédure de serrage à chaud d'une buse classique.
- **Verre** : vérifier que les fixations ne gênent ni la tête ni la sonde ; refaire le décalage Z si la hauteur du plateau change.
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

**Déjà installés sur le portable** avec KIAUH : Klipper, Moonraker et Mainsail. L'interface est disponible à [http://192.168.10.111/](http://192.168.10.111/).

Pour une réinstallation éventuelle, le script KIAUH installe tout par menu :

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

**La carte V4.2.2 et la puce STM32F103RET6 sont confirmées.** L'utilisateur a flashé le firmware compilé sur le portable ; une connexion série a identifié Klipper `v0.14.0-8-gf7e0207c` sur `stm32f103xe`. Cela confirme la communication du firmware, pas encore la configuration ni la sécurité des mouvements. Les paramètres ci-dessous correspondent au profil officiel Ender 5 Pro 2020 et supposent le bootloader Creality d'origine. Pour un futur flashage, disposer d'un firmware de retour compatible avec la carte et le BLTouch.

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
3. Débrancher l'USB, éteindre l'imprimante, insérer la carte, rallumer, attendre une dizaine de secondes. Suivre la procédure propre à la carte ; reconnecter l'USB ensuite.

L'écran d'origine reste vide tant que Klipper n'est pas configuré ; c'est normal.

### 4.4 Connexion

1. Utiliser un **câble USB de données**, adapté à la prise de la carte de l'imprimante (souvent micro-USB sur les cartes 4.2.x ; vérifier la prise), pas un câble de charge uniquement.
2. Imprimante éteinte, raccorder le câble entre son port USB et le portable. Allumer l'imprimante avec son alimentation habituelle et laisser le portable sur secteur.
3. Ouvrir [Mainsail](http://192.168.10.111/) sur le réseau local. Un périphérique USB détecté ne signifie pas que Klipper est prêt : le firmware de la carte et la configuration doivent également correspondre.
4. Sur le portable Linux, relever le chemin série :

```bash
ls /dev/serial/by-id/*
```

Reporter le chemin réel dans la section `[mcu]` de `printer.cfg` **après** identification et flashage correct de la carte. Vérifier à nouveau le chemin après flashage : il peut changer. Le fichier préparé dans `~/ender-5-klipper/` contient des valeurs à confirmer ; suivre son [guide de mise en service](./klipper/README.md).

Chemin détecté après flashage : `/dev/serial/by-id/usb-1a86_USB_Serial-if00-port0`. La configuration provisoire a été chargée et les températures à froid sont redevenues plausibles après resserrage d'un raccord de thermistance. Après vérification de la configuration, **tester le BLTouch avant tout `G28` en Z**, puis calibrer le Z pour le nouveau plateau avant toute impression. Rester prêt à couper l'alimentation en cas de mouvement inattendu.

Lors d'un premier test BLTouch, la pointe ne bougeait pas et la LED clignotait. Après une coupure d'alimentation, l'autotest et les commandes de sortie/rentrée ont fonctionné ; le signal est passé de `open` à `TRIGGERED` par contact manuel. La cause du premier défaut reste inconnue.

Les moteurs et les fins de course X/Y ont ensuite été testés, et les homings X et Y séparés se sont arrêtés normalement selon l'utilisateur. Le Z a été calibré et `z_offset = 2.100` est enregistré dans la configuration active du portable. Après le redémarrage, aucun axe n'est actuellement initialisé. **Attention : tant que Z n'est pas initialisé, chaque `G28`, même limité à X ou Y, commande d'abord un déplacement Z de 10 mm avec la configuration actuelle.** Vérifier que le plateau peut descendre librement avant chaque commande.

Trois maillages sont enregistrés sur la zone sondée X 20–170 / Y 20–200 mm :

- `default_a_froid` : **5 × 5 à froid**, valeurs de 0,010 à 0,140 mm, soit 0,130 mm d'écart.
- `default_60c` : **7 × 7 avec plateau à 60 °C**, valeurs de −0,03125 à 0,17125 mm, soit 0,2025 mm d'écart.
- `default` : **7 × 7 à consigne plateau 55 °C**, valeurs de −0,00625 à 0,185 mm, soit 0,19125 mm d'écart. Le plateau a oscillé approximativement entre 53 et 57 °C lors de la stabilisation avec le contrôle `watermark` ; la chauffe a ensuite été coupée.

Après redémarrage, charger le profil adapté avant utilisation ; la macro `START_PRINT` préparée charge `default`. Des changements répétés de profil ont été observés sans action connue de l'utilisateur ; ils n'ont pas repris lors d'une observation de 30 secondes après fermeture et réouverture de Mainsail. La cause reste indéterminée : vérifier le profil actif avant et pendant une impression. La configuration de base conserve `probe_count: 5, 5` : un nouveau maillage sans paramètre repassera à 5 × 5. Vérifier le réglage des vis et refaire le Z et les maillages si ce réglage change. Les écarts ne sont pas strictement comparables lorsque la température ou le nombre de points diffèrent.

Le 15 décembre, la vitesse de déplacement entre points `[bed_mesh] speed` a été enregistrée à **200 mm/s** dans le `printer.cfg` du portable, à la demande de l'utilisateur. Cette valeur a été vérifiée après redémarrage le 1er janvier 2027. Elle ne modifie pas la vitesse de sondage et n'accélère pas `START_PRINT`, qui charge un maillage existant sans le recalculer. Vérifier les dégagements et surveiller les premiers déplacements à cette vitesse ; le modèle local conserve sa valeur initiale de 100 mm/s.

Problèmes courants :

- **Aucun périphérique listé** : vérifier l'alimentation, le connecteur et essayer un autre câble de données ; contrôler si le port apparaît au branchement. Le chemin `/dev/serial/by-id/` peut être absent selon le matériel.
- **La carte reste alimentée par l'USB imprimante éteinte** : débrancher l'USB avant tout flashage par carte SD ; utiliser au besoin un câble adapté qui bloque l'alimentation 5 V, sans modifier la carte.

Le retour au firmware d'origine reste possible à tout moment en flashant le `.bin` Creality par carte SD.

---

## 5. Configuration et calibration Klipper

### 5.1 Ajouts à `printer.cfg`

Exemples à adapter et à vérifier avant utilisation. Les décalages X/Y ont été mesurés par l'utilisateur ; le Z et les maillages ont été enregistrés sur le portable. Ne pas remplacer le `printer.cfg` actif et son bloc `SAVE_CONFIG` par cet exemple. Tester le BLTouch avant tout homing Z.

```ini
[printer]
kinematics: cartesian
max_velocity: 200
max_accel: 2500
square_corner_velocity: 5.0
max_z_velocity: 5
max_z_accel: 100

[extruder]
max_temp: 250              # limite provisoire ; vérifier les caractéristiques du Revo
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
x_offset: -44              # mesures utilisateur à confirmer
y_offset: -14
z_offset: 0                # exemple uniquement ; Z actif calibré dans SAVE_CONFIG

[safe_z_home]
home_xy_position: 110, 110 # centre du lit, corrigé des décalages de la sonde
z_hop: 10

[bed_mesh]
speed: 120
horizontal_move_z: 5
mesh_min: 20, 20           # coordonnées de la sonde, pas de la buse
mesh_max: 170, 200         # provisoire ; vérifier les limites réelles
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
- **`[extruder]`, capteur de température** : l'utilisateur confirme une thermistance Creality 100K. Le modèle utilise `sensor_type: EPCOS 100K B57560G104F`, comme le profil Klipper officiel de l'Ender 5 Pro 2020, et `max_temp: 250` provisoirement. Avant toute chauffe ou augmentation de cette limite, vérifier les températures à froid et les limites du HeaterCore et des autres composants.
- **Tension du HeaterCore** : le kit commandé comprend un HeaterCore 24 V ; raccorder conformément à sa notice et au schéma de la carte. Vérifier la tension de l'alimentation avant mise sous tension.
- **`[extruder]`, `dir_pin`** : si l'extrudeur tourne à l'envers, ajouter ou retirer le `!`.
- **Courant du moteur d'extrudeur** : les direct drive utilisent souvent un petit moteur qui demande moins de courant que celui d'origine. Sur la carte Creality, il se règle au potentiomètre (Vref) ; suivre la valeur du fabricant, sinon le moteur chauffe.

Les broches `PB1` et `PB0` sont celles du connecteur BLTouch à 5 broches des cartes V4.2.2 et V4.2.7. Si les deux fils de signal de la sonde sont branchés sur le connecteur de fin de course Z, utiliser `sensor_pin: ^PA7`.

#### Mesurer les décalages X/Y du BLTouch

1. Imprimante froide et hors tension, secteur et USB débranchés, vérifier que la buse et la sonde sont dégagées du plateau. Ne pas forcer sur la pointe du BLTouch.
2. Avec une règle ou un pied à coulisse, repérer le centre de la buse et l'axe de la pointe du BLTouch vus de dessus. Mesurer séparément en millimètres l'écart parallèle à X, puis l'écart parallèle à Y : ne pas mesurer la diagonale. Utiliser une équerre ou reporter les axes sur du papier si l'accès est difficile.
3. Noter la position **de la sonde par rapport à la buse** : à droite = X positif, à gauche = X négatif ; vers l'arrière = Y positif, vers l'avant = Y négatif. Par exemple, une sonde 35 mm à gauche et 10 mm vers l'avant donne `x_offset: -35` et `y_offset: -10`. Ce ne sont que des exemples.
4. Reporter les mesures dans `[bltouch]`. Elles serviront aussi à vérifier l'accessibilité du centre de homing, des vis et des limites du maillage. Confirmer les directions des axes lors des tests de mise en service.
5. Le `z_offset` est une mesure différente : après validation du câblage, des fins de course et du BLTouch, le calibrer avec `PROBE_CALIBRATE`, sous surveillance. Ne pas reprendre l'ancien Z après le changement de tête et de plateau.

Mesures fournies : **X −44 mm, Y −14 mm**. Avec une limite X de buse supposée à 220 mm, la sonde ne peut atteindre que X 176 mm : le modèle utilise provisoirement `mesh_max: 170, 200`, à vérifier sur la machine. Ces mesures à la règle pourront être affinées selon la [procédure Klipper](https://www.klipper3d.org/Probe_Calibrate.html#calibrating-probe-x-and-y-offsets), une fois la sonde et les déplacements vérifiés. Le G-code de la notice Micro Swiss règle les pas de l'extrudeur, pas les décalages de la sonde.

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

| #   | Réglage                    | Commande ou méthode                                                                                               |
| --- | -------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 1   | Fonctionnement de la sonde | **Avant le premier `G28`** : `BLTOUCH_DEBUG COMMAND=pin_down`, `BLTOUCH_DEBUG COMMAND=pin_up`, puis `QUERY_PROBE` |
| 2   | PID buse                   | Calibré à 210 °C et enregistré dans la configuration active                                                       |
| 3   | PID lit                    | Calibré à 55 °C et enregistré dans la configuration active                                                        |
| 4   | Décalages X/Y de la sonde  | Mesurer la distance buse-sonde, reporter dans `x_offset` et `y_offset`, ajuster `safe_z_home` et `bed_mesh`       |
| 5   | Décalage Z de la sonde     | Calibré et enregistré ; revérifier après modification de la buse ou du plateau                                    |
| 6   | Répétabilité de la sonde   | `PROBE_ACCURACY` : un écart de quelques centièmes au plus, sinon chercher un jeu dans le support                  |
| 7   | Nivellement des vis        | `SCREWS_TILT_CALCULATE`, lit chaud, à répéter jusqu'à stabilisation                                               |
| 8   | Maillage                   | `default` enregistré à 55 °C ; vérifier le profil chargé et refaire un maillage adapté à une autre température    |
| 9   | Extrudeur                  | `rotation_distance` corrigé à 7,600 puis vérifié par une seconde mesure                                           |
| 10  | Débit (flow)               | Test de débit du slicer                                                                                           |
| 11  | Température                | Tour de température, par filament                                                                                 |
| 12  | Pressure Advance           | `TUNING_TOWER COMMAND=SET_PRESSURE_ADVANCE PARAMETER=ADVANCE START=0 FACTOR=.005`                                 |
| 13  | Rétraction                 | Tour de rétraction entre 0,2 et 2 mm, après le Pressure Advance                                                   |
| 14  | Input Shaper               | Voir ci-dessous                                                                                                   |
| 15  | Débit volumétrique maximal | Test du slicer, fixe la vitesse réellement atteignable                                                            |

### Tests de surplomb et de vitesse préparés

Fichiers préparés dans [tests/](tests/) pour le **PLA Silk Amazon Basics chargé**, avec une buse de 0,4 mm, à 210 °C / 55 °C. La tour de vitesse et le test combiné de surplombs et supports ont été lancés le 14 décembre 2026. Les STL sont indépendants du filament. Le nouveau maillage `default` a été mesuré à une consigne de 55 °C et la macro `START_PRINT` le charge ; vérifier le profil actif et l'adhérence de la première couche, puis surveiller l'impression. Depuis le maillage, le PID du plateau a été calibré : une vérification à chaud a atteint au maximum 55,28 °C, puis le démarrage à froid de la tour a atteint environ 55,65 °C avant de redescendre, légèrement au-dessus des 55 °C indiqués sur la bobine.

- **Surplombs et supports en une seule pièce** : [projet 3MF retranché](tests/support-angle/overhang-support-combined-175base.3mf), [G-code lancé](tests/support-angle/overhang-support-combined-175base.gcode) et [géométrie STL](tests/support-angle/overhang-support-combined.stl). Sur un socle commun, cinq paires de rampes identiques présentent les angles **25°, 35°, 45°, 55° et 65° par rapport au plateau**, de l'avant vers l'arrière. Dans l'orientation enregistrée, la colonne de gauche est **sans support** ; la colonne de droite utilise les supports automatiques normaux, seuil 70°. Pour chaque angle, comparer l'affaissement et l'état de la sous-face, puis la facilité de retrait et les marques laissées par le support. Les seuils de support ne sont pas eux-mêmes comparés : il faudrait d'autres tranchages pour cela. Selon Orca, l'impression prend environ **3 h 44** et consomme **31,64 g**. Le [3MF précédent](tests/support-angle/overhang-support-combined.3mf) et son [G-code](tests/support-angle/overhang-support-combined.gcode), aux anciennes vitesses, restent disponibles.
- Le 3MF contient le bloqueur qui empêche les supports à gauche ; il a été vérifié après réouverture et retranchage dans OrcaSlicer 2.5.3. Le STL ne contient **pas** ce réglage : utiliser le 3MF si le modèle doit être retranché, et vérifier l'aperçu des supports des deux côtés avant impression. Les anciens fichiers à seuils séparés sont conservés à titre de référence ; utiliser le nouveau G-code pour le test combiné.
- **Vitesse** : [tour à paliers STL](tests/speed-limits/speed-step-tower.stl), [projet 3MF](tests/speed-limits/speed-steps-100-125-150-175pct.3mf) et [G-code](tests/speed-limits/speed-steps-100-125-150-175pct.gcode). Avec le profil 0,20 mm Standard, les paliers utilisent `M220` à 100/125/150/175 % aux hauteurs Z 0,2/6/12/18 mm. Pour l'infill, les vitesses nominales correspondantes sont 50/62,5/75/87,5 mm/s ; l'accélération reste à 500 mm/s² et les courts segments peuvent empêcher de les atteindre. Le trancheur estime environ 28 min et 4,27 g, mais son estimation de durée ne tient pas compte des `M220` ajoutés après tranchage.
- **Référence retenue** : la tour s'est terminée et l'utilisateur retient le palier 175 % comme base. Pour ce test, cela représente nominalement 43,75 mm/s en paroi externe, 70 mm/s en paroi interne et 87,5 mm/s en remplissage. La photo montre une face régulière, mais ne valide pas toutes les faces ni la vitesse maximale physique. Ne pas appliquer `M220 S175` globalement à d'autres impressions : ce multiplicateur affecte aussi les déplacements et peut contourner la limite volumétrique du profil.
- **Profil 0,4 mm initialement actualisé** : ces trois vitesses nominales avaient été appliquées au processus `0.20mm Standard`, sans `M220` supplémentaire. Les profils 0,4, 0,6 et 0,8 mm ont depuis été modifiés à la demande de l'utilisateur : voir [Slicer et filament](#10-slicer-et-filament). Les fichiers de test précédents restent inchangés ; le test combiné a été retranché séparément.
- **Seuil de support 0,4 mm** : les quatre processus installés et leur bundle de sauvegarde utilisent un seuil de **45°** au lieu de 30°, repère prudent issu du test en PLA Silk à 0,20 mm. Les supports restent désactivés par défaut : lorsqu'ils sont activés en mode automatique, OrcaSlicer les génère pour les pentes inférieures au seuil, selon la géométrie et les autres réglages. Ces processus étant partagés, le seuil s'applique aussi aux autres filaments ; les autres hauteurs de couche n'ont pas été testées. Vérifier l'aperçu avant impression. Les projets et G-code déjà préparés ne sont pas modifiés.
- **Limite de débit des tests initiaux** : le profil Silk utilisait alors une limite provisoire de 8 mm³/s ; pour garder une marge, le test combiné est tranché à 7,5 mm³/s et la tour à 4,3 mm³/s avant les multiplicateurs. Le débit commandé maximal calculé à partir des déplacements XY extrudés et du filament de 1,75 mm est inférieur à 7,58 mm³/s, multiplicateurs inclus. Ce contrôle suppose le facteur de débit Klipper `M221` à 100 % ; le vérifier avant l'impression. Il exclut les extrusions sans déplacement XY, notamment les purges, et ne remplace pas une calibration réelle du débit. Ne pas augmenter manuellement le facteur de vitesse ou de débit pendant le test.
- **Attention aux paliers** : les `M220` sont ajoutés après tranchage dans le G-code autonome et dans celui inclus dans le 3MF. Un retranchage du 3MF ou du STL ne les reproduit pas ; il faut aussi recalculer la limite de débit avant de les réutiliser. Chaque fichier remet la vitesse à 100 % au démarrage et la tour le fait aussi à la fin ; en cas d'annulation avant la fin, rétablir `M220 S100` dans la console Klipper.
- **Résultat du test combiné** : sans support, la rampe la plus horizontale présente des fils et une bordure irrégulière ; les suivantes paraissent plus propres. Les deux supports retirés se sont détachés facilement ; les trois autres restent à examiner. Retenir provisoirement 45° par rapport au plateau comme repère prudent sans support ; 35° peut convenir selon la finition recherchée.

#### Test de vitesse étendu demandé

Le [G-code 100–200 mm/s](tests/speed-limits/speed-wall-100-133-166-200.gcode) et son [STL](tests/speed-limits/speed-wall-170.stl) sont un test plus exigeant, préparé à la demande de l'utilisateur. La tour précédente reste conservée. La pièce mesure 25 × 170 × 20 mm, avec des couches de 0,20 mm, deux parois, 10 % de remplissage et aucune couche supérieure ; le modèle et la jupe sont placés dans la zone du maillage à 55 °C.

| Hauteur Z      | Vitesse nominale de paroi extérieure | Débit XY commandé approximatif |
| -------------- | -----------------------------------: | -----------------------------: |
| 0,4 à 4,8 mm   |                             100 mm/s |                      7,0 mm³/s |
| 5,0 à 9,8 mm   |                             133 mm/s |                      9,3 mm³/s |
| 10,0 à 14,8 mm |                             166 mm/s |                     11,6 mm³/s |
| 15,0 à 20,0 mm |                             200 mm/s |                     14,0 mm³/s |

- **Dépassements volontaires** : ce test ignore la limite provisoire de 8 mm³/s et relève temporairement la vitesse Klipper de 150 à **200 mm/s**. Ces valeurs ne sont pas validées pour cette machine ; sous-extrusion, filament mâché, bouchage, vibrations ou perte de pas sont possibles. Arrêter dès les premiers signes anormaux ; ne pas laisser la machine sans surveillance.
- **Départ et retour** : la première couche reste lente. Après `START_PRINT`, le G-code applique `SET_VELOCITY_LIMIT VELOCITY=200` et imprime à 500 mm/s² ; à la fin normale, après `M400`, il remet `VELOCITY=150 ACCEL=1500 MINIMUM_CRUISE_RATIO=0.5` avant `END_PRINT`. Cela correspond aux limites actives relevées lors de la préparation, sans modifier `printer.cfg`. **Après annulation, erreur ou interruption**, attendre l'arrêt des mouvements puis envoyer manuellement `SET_VELOCITY_LIMIT VELOCITY=150 ACCEL=1500 MINIMUM_CRUISE_RATIO=0.5` dans la console et vérifier les limites actives ; la fin du fichier n'aura pas forcément été exécutée.
- **Conditions** : buse physique 0,4 mm, PLA Silk Amazon Basics à 210 °C, plateau à 55 °C, `M221` à 100 %, ventilateur de pièce à 100 % après la première couche. Le ralentissement des couches courtes est désactivé pour ce test. `M220` est remis à 100 % au démarrage ; ne pas augmenter ces facteurs. Contrôler les dégagements de la tête, du faisceau et des pinces, la fixation du verre et la propreté du plateau. Les macros actives `START_PRINT` et `END_PRINT` exécutent homing, chargement du maillage `default`, purge à Y 5 et parcage en X/Y 220 : vérifier leur contenu si la configuration a changé. Surveiller la purge et la première couche ; le plateau a déjà légèrement dépassé 55 °C pendant la chauffe.
- **Interprétation** : comparer les grandes faces et les coins de chaque bande. Le calcul du débit utilise l'extrusion XY commandée et exclut la purge et les extrusions sur place : ce n'est pas une mesure du débit effectif. Les lignes droites font environ 169,6 mm, mais les accélérations, virages, compensation de maillage et limites Klipper peuvent réduire la vitesse réellement atteinte. Si le premier palier échoue, revenir à la tour précédente ; si le dernier réussit, il ne démontre pas un maximum absolu.
- Le G-code est issu d'OrcaSlicer 2.5.4 avec une limite de débit de tranchage temporaire de 16 mm³/s ; les paliers ont été ajoutés après tranchage et **ne sont pas présents dans le STL**. Un retranchage nécessite de les recréer et de revérifier tous les débits. Consommation estimée : **20,68 g** ; la durée indiquée dans le fichier précède l'ajout des paliers et n'est pas fiable.
- **Suite du 15 décembre** : l'utilisateur a augmenté le facteur de vitesse jusqu'à 1 000 %, puis retient une bonne qualité et souhaite adopter 200 mm/s. Le test s'est terminé sur `Must home axis first` vers Z 10,55 mm ; les axes ne sont plus référencés. Le facteur multiplie les vitesses demandées, mais les limites et l'accélération empêchent de déduire une vitesse réelle fiable de cette seule valeur.
- À sa demande, la limite `[printer] max_velocity` du `printer.cfg` actif du portable a été enregistrée à 200, puis à **300 mm/s**, sans toucher au bloc `SAVE_CONFIG`. Elle n'avait pas été chargée le jour du test ; elle a été vérifiée après restauration le 1er janvier 2027. Les sauvegardes de configuration présentes sur le portable le 15 décembre ont été supprimées à sa demande. Le facteur `M220`, monté jusqu'à 1 000 % pendant le test, a été remis à **100 %** à sa demande. Avant cette remise à zéro, les limites temporaires indiquaient 300 mm/s, une accélération de 500 mm/s² et un ratio minimal de croisière de 0,8 ; elles sont distinctes de la configuration enregistrée. Un redémarrage applique le fichier et réinitialise ces réglages temporaires ; vérifier leur état et les dégagements avant un nouveau homing ou une impression.
- La limite `max_velocity` ne règle pas à elle seule les vitesses demandées par OrcaSlicer. À 1 000 %, `M220` multiplie aussi les déplacements et peut contourner la limite de débit du filament : vérifier le facteur avant toute impression. La commande de fin du G-code de test ci-dessus remet explicitement la limite d'exécution à **150 mm/s**, même après chargement de la nouvelle configuration. Le modèle local [printer.cfg](klipper/printer.cfg) reste à 150 mm/s ; ne pas le recopier sur la configuration active.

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

| Amélioration                            | État                                                  | Apport                                                                                                               | Coût                    |
| --------------------------------------- | ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ----------------------- |
| **Direct drive et Micro Swiss NG REVO** | **Installés** ; calibration à faire                   | TPU, rétractions courtes et hotend E3D Revo                                                                          | Voir achat ci-dessus    |
| **Pack de buses Revo en laiton**        | **Commandé** : 0,25 / 0,60 / 0,80 mm                  | Détail (0,25), pièces fonctionnelles (0,60), lignes plus larges (0,80) ; buses interchangeables à froid et à la main | Voir commande ci-dessus |
| **Buse Revo haut débit**                | À envisager seulement si le test de débit le justifie | Augmente le débit ; vérifier la compatibilité avec le Revo et le HeaterCore du kit                                   | Variable                |
| **Buse acier trempé**                   | Selon besoin                                          | Filaments chargés (carbone, phosphorescent, bois)                                                                    | 5 à 25 €                |
| **Chaussette silicone**                 | À faire                                               | Température plus stable                                                                                              | 2 €                     |
| **Détecteur de fin de filament**        | À faire                                               | Pause automatique                                                                                                    | 5 à 15 €                |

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

- **Jambes de force du plateau** — _installé_. Elles suppriment l'affaissement à l'avant. Après la pose : vérifier la course Z ([section 3](#3-remise-à-niveau-mécanique-gratuit)) et refaire entièrement le nivellement, l'ancien réglage des vis n'est plus valable.
- **BLTouch** — _installé_. Configuration dans la [section 5.1](#51-ajouts-à-printercfg), mise en service dans la [section 5.2](#52-ordre-de-calibration). La sonde ne remplace pas le réglage des vis : `SCREWS_TILT_CALCULATE` indique de combien tourner chaque molette, et le maillage ne compense que le défaut restant.
- **Plateau en verre Creality** — _installé_. Le Z et les maillages à froid, à 55 °C et à 60 °C ont été enregistrés avec le verre en place ; vérifier le réglage des vis et refaire le Z et les maillages si nécessaire. Vérifier que la sonde et la buse évitent les pinces. Laisser refroidir avant de décoller une pièce, sans forcer sur le verre.
- **Entretoises silicone** ou ressorts raides à la place des ressorts d'origine : le réglage tient des semaines.
- **Plaque acier ressort PEI** (texturée ou lisse) sur base magnétique : meilleure accroche, décollage facile.
- **Isolation sous le lit** (liège ou mousse aluminisée adhésive) : chauffe plus rapide, moins de consommation.
- **Double axe Z** (seconde vis et second moteur, ou courroie de synchronisation) : solution définitive au porte-à-faux, mais plus lourde à réaliser. Options, coûts et incidences étudiés dans [double_z](./double_z/README.md).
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
- Choisir ou dessiner un conduit **compatible avec le Micro Swiss NG REVO installé** et qui laisse la place au BLTouch. Tout changement de conduit qui déplace la sonde impose de refaire ses décalages.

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
- Profils OrcaSlicer sauvegardés : [0,4 mm](orca_profiles/Ender-5-Pro-Klipper-NG-Revo-0.4.orca_printer), [0,25 mm](orca_profiles/Ender-5-Pro-Klipper-NG-Revo-0.25.orca_printer), [0,6 mm](orca_profiles/Ender-5-Pro-Klipper-NG-Revo-0.6.orca_printer) et [0,8 mm](orca_profiles/Ender-5-Pro-Klipper-NG-Revo-0.8.orca_printer). Sélectionner le profil correspondant à la buse physique et au filament. Ils conservent le volume prudent de 200 × 200 × 200 mm ; les limites Klipper sont 220 × 220 × 300 mm, à ne pas utiliser avant vérification des courses et dégagements.
- Chaque bundle comprend **eSUN PLA+** (220 °C / plateau chaud 60 °C), **eSUN PETG** (240 °C / 80 °C), **Amazon Basics PLA Silk** (215 °C / 55 °C) et **eSUN ASA+** (260 °C / 100 °C, bloqué tant que `max_temp` Klipper reste à 250 °C ; voir le [README des profils](orca_profiles/README.md)). Ce sont des points de départ, pas des profils calibrés : vérifier l'étiquette de la bobine, le type de plateau choisi et les limites matérielles, puis calibrer température, débit et Pressure Advance. Les variantes de produits et les couleurs peuvent nécessiter d'autres réglages ; ne pas dépasser la limite Klipper provisoire de 250 °C. Références fabricant : [PLA+](https://www.esun3d.com/pla-pro-product), [PETG](https://www.esun3d.com/wiki/petg-basic-vs-petg-vs-petg-pro).
- **Amazon Basics PLA Silk** : le profil de chaque buse utilise **215 °C** dès la première couche et **55 °C** sur le plateau chaud. Voir les [plafonds de débit par buse](orca_profiles/README.md#filaments). Ces valeurs ne sont pas calibrées ; la bobine indique **190–220 °C** pour la buse et **40–55 °C** pour le plateau. Sélectionner explicitement ce filament dans OrcaSlicer ; les profils eSUN sont conservés. Le maillage `default`, chargé par `START_PRINT`, a été réalisé à une consigne de 55 °C. Après calibration du PID du plateau, un démarrage à froid a atteint environ 55,65 °C avant de redescendre. Calibrer température, débit et vitesse pour cette bobine. Le cube précédent a été imprimé à 215 °C / 60 °C, soit un plateau au-dessus de la plage de la bobine.
- **Réglages de vitesse demandés le 15 décembre** : les profils personnalisés 0,4, 0,6 et 0,8 mm installés et leurs bundles utilisent 300 mm/s comme vitesses machine X/Y. Pour leurs quatre qualités, les vitesses nominales de parois externe/interne, remplissage creux, remplissage plein interne et surface supérieure sont à 300 mm/s ; les déplacements sont à 200 mm/s. Les vitesses de première couche, de petits espaces et les accélérations sont inchangées. Les réglages de vitesse de la buse 0,25 mm n'ont pas changé. Les [plafonds de débit](orca_profiles/README.md#filaments) ont été synchronisés pour les quatre buses le 1er janvier. Le plafond de débit, les limites Klipper, l'accélération, le refroidissement et la géométrie peuvent réduire les vitesses réellement atteintes ; surveiller l'impression et arrêter en cas de sous-extrusion ou de mouvements anormaux.
- Ces modifications concernent les **profils personnalisés**, pas les profils système d'OrcaSlicer. Choisir explicitement le filament personnalisé voulu pour appliquer sa limite. Avant de changer de buse, vérifier le diamètre physique et la configuration Klipper.
- Les profils des quatre bundles ont été restaurés le 18 décembre comme préréglages utilisateur, sans groupe ; les champs locaux de connexion ont été préservés et ne figurent pas dans les bundles. Voir le [détail par profil](orca_profiles/README.md). Sur une autre installation, **Fichier → Importer → Importer des configs** restaure un bundle sous forme de groupe. Si les profils machine ou processus existent déjà, sauvegarder d'abord les modifications personnelles et vérifier la boîte de dialogue avant leur éventuel remplacement ; reconfigurer la connexion si nécessaire.
- Si les filaments ou les qualités importés ne s'affichent pas, sélectionner l'imprimante et la buse du bundle puis redémarrer OrcaSlicer. Les bundles comprennent un identifiant stable et des références de compatibilité pour les noms de profils locaux utilisés par OrcaSlicer 2.5.3 ; les anciens bundles sans ces références peuvent masquer les filaments et les processus.
- Le maillage `default` existant est à consigne 55 °C, pas à 80 °C : avant une impression PETG, réaliser et enregistrer un maillage à la température du plateau retenue et adapter le maillage chargé par `START_PRINT` ; la macro charge toujours `default` et ne choisit pas automatiquement selon le filament.
- Après installation de la rallonge Micro Swiss, `STEPPER_BUZZ STEPPER=extruder` a tourné normalement à froid et à vide. Le 14 décembre 2026, une extrusion initiale de 5 mm de PLA à 200 °C a réussi. Le PID du hotend a ensuite été calibré à 210 °C ; une extrusion lente de 100 mm demandés a fait avancer 95 mm de filament. La configuration active utilise désormais `rotation_distance: 7.600` ; une seconde extrusion a confirmé environ 100 mm de filament avancé pour 100 mm demandés, sans claquement. Le test de débit reste à faire. Ne jamais brancher ou débrancher le moteur sous tension.
- Après chaque changement de buse, machine à l'arrêt, adapter aussi `nozzle_diameter` dans la section `[extruder]` du `printer.cfg` actif et redémarrer Klipper. Revérifier le Z-offset et le maillage, puis recalibrer le débit, le débit volumétrique maximal et le Pressure Advance. Les valeurs des profils sont des points de départ, pas des mesures.
- G-code de démarrage du profil :

    ```gcode
    G90
    M83
    M104 S0
    M140 S0
    START_PRINT BED=[bed_temperature_initial_layer_single] HOTEND=[nozzle_temperature_initial_layer]
    ```

    Le profil utilise `END_PRINT` en G-code de fin et une rétraction de départ de 1 mm à 35 mm/s, à calibrer. Les profils PETG et ABS démarrent respectivement à 240 et 245 °C pour rester sous la limite provisoire de 250 °C ; vérifier la plage indiquée sur la bobine et les températures de plateau dans Orca.

- Le maillage `default` a été réalisé à une consigne de 55 °C et la sonde n'a mesuré que X 20–170 / Y 20–200 mm : hors de cette zone, Klipper extrapole. Pour une autre température de plateau, refaire et enregistrer un maillage adapté avant l'impression.
- Avant toute impression, vérifier la ventilation du hotend, les chauffages, l'extrusion et la fixation du plateau en verre. Les macros commandent la chauffe, un homing avec déplacement Z de 10 mm, une purge à Y 5 et un parcage à X/Y 220 : vérifier les dégagements et surveiller la machine. La purge reste fixée à Z 0,3 mm, y compris avec la buse de 0,25 mm : surveiller son adhérence et arrêter en cas d'accumulation. Avec le PETG sur verre, utiliser une couche de séparation adaptée et laisser refroidir avant décollement.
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

| Pièce                                               | Matériau conseillé                               | Intérêt                                                   |
| --------------------------------------------------- | ------------------------------------------------ | --------------------------------------------------------- |
| Panneaux et porte d'enceinte                        | PMMA, polycarbonate, composite alu, contreplaqué | ABS/ASA, bruit                                            |
| Équerres de renfort du châssis                      | Aluminium ou acier                               | Rigidité, fréquences de résonance plus hautes             |
| Conduit de ventilation 5015                         | PETG, ASA                                        | Refroidissement ; à adapter au direct drive et au BLTouch |
| Support d'accéléromètre sur la tête                 | PETG                                             | Mesure de l'Input Shaper                                  |
| Supports de rails MGN12                             | Aluminium ou ASA                                 | Conversion rails linéaires                                |
| Tendeurs de courroie                                | PETG, aluminium                                  | Réglage fin                                               |
| Boîtier d'électronique déporté                      | PETG, tôle                                       | Sortie de l'enceinte, ventilation                         |
| Support de bobine sur roulements, guide-filament    | PETG                                             | Déroulement régulier                                      |
| Chaîne porte-câbles, attaches                       | PETG                                             | Fiabilité du câblage                                      |
| Support du laptop, de la webcam, de l'accéléromètre | Au choix                                         | Intégration                                               |
| Pieds amortissants                                  | TPU                                              | Bruit                                                     |
| Boîte de séchage avec passe-fil                     | Boîte étanche + raccord pneumatique              | Filament sec pendant l'impression                         |

Avant de couper : relever les cotes sur la machine, les Ender 5, 5 Pro et 5 Plus ne partagent pas toutes leurs pièces.

---

## 12. Feuille de route priorisée

### Étape 0 — Gratuit, une soirée

- [ ] Contrôles de sécurité ([section 2](#2-sécurité-avant-tout))
- [ ] Remise à niveau mécanique ([section 3](#3-remise-à-niveau-mécanique-gratuit))
- [ ] Contrôles après montage : course Z libre avec les jambes de force, faisceau de la tête, hauteur du BLTouch

### Étape 1 — Le laptop, 0 €

- [x] Linux + KIAUH + Klipper + Moonraker + Mainsail
- [x] Flashage de la carte et communication série Klipper vérifiée
- [x] Configuration active adaptée au BLTouch et au direct drive, macros installées
- [x] PID buse et plateau, Z, maillage à 55 °C et `rotation_distance`
- [ ] Vérifier les vis, les décalages X/Y et la répétabilité de la sonde ; calibrer débit, température, Pressure Advance et rétraction ([section 5.2](#52-ordre-de-calibration))
- [x] Profils OrcaSlicer synchronisés
- [ ] Webcam et KlipperScreen

### Étape 2 — Petits achats, 40 à 80 €

- [x] Jambes de force du plateau
- [x] Sonde de nivellement (BLTouch)
- [ ] Accéléromètre USB, puis Input Shaper (prioritaire depuis le direct drive)
- [x] Plateau en verre Creality
- [ ] Entretoises silicone ; plaque PEI en option si le verre ne convient pas
- [ ] Conduit 5015
- [ ] Embouts de câblage, chaussette silicone, buses de rechange

### Étape 3 — Matériaux et débit, 50 à 150 €

- [x] Direct drive et hotend Micro Swiss NG REVO installés
- [x] Tester le moteur, le capteur de température et le BLTouch ; calibrer le Z avec le plateau en verre
- [ ] Vérifier la réception des buses Revo 0,25 / 0,60 / 0,80 mm et calibrer chaque buse utilisée ; leurs profils sont préparés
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
