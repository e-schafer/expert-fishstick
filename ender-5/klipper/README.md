# Configuration Klipper — Ender 5 Pro

Fichiers préparés pour une **Ender 5 Pro 2020**, carte Creality **V4.2.2**, BLTouch branché au connecteur dédié à 5 broches, et **Micro Swiss NG REVO installé**.

> **Ce n'est pas encore un fichier prêt à flasher ou à utiliser tel quel.** Il contient des valeurs à vérifier sur la machine. Ne lancez pas `G28`, ne chauffez pas et ne lancez pas d'impression avant d'avoir suivi les vérifications ci-dessous.

## Fichiers

- `printer.cfg` : configuration Klipper de la machine.
- `macros.cfg` : macros de démarrage/fin, pause, reprise et annulation.

Moonraker et Mainsail créent leurs propres configurations à l'installation; elles ne sont pas remplacées par ces fichiers.

## Compatibilité à confirmer avant installation

1. Lire la référence imprimée sur la carte mère. `printer.cfg` reprend les broches du profil Klipper officiel pour la carte **Creality 4.2.2** de l'Ender 5 Pro 2020. Ne l'utilisez pas sans vérifier si votre carte est une autre révision (notamment une carte 8 bits V1.1.5).
2. Le fichier suppose que le BLTouch est câblé sur le connecteur dédié à 5 broches (`PB0`/`PB1`). Si les fils de signal sont branchés au connecteur de fin de course Z, ces broches ne conviennent pas : adapter la configuration à votre câblage exact.
3. Le profil extrudeur/hotend est destiné au Micro Swiss NG REVO **après installation**. Ne démarrez pas une chauffe avec ce profil tant que l'ancien hotend est raccordé : le type de thermistance et les limites peuvent différer.
4. Les positions des vis, les décalages du BLTouch et les limites de maillage dans `printer.cfg` sont des points de départ. Mesurez-les sur votre chariot et votre plateau.

## Installation des fichiers

Après installation de Klipper, Moonraker et Mainsail avec KIAUH :

1. Sauvegarder le `printer.cfg` généré ou utilisé actuellement.
2. Copier `printer.cfg` et `macros.cfg` dans `~/printer_data/config/`.
3. Dans `printer.cfg`, remplacer le chemin série d'exemple par la sortie réelle de :

   ```bash
   ls /dev/serial/by-id/*
   ```

4. Ajuster les paramètres matériels de la section suivante. Dans Mainsail, lancer **FIRMWARE_RESTART** puis vérifier qu'aucune erreur de configuration n'est signalée.

Pour compiler le firmware de la carte 4.2.2 décrite ici, `make menuconfig` doit correspondre au profil Klipper officiel : processeur STM32F103, bootloader 28 KiB, communication série USART1 PA10/PA9. La procédure complète de flashage est dans le [guide principal](../README.md#43-flasher-la-carte-v422--v427).

## Valeurs à mesurer ou vérifier

- **Carte** : confirmer V4.2.2 et que le microcontrôleur/flashage correspond à cette carte.
- **Série** : remplacer `REPLACE_WITH_YOUR_PRINTER_SERIAL`.
- **BLTouch** : mesurer `x_offset` et `y_offset` depuis la buse vers la sonde, puis régler `z_offset` avec `PROBE_CALIBRATE`. Vérifier que la sonde est fixée sans jeu et que sa pointe descend plus bas que la buse.
- **Zone de maillage** : vérifier `mesh_min` et `mesh_max` en tenant compte des décalages de la sonde. Ne laissez pas la sonde sortir du plateau.
- **Vis du plateau** : mesurer les positions de `screw1` à `screw4`; la pointe de la sonde doit pouvoir atteindre chaque vis pour `SCREWS_TILT_CALCULATE`.
- **Extrudeur NG** : `rotation_distance: 8` est une valeur de départ. Vérifier le sens de rotation avec une très courte extrusion, puis calibrer en mesurant une extrusion lente de 100 mm. Utiliser le câble adaptateur fourni avec l'extrudeur et suivre la notice du fabricant.
- **Buse** : `nozzle_diameter` doit refléter la buse réellement montée (0,25, 0,60 ou 0,80 mm pour le pack commandé; mettre 0,400 si une buse 0,4 mm est montée). Régler aussi le diamètre dans le slicer.
- **Température** : le Revo HeaterCore standard utilise une thermistance ATC Semitec 104NT-4-R025H42G et est limité à 300 °C. Vérifier la référence fournie avec le kit. Ne jamais dépasser la limite de la thermistance ou d'un autre composant.

## Première mise en service — ordre impératif

1. Imprimante froide, vérifier visuellement les raccordements et que le faisceau ne peut ni se tendre ni frotter sur toute la course.
2. Démarrer Klipper sans chauffer. Vérifier les températures ambiantes : la buse et le lit doivent afficher des valeurs plausibles et proches de la température de la pièce.
3. Tester le BLTouch **avant tout homing Z** :

   ```text
   BLTOUCH_DEBUG COMMAND=reset
   BLTOUCH_DEBUG COMMAND=pin_down
   BLTOUCH_DEBUG COMMAND=touch_mode
   QUERY_PROBE
   ```

   La réponse doit être `open`. Pousser très doucement la pointe vers le haut, relancer `QUERY_PROBE` et vérifier `TRIGGERED`, puis rétracter la pointe :

   ```text
   BLTOUCH_DEBUG COMMAND=pin_up
   ```

   Vérifier le mouvement physique de la pointe et l'état `open`/`TRIGGERED` comme décrit dans la [documentation Klipper BL-Touch](https://www.klipper3d.org/BLTouch.html). Si la sonde ne répond pas correctement, arrêter et vérifier le câblage/configuration. Ne pas essayer `G28` en Z.
4. Tester les moteurs et fins de course un axe à la fois, sans obstacle; utiliser `QUERY_ENDSTOPS`. Rester prêt à couper l'alimentation si un axe part dans le mauvais sens ou ne s'arrête pas.
5. Après validation du BLTouch et des déplacements, faire `G28`, puis `PROBE_CALIBRATE` pour régler le décalage Z.
6. Chauffer sous surveillance et calibrer les chauffages :

   ```text
   PID_CALIBRATE HEATER=extruder TARGET=210
   PID_CALIBRATE HEATER=heater_bed TARGET=60
   SAVE_CONFIG
   ```

   Les sections heater utilisent provisoirement le contrôle `watermark`; `SAVE_CONFIG` enregistre les valeurs PID calculées. Attendre le redémarrage demandé par Klipper.
7. Régler le plateau chaud avec `SCREWS_TILT_CALCULATE`, puis créer le maillage avec :

   ```text
   BED_MESH_CALIBRATE
   BED_MESH_PROFILE SAVE=default
   SAVE_CONFIG
   ```

   La macro de démarrage attend ce profil `default`.
8. Calibrer `rotation_distance`, le débit, la température du filament, le Pressure Advance et la rétraction avant d'augmenter vitesse/accélération.

## Slicer

G-code de démarrage :

```gcode
START_PRINT BED=[bed_temperature_initial_layer_single] HOTEND=[nozzle_temperature_initial_layer]
```

G-code de fin :

```gcode
END_PRINT
```

Lors d'un changement de buse, mettre à jour le diamètre dans `printer.cfg` et le profil du slicer, puis vérifier les largeurs/hauteurs de ligne et refaire le test de débit volumétrique. Le pack RapidChange Revo ne se monte que sur un hotend Revo.

## Références

- [Profil Klipper officiel Ender 5 Pro 2020 / carte 4.2.2](https://github.com/Klipper3d/klipper/blob/master/config/printer-creality-ender5pro-2020.cfg)
- [Documentation Klipper BL-Touch](https://www.klipper3d.org/BLTouch.html)
- [Référence de configuration Klipper](https://www.klipper3d.org/Config_Reference.html)
- [Micro Swiss NG REVO commandé](https://www.3dprima.com/spare-parts-accessories/upgrades/extruder-upgrades/micro-swiss-ng-revo-direct-drive-extruder-for-creality-ender-5-5-pro-5-plus_29066_10994)
- [Pack de buses Revo commandé](https://www.3dprima.com/spare-parts-accessories/manufacturers/e3d/e3d-rapidchange-revo-brass-1-75mm-variety-nozzle-pack_27710_9171)
