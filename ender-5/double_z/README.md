# Étude : supprimer le porte-à-faux du plateau (double Z)

Étude préalable, **sans modèle 3D ni STL**. Prix relevés ou estimés le 22 décembre 2026, TTC, hors port, à titre d'ordre de grandeur. Rien n'a été commandé, démonté ni modifié sur la machine.

## 1. Situation actuelle

- Plateau en porte-à-faux sur deux tiges lisses de 10 mm et une vis à l'arrière ; **jambes de force installées** ([guide machine](../README.md#7-plateau-et-axe-z)).
- Montants verticaux en **2040**, une seule vis T8, `rotation_distance: 4` (T8 à pas de 4 mm) dans le [modèle Klipper](../klipper/printer.cfg).
- Carte Creality V4.2.2 : **un seul pilote Z**, aucun pilote libre ([éjecteur](../ender5pro_ejector_v2/README.md)).
- Maillage `default` à 55 °C : 0,19 mm d'écart. Ce chiffre mêle planéité du verre et inclinaison ; il **ne mesure pas** le porte-à-faux.

### Mesurer avant d'acheter

Les jambes de force traitent déjà l'affaissement statique. Avant d'engager 200 à 450 €, quantifier le défaut restant :

1. Comparateur sur le bord avant du plateau, appuyer de 1 à 2 kg au centre avant puis relâcher : flèche et retour à zéro.
2. Même mesure plateau en haut, à mi-course et en bas de course.
3. Maillage 7 × 7 plateau haut (Z 5) puis plateau bas (Z 200 avec `horizontal_move_z`) si les dégagements le permettent : une différence de forme signale un basculement selon la hauteur.
4. Rechercher sur une tour imprimée des décalages ou un « wobble » périodique de 4 mm (pas de la vis), à distinguer du porte-à-faux.

Si la flèche reste de l'ordre du centième et que les pièces ne montrent aucun défaut en Z, le gain réel sera faible avant le passage à un plateau plus grand.

## 2. Analyse de la proposition

**Proposition** : 4 rails linéaires, 2 profilés 2020 supplémentaires, 2 vis entraînées par une courroie fermée depuis un seul moteur Z, plateau entièrement refait et dimensionné pour un lit plus grand.

Hypothèse de lecture : rails aux 4 montants (ou par paires sur deux nouveaux 2020), vis à gauche et à droite. À corriger si l'implantation prévue est différente.

### Points forts

- **Compatible avec la carte actuelle** : un seul moteur, un seul pilote, aucune modification électronique. Seuls `position_max` et éventuellement `rotation_distance` changent.
- Les deux vis tournent forcément ensemble : pas de désynchronisation à la coupure des moteurs, contrairement à deux moteurs sur un même pilote.
- Appui du plateau des deux côtés : le porte-à-faux disparaît vraiment, au lieu d'être compensé.
- Support neuf réutilisable pour un lit plus grand.

### Points faibles et risques

1. **Système hyperstatique.** 4 rails définissent déjà le plan du support ; 2 vis en plus multiplient les contraintes. Les rails doivent être parallèles et coplanaires à quelques centièmes sur 300 mm. Le châssis vissé de l'Ender 5 ne le garantit pas : risque de points durs, de rails qui s'usent et de défauts en Z (« Z banding »). Un Voron 2.4 doit caler soigneusement ses 4 rails, et la Trident en utilise 3 pour cette raison ([comparatif](https://voronldo.com/guides/voron-v24-to-trident-comparison-deep/)).
   - **Atténuation** : 2 rails de référence fixés rigidement, les 2 autres avec une liaison flottante (rotule, lame souple ou chariot à jeu latéral) ; écrous de vis découplés (Oldham ou écrou flottant).
   - **Variante plus simple** : **2 rails seulement**, un par côté et centrés en Y, chacun à côté d'une vis. Cela suffit à supprimer le porte-à-faux avec moins de contraintes.
2. **Pas de `Z_TILT_ADJUST`.** Avec un seul moteur, l'écart entre les deux vis se règle à la main, d'une dent de poulie à la fois : 20 dents sur T8 à pas de 4 mm donnent **0,2 mm par dent**. Le réglage fin reste assuré par les vis de nivellement du lit et le maillage. Les deux vis ne doivent pas forcer l'une contre l'autre au travers des rails.
3. **Courroie au pied de la machine.** La boucle (environ 700 à 1 100 mm à mesurer selon l'implantation) passe là où se trouvent le moteur Z, le boîtier électronique et l'alimentation. Le mod de kafie1980 a été conçu justement pour éviter de déplacer ce boîtier ([Thingiverse 3970756](https://www.thingiverse.com/thing:3970756)). Prévoir un tendeur, éviter un trop long brin libre et protéger les câbles.
4. **Volume perdu.** Rails, chariots et supports prennent 15 à 30 mm de chaque côté. Le mod de kafie1980 réduit le volume à 230 × 200 × 285 mm. Vérifier les dégagements avec le portique, le faisceau et la sonde.
5. **Choix de la vis.** Conserver **T8 à pas de 4 mm** : avec 3 à 4 kg de plateau, une vis à pas de 8 mm peut redescendre seule moteur coupé. Elle demande aussi de passer `rotation_distance` à 8. Un seul moteur Creality 42-40 suffit en principe : environ 35 N de charge donnent quelques centièmes de N·m par vis, à confirmer par un essai de course complète sans perte de pas.
6. **« Lit plus grand » : limite cinématique.** Avec le portique d'origine, la course X/Y reste d'environ 220 mm : un lit plus grand ne sert à rien sans modifier X/Y. ZeroG prévoit un lit de **255 ou 275 mm** sur Ender 5 Pro avec Mercury One.1. Un lit de 275 mm demande des rails X/Y de 330 mm ([plans Hydra](http://docs.zerog.one/manual/build/hydra/heated_bed_drawing)). Le mod ModMax annonce 310 mm ([Printables 835841](https://www.printables.com/model/835841-ender-5-modmax-v01-corexy-310x310mm-print-bed)). Dimensionner le support pour 275 à 310 mm au maximum, et seulement si Mercury est réellement prévu.
7. **Lit plus grand : électricité.** Au-delà du lit 24 V d'origine, l'alimentation 24 V ne suffit plus. Il faut alors une résistance secteur et un relais statique, avec une **mise à la terre de la plaque**, un fusible thermique et un câblage secteur conforme. ZeroG inclut ce relais dans son BOM. Ce sont des travaux sur le secteur : à faire réaliser ou contrôler par une personne compétente si nécessaire.

### Verdict

L'idée est cohérente avec la carte actuelle et avec un futur lit plus grand. Le point faible est **4 rails + 2 vis**, trop contraint pour un châssis vissé. Préférer **2 rails + 2 vis + 1 moteur**, ou adopter directement une architecture à 3 points (Hydra) si Mercury One.1 est confirmé.

## 3. Solutions existantes

| # | Solution | Principe | Moteurs/pilotes | `Z_TILT` | Source |
|---|---|---|---|---|---|
| A | Garder les jambes de force | Déjà installé ; mesurer d'abord | 1 | Non | — |
| B | Kit commercial double Z (Funssor et équivalents) | 2ᵉ vis + guidage à l'avant, 2ᵉ moteur | 2 sur 1 pilote, ou nouvelle carte | Non sur V4.2.2 | [AliExpress](https://de.aliexpress.com/item/1005001360165918.html) |
| C | Kit commercial double Z sur MGN12H | Vis + rails, deux moteurs | 2 | Selon carte | [vxb](https://vxb.com/products/ender-5-pro-dual-z-lead-upgrade-kit-with-dual-moto) |
| D | Mod imprimé, courroie et un seul moteur | 2ᵉ vis et tige à l'avant, courroie GT2 fermée 670 mm | 1 | Non | [kafie1980](https://www.thingiverse.com/thing:3970756) |
| E | Mod imprimé sur pièces d'origine | Réutilise montants, tiges et LM10UU ; **réservé aux Ender 5 Pro déjà en CoreXY sans galets** | 2 | Selon carte | [kornel052](https://www.printables.com/model/1214293-ender-5-pro-dual-z) |
| F | Triple Z E5TZ | Garde le Z arrière et ajoute 2 vis et tiges avant ; accès avant préservé | 3 | Oui avec pilotes supplémentaires | [Printables 435718](https://www.printables.com/model/435718-ender-5-triple-z-e5tz) |
| G | ZeroG Hydra | 3 rails MGN12 de 400 mm, 3 vis TR8, 3 moteurs, lit 255/275 mm sur couplage cinématique (billes Kossel + aimants) | 3 | Oui | [BOM Hydra](http://docs.zerog.one/manual/build/hydra/bill_of_material) |
| H | Votre proposition modifiée | 2 (ou 4 avec flottants) rails, 2 vis, courroie, 1 moteur, nouveau support | 1 | Non | — |

Les kits B et C sont équipés de deux moteurs : sur la V4.2.2, ils devraient partager le seul pilote Z, en série ou en parallèle, avec un courant à vérifier. Les deux vis pourraient se décaler à la coupure ou en cas de perte de pas. Le kit vendu par vxb n'a pas été examiné en détail ; son prix promotionnel peut varier.

## 4. Estimation des coûts

Prix relevés : kit Funssor **74,99 €** ; kit vxb **165,95 $** ; rail Hiwin MGN12H 350 mm **46,99 €** ([AliExpress](https://fr.aliexpress.com/item/1005005658658422.html)) ; ensemble HTA3D comprenant une plaque coulée 330 × 330 × 8 mm, une résistance 220 V de 500 W et une surface PEI ou verre **101 à 109 €** ([HTA3D](https://www.hta3d.com/en/product-bundles/complete-3d-printing-bed-set-300-mm-cast-aluminium-hotbed-pei-coating)). Les autres montants sont des **estimations** à partir de tarifs courants de composants et doivent être confirmés au moment de l'achat.

| # | Solution | Mécanique | Électronique supplémentaire | Total estimé |
|---|---|---|---|---|
| A | Jambes de force + mesure | 0 € (comparateur ~15 € si absent) | — | **0 à 15 €** |
| B | Kit double Z deux moteurs | 75 € | Câble série/parallèle ~5 € ; ou nouvelle carte | **80 à 150 €** |
| C | Kit MGN12H deux moteurs | ~150 € + port | Idem | **160 à 230 €** |
| D | Mod courroie un moteur | Vis + écrou + KFL08 ~15 €, tige 10 mm + LM10UU ~15 €, courroie + 3 poulies + tendeur ~20 €, PETG ~10 €, visserie ~10 € | — | **60 à 80 €** |
| F | Triple Z E5TZ | 2 vis ~25 €, 2 tiges + LM8UU ~15 €, 2 moteurs ~35 €, accouplements, visserie ~15 € | Pilotes supplémentaires : carte 5 à 8 pilotes ~60 à 110 € | **90 € sans `Z_TILT`, 150 à 200 € avec** |
| H | Proposition modifiée, 2 rails, lit actuel réutilisé | 2 MGN12H 350–400 mm : 30 à 40 € en copies / ~95 € Hiwin ; 2 kits T8 à pas de 4 mm + KFL08 ~30 € ; écrous découplés ~15 € ; courroie GT2 fermée + 3 poulies + tendeur ~25 € ; 2 profilés 2020 + équerres + écrous T ~30 € ; support (plaque alu ou cadre 2020) 30 à 70 € ; pièces PETG/ASA ~15 € ; visserie ~20 € | — | **195 à 245 € (copies) / 260 à 300 € (Hiwin)** |
| H′ | Proposition initiale à 4 rails | +2 rails : +30 à 40 € (copies) / +95 € (Hiwin), + pièces flottantes | — | **225 à 285 € / 355 à 395 €** |
| H+ | H ou H′ + lit 300 mm secteur | Ensemble HTA3D ~105 €, relais statique ~15 €, fusible thermique, fil de terre, borniers ~20 € | Relais piloté par la sortie lit | **+140 € environ** |
| G | Hydra (avec Mercury) | 3 MGN12 400 mm 45 à 140 €, 3 TR8 ~40 €, 3 moteurs 45 à 60 €, plaque 255/275 × 8 mm 45 à 70 €, résistance secteur ~30 €, relais ~15 €, chaîne, billes, aimants, visserie ~45 € | Carte ≥ 6 pilotes 60 à 110 € | **325 à 510 €**, Mercury non compris |

## 5. Incidences des éléments actuels

| Élément | Incidence |
|---|---|
| **Jambes de force** | Deviennent inutiles et doivent être retirées avec le support d'origine ; conserver si l'on reste sur la solution A, D ou F. |
| **Plateau verre 235 mm et lit 24 V** | Réutilisables sur un nouveau support (perçage à reprendre). Pinces, vis de nivellement et position du verre changent : refaire `screws_tilt_adjust`. |
| **BLTouch** | Décalages X/Y inchangés (montés sur la tête). Refaire le Z (`z_offset = 2.100` actuel), `SCREWS_TILT_CALCULATE` et **tous** les maillages (`default`, `default_60c`, `default_a_froid`). Revoir `mesh_min/max` et `safe_z_home` si la zone change. |
| **Klipper** | `position_max` du Z à remesurer (300 actuellement, réduit par le nouveau support). `rotation_distance` reste à 4 avec T8 à pas de 4 mm et poulies 1:1 ; il doit être recalculé si l'une de ces valeurs change. Ne pas recopier le [modèle local](../klipper/printer.cfg) sur la configuration active : modifier celle du portable et conserver son bloc `SAVE_CONFIG`. |
| **Carte V4.2.2** | Un seul pilote Z : compatible avec un moteur + courroie. Les solutions à 2 ou 3 moteurs indépendants exigent davantage de pilotes. La SKR Mini E3 V3 possède deux prises Z **câblées sur le même pilote** : elle ne permet pas `Z_TILT_ADJUST` sans extension. |
| **Moteur Z d'origine** | Réutilisable pour l'entraînement par courroie. Le moteur d'extrudeur d'origine est réservé au projet d'éjecteur. |
| **Éjecteur à lame** (non monté) | **Fortement concerné** : rail et longeron sur les montants gauches, faces extérieures et environ 48 mm à l'extérieur, garage devant le verre, zone libre de 5 mm autour du plateau, `z_max_machine` et `hauteur_max` ([relevés](../ender5pro_ejector_v2/README.md)). Des rails Z sur les montants gauches ou un nouveau support peuvent entrer en conflit. **Décider de l'architecture Z avant de fabriquer l'éjecteur**, puis relever les cotes et réexécuter son contrôle. |
| **Variante butoir** | Les valeurs `butoir_*` dépendent de la position du verre et du Z : à recalculer. |
| **Mercury One.1 (feuille de route)** | Si cette conversion est prévue, Hydra évite de refaire le Z deux fois et autorise 255/275 mm. Un support dessiné maintenant doit au moins respecter ces dimensions. |
| **Profils OrcaSlicer** | Volume prudent 200 × 200 × 200 mm : le mettre à jour seulement après mesure des nouvelles courses. |
| **Input Shaper** | À refaire après le changement : la masse du plateau ne joue pas sur X/Y en cartésien, mais la rigidité du châssis peut changer. |
| **Calibrations** | Le PID du plateau est à refaire si le lit, sa masse ou son isolation change ; à refaire entièrement en cas de lit secteur. |

## 6. Recommandation

1. **Mesurer** le défaut restant (section 1). Sans défaut mesurable, garder les jambes de force et attendre la décision Mercury.
2. **Si Mercury One.1 est confirmé** : viser Hydra (G) avec une carte à 6 pilotes ou plus. C'est la seule option qui donne un lit plus grand et `Z_TILT_ADJUST`.
3. **Sinon, ou en attendant** : proposition modifiée H, **2 rails + 2 vis T8 à pas de 4 mm + courroie + 1 moteur**, avec écrous découplés et support prévu pour 275 mm au plus. Elle garde la carte actuelle.
4. Éviter 4 rails rigides sans liaison flottante.
5. Quelle que soit l'option, la choisir **avant** de construire l'éjecteur.
