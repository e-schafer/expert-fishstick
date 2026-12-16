# Profils OrcaSlicer — Ender 5 Pro et NG REVO

Ces bundles sont les sauvegardes des profils personnalisés OrcaSlicer pour Klipper. Les profils installés ont été synchronisés avec eux le 15 décembre 2026 ; les paramètres locaux de connexion à l'hôte d'impression sont conservés et ne figurent pas dans les bundles.

## Profils machine et processus

| Bundle | Hauteurs de couche Fine / Optimal / Standard / Draft | Vitesses machine X/Y | Seuil de support |
|---|---|---:|---:|
| [Buse 0,25 mm](Ender-5-Pro-Klipper-NG-Revo-0.25.orca_printer) | 0,08 / 0,10 / 0,12 / 0,15 mm | 150 mm/s | 30° |
| [Buse 0,4 mm](Ender-5-Pro-Klipper-NG-Revo-0.4.orca_printer) | 0,12 / 0,15 / 0,20 / 0,24 mm | 300 mm/s | 45° |
| [Buse 0,6 mm](Ender-5-Pro-Klipper-NG-Revo-0.6.orca_printer) | 0,16 / 0,24 / 0,30 / 0,36 mm | 300 mm/s | 30° |
| [Buse 0,8 mm](Ender-5-Pro-Klipper-NG-Revo-0.8.orca_printer) | 0,20 / 0,28 / 0,40 / 0,48 mm | 300 mm/s | 30° |

- Tous utilisent le G-code Klipper, un volume de 200 × 200 × 200 mm, une rétraction initiale de 1 mm à 35 mm/s, `START_PRINT` et `END_PRINT`. Ces valeurs et les macros sont à vérifier pour la machine active.
- Pour les buses **0,4, 0,6 et 0,8 mm**, les quatre processus demandent 300 mm/s pour les parois externe et interne, le remplissage creux, le remplissage plein interne et la surface supérieure ; les déplacements sont à 200 mm/s. L'accélération par défaut reste à 500 mm/s² et la première couche à 15 mm/s.
- Pour la buse **0,25 mm**, les processus restent à 25 mm/s en paroi externe, 40 mm/s en paroi interne et remplissage plein interne, 50 mm/s en remplissage creux, 30 mm/s en surface supérieure et 150 mm/s en déplacement.
- Les supports sont **désactivés par défaut**. En automatique, le seuil est un angle de pente par rapport au plateau : les pentes inférieures peuvent être supportées. Le seuil 45° de la 0,4 mm est un repère prudent issu du test en PLA Silk à 0,20 mm ; les autres hauteurs et filaments ne sont pas validés. Vérifier l'aperçu.

## Filaments

Chaque bundle comprend les sept filaments ci-dessous. Températures indiquées : buse / plateau chaud ; choisir le bon type de plateau dans OrcaSlicer.

| Filament | Températures de départ | Débit maximal 0,25 mm | Débit maximal 0,4 / 0,6 / 0,8 mm |
|---|---:|---:|---:|
| Generic PLA | 220 / 60 °C | 12 mm³/s | 20 mm³/s |
| Generic PETG | 240 / 80 °C | 10 mm³/s | 20 mm³/s |
| Generic ABS | 245 / 105 °C | 12 mm³/s | 20 mm³/s |
| eSUN PLA | 215 / 60 °C | 12 mm³/s | 20 mm³/s |
| eSUN PLA+ | 220 / 60 °C | 12 mm³/s | 20 mm³/s |
| eSUN PETG | 240 / 80 °C | 10 mm³/s | 20 mm³/s |
| Amazon Basics PLA Silk | 210 / 55 °C | 8 mm³/s | 20 mm³/s |

Ce sont des points de départ, pas des valeurs mesurées pour chaque bobine. Le PLA Silk chargé indique 190–220 °C à la buse et 40–55 °C au plateau ; le cube a été imprimé à 215 / 60 °C, hors plage pour le plateau. Contrôler l'étiquette et les limites matérielles avant impression.

## Historique et limites

- Le PID du hotend a été calibré à 210 °C, celui du plateau à 55 °C ; `rotation_distance` a été ajusté à 7,600 et vérifié par extrusion. Ces valeurs sont dans la configuration Klipper **active**, pas dans les bundles.
- Le cube de 20 mm a été jugé parfait. La tour de vitesse a donné une face régulière au palier 175 % ; cela ne valide ni toutes les faces ni une vitesse maximale. Le test combiné de supports a conduit au seuil provisoire de 45° pour la buse 0,4 mm.
- Le 15 décembre, à la demande de l'utilisateur, les vitesses et limites de débit des profils 0,4 / 0,6 / 0,8 mm ont été augmentées aux valeurs ci-dessus. Le test de vitesse étendu s'est interrompu avec `Must home axis first` : **300 mm/s et 20 mm³/s ne sont pas validés**. Une limite de 300 mm/s a été enregistrée dans la configuration active de Klipper, mais n'avait pas encore été chargée lors de la dernière vérification. Vérifier l'état réel après redémarrage ; les profils Orca ne changent pas la configuration Klipper.
- Le débit, le refroidissement, l'accélération, les limites Klipper et la géométrie peuvent réduire la vitesse atteinte. `M220` affecte aussi les déplacements et peut contourner la limite volumétrique : le laisser à 100 % pour une impression normale.
- Avant d'utiliser ces valeurs élevées, mesurer le débit volumétrique et valider progressivement la vitesse et la qualité pour chaque buse et filament. Surveiller la machine et arrêter en cas d'extrusion ou de mouvement anormal.

## Import et utilisation

Dans OrcaSlicer : **Fichier → Importer → Importer des configs**, puis sélectionner le bundle de la buse souhaitée. Sauvegarder d'abord les modifications locales ; vérifier la boîte de remplacement si un profil existe déjà. Reconfigurer la connexion à l'hôte si nécessaire et sélectionner explicitement le profil imprimante, le processus et le filament personnalisés. Les projets 3MF et G-code déjà tranchés conservent leurs propres réglages.

Lors d'un changement de buse, adapter `nozzle_diameter` dans la configuration Klipper active, redémarrer, vérifier Z et maillage, puis recalibrer. Le maillage `default` a été mesuré à 55 °C : pour un plateau à une autre température, créer un maillage adapté et vérifier celui chargé par `START_PRINT`. Voir le [guide principal](../README.md) et le [guide Klipper](../klipper/README.md).
