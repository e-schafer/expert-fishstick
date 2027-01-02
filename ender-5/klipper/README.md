# Configuration Klipper — Ender 5 Pro

Fichiers préparés pour une **Ender 5 Pro 2020**, carte Creality **V4.2.2**, BLTouch branché au connecteur dédié à 5 broches, et **Micro Swiss NG REVO installé**.

> **Ce n'est pas encore un fichier prêt à flasher ou à utiliser tel quel.** Il contient des valeurs à vérifier sur la machine. Ne lancez pas `G28`, ne chauffez pas et ne lancez pas d'impression avant d'avoir suivi les vérifications ci-dessous.

## Fichiers

- `printer.cfg` : configuration Klipper de la machine.
- `macros.cfg` : macros de démarrage/fin, pause, reprise et annulation.

Moonraker et Mainsail créent leurs propres configurations à l'installation; elles ne sont pas remplacées par ces fichiers.

## État du portable

**Restauration du 1er janvier 2027** : le `printer.cfg` actif a été reconstruit à partir du démarrage du 30 décembre à 17:19:27 dans `~/printer_data/logs/klippy.log.2026-12-30`. Après coupure de la chauffe et redémarrage, Klipper est revenu à `ready`. Les réglages chargés concordent avec le journal : buse 0,8 mm, `rotation_distance: 7.600`, Z 2,100 mm, PID buse et plateau, `max_velocity: 300` et `[bed_mesh] speed: 200`. Les 123 points des trois maillages ont été vérifiés. `BED_MESH_PROFILE LOAD=default` a réussi, puis `BED_MESH_CLEAR` a désactivé le profil sans le supprimer. Aucun homing ni essai d'impression.

Deux copies vérifiées dans `~/printer_data/config/` : **`printer-calibre-20270101.cfg.bak`** (configuration restaurée) et `printer-avant-restauration-20270101-102135.cfg.bak` (état provisoire **sans calibrations**). `macros.cfg` est inchangé. Avant tout homing, refaire le test du BLTouch ; contrôler les raccordements à froid et surveiller la prochaine chauffe après les défauts du 31 décembre.

Klipper, Moonraker et Mainsail sont installés sur le portable. Mainsail répond à [http://192.168.10.111/](http://192.168.10.111/). Après une mise en sécurité due à une lecture de buse d'environ −44 °C (`ADC out of range`), l'utilisateur a resserré un raccord de thermistance ; la reconnexion a permis de lire environ 20 °C pour la buse et le plateau. Le 14 décembre 2026, le port série USB a été absent temporairement, puis détecté à nouveau sous `/dev/serial/by-id/usb-1a86_USB_Serial-if00-port0` ; Klipper est revenu à l'état `ready`. La rallonge moteur Micro Swiss installée a été vérifiée : `STEPPER_BUZZ STEPPER=extruder` a tourné normalement à froid et à vide. Ensuite, 5 mm de PLA ont été extrudés régulièrement à 200 °C, sans claquement. La consigne de chauffe est revenue à zéro après le test ; la buse refroidissait, avec une dernière lecture d'environ 160 °C.

Une copie des modèles est disponible dans `~/ender-5-klipper/` et une configuration provisoire a été installée dans `~/printer_data/config/`. Le Z a été calibré : `z_offset = 2.100` est enregistré dans la configuration active du portable, pas dans le modèle local. Sur X 20–170 / Y 20–200 mm, `default_a_froid` contient un maillage 5 × 5 à froid (écart 0,130 mm), `default_60c` un 7 × 7 à 60 °C (0,2025 mm) et `default` le nouveau 7 × 7 à consigne 55 °C (0,19125 mm). Les deux maillages chauds ont été enregistrés et la chauffe coupée.

Après redémarrage, le profil doit être chargé avant utilisation ; la macro `START_PRINT` préparée charge `default`. Des changements répétés de profil ont été observés sans action connue de l'utilisateur. Ils ont cessé pendant la fermeture de Mainsail et n'ont pas repris pendant une observation de 30 secondes après réouverture ; la cause reste indéterminée. Le profil `default` a été rechargé et est resté actif pendant 30 secondes. Vérifier le profil actif avant et pendant une impression. Le réglage de base reste `probe_count: 5, 5` : pour un nouveau 7 × 7, utiliser `BED_MESH_CALIBRATE PROBE_COUNT=7,7`. Vérifier le réglage des vis ; s'il change, refaire la calibration Z puis les maillages.

> **Constat du 1er janvier 2027 avant restauration (lecture seule, SSH + Moonraker)** : le `printer.cfg` actif avait été **remplacé le 30 décembre 2026 à 17:38 par le modèle provisoire de ce dossier** (contenu identique, sans bloc `SAVE_CONFIG`). Klipper tournait donc avec `z_offset: 0`, `rotation_distance: 8`, chauffages en `watermark`, `max_velocity: 150` et **aucun maillage** : `START_PRINT` échouait sur `bed_mesh: Unknown profile [default]` (quatre essais `box-3-5-3_PETG_3h0m.gcode` en erreur le 31/12). Le 31/12 ont aussi été journalisés `Heater extruder not heating at expected rate` (arrêt, matinée) et plusieurs `BLTouch failed to raise probe`. Logiciels à jour à cette date : Klipper v0.14.0-20, Moonraker v0.11.0-41, Mainsail v2.20.0, crowsnest v5.0.12-3. `macros.cfg` actif identique au dépôt.

Après un premier défaut avec LED clignotante, l'autotest et les commandes de sortie/rentrée de la pointe ont fonctionné après coupure d'alimentation. Le signal est passé de `open` à `TRIGGERED` au contact manuel ; la pointe est ensuite rentrée avec LED rouge fixe. La cause du premier défaut reste inconnue.

Les mouvements des moteurs et les fins de course X/Y ont ensuite été testés. Les homings X et Y séparés se sont arrêtés normalement selon l'utilisateur. Le Z a été calibré, mais après le redémarrage aucun axe n'est actuellement initialisé.

## Compatibilité à confirmer avant installation

1. La carte **Creality 4.2.2** et le microcontrôleur **STM32F103RET6** sont confirmés. `printer.cfg` reprend les broches du profil officiel Ender 5 Pro 2020 ; vérifier le câblage avant utilisation.
2. Les photos montrent cinq fils sur le connecteur dédié `BL_T` ; le BLTouch fonctionnait avant les modifications, selon l'utilisateur. Cela correspond au branchement supposé par le fichier (`PB0`/`PB1`), mais ne vérifie pas son fonctionnement sous Klipper : tester la sonde avant tout homing Z. Si les fils de signal sont branchés au connecteur de fin de course Z, ces broches ne conviennent pas : adapter la configuration à votre câblage exact.
3. Le Micro Swiss NG REVO est installé ; l'utilisateur confirme une thermistance Creality 100K. Avant toute chauffe, vérifier le branchement, les températures affichées à froid et les limites des composants.
4. L'utilisateur a mesuré les décalages du BLTouch à X −44 et Y −14 mm. Confirmer ces mesures pendant la mise en service ; mesurer les positions des vis et vérifier les limites de maillage sur la machine.

## Installation des fichiers

Klipper, Moonraker et Mainsail sont déjà installés avec KIAUH. Pour configurer l'imprimante :

La configuration active contient désormais une calibration Z enregistrée. Ne pas l'écraser avec le modèle : sauvegarder notamment son bloc `SAVE_CONFIG`.

1. S'il existe déjà, sauvegarder le `printer.cfg` généré ou utilisé actuellement.
2. **Première installation uniquement** : copier `printer.cfg` et `macros.cfg` dans `~/printer_data/config/`. Sur le portable déjà calibré, partir du fichier actif ou de sa sauvegarde calibrée, jamais du modèle provisoire.
3. Dans `printer.cfg`, vérifier que le chemin série correspond toujours à la sortie de :

   ```bash
   ls /dev/serial/by-id/*
   ```

4. Ajuster les paramètres matériels de la section suivante. Dans Mainsail, lancer **FIRMWARE_RESTART** puis vérifier qu'aucune erreur de configuration n'est signalée.

Le firmware a été compilé sur le portable dans `~/klipper/out/klipper.bin` avec les options du profil officiel Ender 5 Pro 2020 : STM32F103, bootloader 28 KiB et communication série USART1 PA10/PA9. Il a été flashé et sa communication série vérifiée ; ces options supposent le bootloader Creality d'origine. La procédure est dans le [guide principal](../README.md#43-flasher-la-carte-v422--v427).

## Valeurs à mesurer ou vérifier

- **Carte** : V4.2.2 et STM32F103RET6 confirmés ; vérifier le câblage.
- **Série** : vérifier le chemin détecté `/dev/serial/by-id/usb-1a86_USB_Serial-if00-port0` avant activation.
- **BLTouch** : `x_offset: -44` et `y_offset: -14` ont été mesurés par l'utilisateur et restent à confirmer. La configuration active contient `z_offset = 2.100` après calibration ; le modèle local conserve un Z provisoire. Vérifier que la sonde est fixée sans jeu et que sa pointe descend plus bas que la buse.
- **Zone de maillage** : `mesh_max: 170, 200` est provisoire. Avec une limite de buse X supposée à 220 mm, la limite de sonde X correspondante est 176 mm ; vérifier les courses et le plateau réels avant utilisation.
- **Vis du plateau** : mesurer les positions de `screw1` à `screw4`; la pointe de la sonde doit pouvoir atteindre chaque vis pour `SCREWS_TILT_CALCULATE`.
- **Extrudeur NG** : le 14 décembre 2026, 100 mm ont été commandés lentement et 95 mm mesurés. La configuration active a été corrigée de `rotation_distance: 8` à **7,600** (`8 × 95 / 100`) et le redémarrage vérifié. Une seconde extrusion de 100 mm a confirmé environ 100 mm de filament avancé, sans claquement. Le modèle local conserve la valeur provisoire de 8. La rallonge fournie avec l'extrudeur est installée. Ne jamais brancher ou débrancher le moteur sous tension.
- **Buse** : `nozzle_diameter` doit refléter la buse réellement montée (0,25, 0,60 ou 0,80 mm pour le pack commandé; mettre 0,400 si une buse 0,4 mm est montée). Régler aussi le diamètre dans le slicer.
- **Température** : l'utilisateur confirme une thermistance Creality 100K. Le modèle utilise `EPCOS 100K B57560G104F`, comme le profil Klipper officiel de cette imprimante, et une limite provisoire de 250 °C. Le 14 décembre 2026, le PID du hotend a été calibré à 210 °C et enregistré dans la configuration active : `pid_Kp = 22.504`, `pid_Ki = 3.126`, `pid_Kd = 40.508`. Lors de l'extrusion lente suivante, la température est restée proche de 210 °C ; le modèle local reste provisoire. Vérifier les limites du HeaterCore et des autres composants avant toute augmentation de température.
- **PID plateau** : calibré le 14 décembre 2026 à 55 °C ; configuration active `pid_Kp = 71.483`, `pid_Ki = 2.997`, `pid_Kd = 426.217`. Après redémarrage, une vérification depuis un plateau déjà chaud a montré un maximum échantillonné de 55,28 °C et trois minutes dans ±1 °C. Au démarrage à froid de la tour de vitesse, le maximum échantillonné a atteint environ 55,65 °C avant de redescendre.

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
4. Tester les moteurs et fins de course un axe à la fois, sans obstacle; utiliser `QUERY_ENDSTOPS`. Rester prêt à couper l'alimentation si un axe part dans le mauvais sens ou ne s'arrête pas. **Attention : avec `safe_z_home` et Z non initialisé, chaque `G28`, même `G28 X` ou `G28 Y`, commande d'abord un déplacement Z de 10 mm.** Vérifier la course libre du plateau vers le bas avant chaque commande.
5. Après validation du BLTouch et des déplacements, faire `G28`, puis `PROBE_CALIBRATE` pour régler le décalage Z.
6. Chauffer sous surveillance et calibrer les chauffages :

   ```text
   PID_CALIBRATE HEATER=extruder TARGET=210
   PID_CALIBRATE HEATER=heater_bed TARGET=60
   SAVE_CONFIG
   ```

   Le modèle local utilise provisoirement le contrôle `watermark`. Avant d'enregistrer un PID avec `SAVE_CONFIG`, commenter `max_delta` dans la section du chauffage concerné : ce paramètre est propre à `watermark` et empêche le démarrage de Klipper avec `control: pid`. `SAVE_CONFIG` enregistre les valeurs PID calculées et redémarre Klipper ; vérifier son retour à l'état prêt. Sur la machine active, les PID du hotend et du plateau sont enregistrés et les deux paramètres `max_delta` sont absents.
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
- [Micro Swiss NG REVO installé](https://www.3dprima.com/spare-parts-accessories/upgrades/extruder-upgrades/micro-swiss-ng-revo-direct-drive-extruder-for-creality-ender-5-5-pro-5-plus_29066_10994)
- [Pack de buses Revo commandé](https://www.3dprima.com/spare-parts-accessories/manufacturers/e3d/e3d-rapidchange-revo-brass-1-75mm-variety-nozzle-pack_27710_9171)
