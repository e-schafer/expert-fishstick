# Profils OrcaSlicer — Ender 5 Pro et NG REVO

Ces bundles sont les sauvegardes des profils personnalisés OrcaSlicer pour Klipper. Le 18 décembre 2026, les profils ont été restaurés comme préréglages utilisateur dans OrcaSlicer 2.5.4, sans recréer les groupes horodatés ; les paramètres locaux de connexion à l'hôte d'impression sont conservés et ne figurent pas dans les sauvegardes. La sélection du modèle Ender-5 Pro dans cette installation Orca est limitée aux buses 0,25, 0,4, 0,6 et 0,8 mm ; cette sélection locale n'est pas incluse dans les bundles.

## Profils machine et processus

| Bundle                                                        | Hauteurs de couche Fine / Optimal / Standard / Draft | Vitesses machine X/Y | Seuil de support |
| ------------------------------------------------------------- | ---------------------------------------------------- | -------------------: | ---------------: |
| [Buse 0,25 mm](Ender-5-Pro-Klipper-NG-Revo-0.25.orca_printer) | 0,08 / 0,10 / 0,12 / 0,15 mm                         |             150 mm/s |              30° |
| [Buse 0,4 mm](Ender-5-Pro-Klipper-NG-Revo-0.4.orca_printer)   | 0,12 / 0,15 / 0,20 / 0,24 mm                         |             300 mm/s |              45° |
| [Buse 0,6 mm](Ender-5-Pro-Klipper-NG-Revo-0.6.orca_printer)   | 0,16 / 0,24 / 0,30 / 0,36 mm                         |             300 mm/s |              30° |
| [Buse 0,8 mm](Ender-5-Pro-Klipper-NG-Revo-0.8.orca_printer)   | 0,20 / 0,28 / 0,40 / 0,48 mm                         |             300 mm/s |              30° |

- Tous utilisent le G-code Klipper, un volume de 200 × 200 × 200 mm, une rétraction initiale de 1 mm à 35 mm/s, `START_PRINT` et `END_PRINT`. Ces valeurs et les macros sont à vérifier pour la machine active.
- Chaque preset machine personnalisé (`E3D Ender-5 Pro Klipper NG REVO ...`) hérite de la variante système Orca correspondante (`Creality Ender-5 Pro (2019) ...`). Le profil système reste intact ; le bundle applique ses réglages Klipper et ses limites propres.
- Pour les buses **0,4, 0,6 et 0,8 mm**, les quatre processus demandent 300 mm/s pour les parois externe et interne, le remplissage creux, le remplissage plein interne et la surface supérieure ; les déplacements sont à 200 mm/s. L'accélération par défaut reste à 500 mm/s² et la première couche à 15 mm/s.
- Pour la buse **0,25 mm**, les processus restent à 25 mm/s en paroi externe, 40 mm/s en paroi interne et remplissage plein interne, 50 mm/s en remplissage creux, 30 mm/s en surface supérieure et 150 mm/s en déplacement.
- Les supports sont **désactivés par défaut**. En automatique, le seuil est un angle de pente par rapport au plateau : les pentes inférieures peuvent être supportées. Le seuil 45° de la 0,4 mm est un repère prudent issu du test en PLA Silk à 0,20 mm ; les autres hauteurs et filaments ne sont pas validés. Vérifier l'aperçu.

## Filaments

Chaque bundle comprend les quatre filaments sélectionnés ci-dessous. Températures indiquées : buse / plateau chaud ; choisir le bon type de plateau dans OrcaSlicer.

Débits théoriques maximums recommandés pour chaque filament et chaque buse :

| Filament               | (Temp. Buse / Plateau) | 0,25 mm |  0,40 mm |  0,60 mm | 0,80 mm  |
| ---------------------- | ---------------------: | ------: | -------: | -------: | -------- |
| eSUN PLA+              |          (220 / 60 °C) | 5 mm³/s | 12 mm³/s | 14 mm³/s | 15 mm³/s |
| eSUN PETG              |          (240 / 80 °C) | 4 mm³/s | 10 mm³/s | 12 mm³/s | 13 mm³/s |
| Amazon Basics PLA Silk |          (215 / 55 °C) | 4 mm³/s |  9 mm³/s | 11 mm³/s | 12 mm³/s |
| eSUN ASA+              |         (260 / 100 °C) | 4 mm³/s | 10 mm³/s | 12 mm³/s | 13 mm³/s |

Débits synchronisés le 1er janvier 2027 dans les quatre bundles et les seize préréglages utilisateur existants, sans créer de groupe ni de doublon. OrcaSlicer 2.5.5 a chargé les seize profils et confirmé les plafonds ci-dessus et les températures de buse (215 °C pour le PLA Silk, dès la première couche). Ce sont des plafonds **non mesurés**, pas des débits validés en impression.

Le nom du filament reste celui du produit (`eSUN PLA+`, `eSUN PETG`, `eSUN ASA+`, `Amazon Basics PLA Silk`) ; le suffixe `@E3D Ender-5 Pro ...` identifie le preset machine. Le champ fabricant reste `eSUN` ou `Amazon Basics`. Les valeurs eSUN sont dans les plages fabricant : PLA+ 210–230 °C à la buse et 45–60 °C au plateau ([fiche eSUN](https://www.esun3d.com/pla-pro-product)) ; PETG 230–260 °C et 75–90 °C ([fiche technique eSUN](https://www.esun3d.com/media/esun/catalog/certification/product/PETG/eSUN_PETG_Filament_TDS_1.pdf)). Le preset PETG garde sa limite supérieure actuelle de 250 °C ; ne l'augmentez pas sans vérifier les limites de la tête et la configuration active. Pour Amazon Basics PLA Silk, le preset utilise les plages relevées sur la bobine (190–220 °C / 40–55 °C) : le cube précédent à 215 / 60 °C dépassait sa limite de plateau. Vérifier l'étiquette de la bobine chargée. Ces températures restent des points de départ ; les débits maximums des profils ne sont pas validés pour chaque bobine.

**eSUN ASA+** (ajouté le 29 décembre 2026) : la [fiche technique eSUN ASA](https://www.esun3d.com/media/esun/catalog/certification/product/ASA/ASA__TDS_V1_.pdf) indique 250–280 °C à la buse, 100–110 °C au plateau, 10–50 % de ventilation et un essai à 275 °C / 10 mm³/s ; la [page produit ASA+](https://eu.esun3d.com/asa-pro-product) est la référence commerciale. Le preset part de 260 / 100 °C, ventilateur 10–40 % (50 % en surplomb, coupé sur les trois premières couches), densité estimée à 1,07 et plaques froides désactivées (0 °C). Débits prudents non mesurés. **Ce preset n'est pas utilisable avec la configuration active du 29 décembre 2026** : `max_temp` de la buse est à 250 °C dans Klipper, sous la plage fabricant ; Klipper refusera la consigne. Ne relever `max_temp` qu'après vérification du HeaterCore, de sa thermistance et des autres composants, puis refaire le PID à la température d'usage. Prévoir une enceinte, une extraction vers l'extérieur, un maillage à 100 °C et une surface adaptée à l'ASA.

## Historique et limites

- Le PID du hotend a été calibré à 210 °C, celui du plateau à 55 °C ; `rotation_distance` a été ajusté à 7,600 et vérifié par extrusion. Ces valeurs sont dans la configuration Klipper **active**, pas dans les bundles.
- Le cube de 20 mm a été jugé parfait. La tour de vitesse a donné une face régulière au palier 175 % ; cela ne valide ni toutes les faces ni une vitesse maximale. Le test combiné de supports a conduit au seuil provisoire de 45° pour la buse 0,4 mm.
- Le 15 décembre, les vitesses et limites de débit des profils 0,4 / 0,6 / 0,8 mm ont été augmentées. Le test de vitesse étendu s'est interrompu avec `Must home axis first` : il n'a pas validé 300 mm/s ni l'ancien plafond de 20 mm³/s. Les plafonds actuels sont ceux du tableau. La limite de 300 mm/s a été confirmée dans Klipper après la restauration du 1er janvier ; les profils Orca ne changent pas la configuration Klipper.
- Le débit, le refroidissement, l'accélération, les limites Klipper et la géométrie peuvent réduire la vitesse atteinte. `M220` affecte aussi les déplacements et peut contourner la limite volumétrique : le laisser à 100 % pour une impression normale.
- Avant d'utiliser ces valeurs élevées, mesurer le débit volumétrique et valider progressivement la vitesse et la qualité pour chaque buse et filament. Surveiller la machine et arrêter en cas d'extrusion ou de mouvement anormal.

## Contrôle du 1er janvier 2027

OrcaSlicer installé : **2.5.5**. Les 4 machines, 16 processus et 16 filaments des bundles sont présents dans `%APPDATA%\OrcaSlicer\user\default` et concordent, à ces exceptions près :

- `compatible_printers` : les bundles contiennent des références `_local/<uuid>/…` issues de l'export ; les préréglages installés référencent le parent `Creality Ender-5 Pro (2019) …`. Sans effet pratique sur la machine E3D.
- Machines 0,25 / 0,6 / 0,8 : `default_filament_profile` vaut encore `Generic PLA @…` (supprimé) dans les bundles, `eSUN PLA+ @…` dans Orca.
- `0.15mm Optimal @… 0.4` : Orca installé a `skirt_loops 0` et `brim_type brim_ears`, le bundle `1` et `auto_brim`. Réexporter le bundle 0,4 si la version installée est la bonne.
- Machine 0,4 installée : `print_host` local en plus (attendu, non exporté).

Tous les bundles : volume 200 × 200 × 200 mm, flavor Klipper, `START_PRINT` / `END_PRINT`, rétraction 1 mm. ASA+ (260 °C) reste incompatible avec `max_temp: 250`.

## Sauvegarde de la machine locale

> Au 1er janvier 2027, ce fichier est **absent du dépôt** et n'a jamais été versionné dans git.

Le fichier `E3D-Ender-5-Pro-0.8-machine-locale-sans-connexion.json` était une sauvegarde expurgée des réglages de la copie machine locale 0,8 mm, désormais supprimée d'Orca. Les paramètres d'hôte et identifiants en sont exclus ; la connexion doit être reconfigurée dans le preset E3D standard si nécessaire. Les quatre bundles ci-dessus sauvegardent séparément les profils machine, processus et filaments de chaque buse. La restauration du JSON local n'a pas été vérifiée dans l'interface Orca.

## Import et utilisation

Les quatre machines E3D, les seize processus et les seize profils de filament sont installés. Le 29 décembre 2026, les préréglages utilisateur Orca ont été alignés sur ces bundles : la copie machine `Creality Ender-5 Pro (2019) 0.2 nozzle - Copy`, absente des sauvegardes, a été supprimée, et les profils par défaut de la machine 0,4 mm ont été rétablis vers eSUN PLA+ et 0.20mm Standard. Les profils intégrés aux projets 3MF ne sont pas concernés. Dans OrcaSlicer, sélectionner la machine **E3D** correspondant à la buse pour utiliser les macros Klipper. Les processus et filaments sont compatibles avec la machine E3D de leur diamètre et avec le preset Creality parent correspondant. En 0,8 mm, la copie `Hote local` a été supprimée ; ses processus et filaments restent compatibles avec la machine E3D standard. La copie sauvegardée dans ce dossier ne contient pas les réglages d'hôte ; reconfigurer la connexion dans le preset E3D standard si nécessaire. La sélection des seuls réglages de processus ou filament ne transforme pas la machine Creality en machine Klipper. Dans les copies installées, eSUN PLA+ remplace la référence par défaut au profil Generic PLA personnalisé supprimé. Vérifier la bobine réelle à chaque utilisation.

Sur une autre installation, pour restaurer une sauvegarde en groupe : **Fichier → Importer → Importer des configs**, puis sélectionner le bundle correspondant à la buse réellement montée. Le preset machine importé (par exemple `E3D Ender-5 Pro Klipper NG REVO 0.4 nozzle`) hérite de la variante système `Creality Ender-5 Pro (2019) 0.4 nozzle` : gardez le profil système intact et sélectionnez explicitement le preset Klipper, le processus et le filament personnalisés. Le bundle conserve une zone imprimable prudente de 200 × 200 × 200 mm, différente des 220 × 220 × 300 mm du profil système ; vérifiez les limites actives avant de l'élargir. Réimporter les bundles ici recréerait des groupes et des doublons. Les préréglages système ne sont pas modifiés. La copie machine `E3D Ender-5 Pro Klipper NG REVO 0.8 nozzle - Hote local` a été supprimée ; ses réglages d'hôte n'ont pas été migrés vers la machine E3D standard. Reconfigurer la connexion sur le preset E3D standard si l'envoi vers l'hôte est utilisé. Après redémarrage, vérifier et sélectionner le profil machine correspondant à la buse réelle avant tout tranchage. Les réglages de connexion ne sont pas exportés dans les bundles ; rétablissez-les si vous importez les profils dans une autre installation. Les projets 3MF et G-code déjà tranchés conservent leurs propres réglages.

Lors d'un changement de buse, adapter `nozzle_diameter` dans la configuration Klipper active, redémarrer, vérifier Z et maillage, puis recalibrer. Le maillage `default` a été mesuré à 55 °C : pour un plateau à une autre température, créer un maillage adapté et vérifier celui chargé par `START_PRINT`. Voir le [guide principal](../README.md) et le [guide Klipper](../klipper/README.md).
