# Ender 5 Pro — liste de commande définitive

Liste arrêtée le 25 décembre 2026 pour réaliser les deux transformations :

- [ZeroG Mercury One.1](zeroG%20mercury%20one/README.md), conversion CoreXY ;
- [double axe Z](double-z/README.md), qui **exige la conversion CoreXY au préalable**.

Les justifications et mesures sont dans le README de chaque projet. Tous les
sites retenus livrent en France.

## Décisions prises

- **Moteurs X et Y d'origine réutilisés** : ce sont des NEMA 17 standard à arbre
  de 5 mm, déjà pilotés par la V4.2.2, et des conversions Ender 5 les ont gardés
  ([r/ender5](https://www.reddit.com/r/ender5/comments/pgrzvv/mercury_1_corexy_conversion/)).
  Les moteurs de 48 mm recommandés par ZeroG et DREMC n'apportent un gain que
  pour de fortes accélérations. ZeroG prévient qu'il faut
  [rallonger des câbles](https://docs.zerog.one/manual/build/mercury_eva) : des
  câbles de 2 m sont prévus plus bas.
- **Moteur du second Z** : le moteur de rechange en stock.
- **Rails de 330 mm**, valeur de la
  [nomenclature ZeroG](https://docs.zerog.one/manual/build/mercury_eva/bill_of_material)
  pour l'Ender 5 / Pro. La valeur de 300 mm de DREMC n'est pas retenue.
- **Mouvement** : kit POWGE **sans rails**, complété par 3 rails génériques.
- **Visserie Mercury** : kit 3D-Matrix, conforme à la nomenclature ZeroG mais
  sans pièces de réserve. Le complément pour le double Z et la réserve
  viennent d'Amazon.fr.
- **Double Z sur la V4.2.2, par carte de répartition** : les deux moteurs Z
  sont branchés en parallèle sur le seul port Z. Pas de `z_tilt` : les deux
  vis sont mises à niveau à la main, moteurs hors tension, avant le premier
  `G28`. Augmenter le `run_current` de `[stepper_z]`, car le courant du pilote
  se partage entre les deux moteurs. Pas de changement de carte mère.
- **Moteur Z avant** : équerre NEMA 17 en acier du commerce, vissée sur le
  profilé bas avant, **en miroir du moteur Z arrière**. Le `leadscrew_block` du
  bras avant est le symétrique de l'arrière, donc l'axe de la vis avant se
  place à la même distance du profilé que la vis d'origine.
- **Pas de palier haut** : la vis avant reste libre en haut, comme la vis
  d'origine de l'Ender 5 Pro. Un palier fixe en haut contraindrait une vis mal
  alignée et provoquerait du *Z-binding* ; l'accouplement flexible absorbe le
  faux-rond.

**Déjà en stock, ne pas racheter** : NG REVO, extrudeur, BLTouch, moteurs X, Y
et Z, 1 moteur de rechange, 2 tiges Ø 10, 1 vis TR8, 2 roulements linéaires,
supports de tiges, 1 rallonge moteur, filament PETG.

## Commande 1 — AliExpress (mouvement, axes, visserie Mercury)

Délai habituel : 1 à 3 semaines. Livraison gratuite annoncée sur les deux kits.
Sur chaque fiche, **choisir la variante indiquée** avant de payer.

| Article | Qté | Fiche | Variante à choisir | Projet | Prix |
|---|---:|---|---|---|---:|
| Kit de mouvement Mercury One Ender 5 (Pro) : courroie Gates LL-2GT-6 de 5 m, 2 poulies 20 dents et 2 galets dentés 20 dents (alésage 5 mm), 20 roulements F695-2RS, 10 axes 5 × 30 mm, profilé 2020 de 370 mm | 1 | [POWGE 1005003028659872](https://fr.aliexpress.com/item/1005003028659872.html) | **Sans rails** | Mercury | 59,39 € (vérifié) |
| Kit de visserie Mercury One.1 : vis M3 et M5 DIN 912, 35 écrous en T M3, 20 écrous en T M5, 50 inserts M3 Ø 5 × 4, 10 écrous M3, 10 rondelles M3, 40 cales M5 | 1 | [3D-Matrix 1005005482328640](https://fr.aliexpress.com/item/1005005482328640.html) | Ender 5 / Pro | Mercury | 24,79 € (vérifié) |
| Rail MGN12H avec chariot H | 3 | [RDBB 1005001549115363](https://fr.aliexpress.com/item/1005001549115363.html) | **MGN12H, 330 mm**, 1 pièce par lot : en commander 3 | Mercury | ≈ 15–20 € pièce (estimé) |
| Roulements linéaires LM10LUU 10 × 19 × 55 mm | 4 | [LM10LUU 32878604935](https://fr.aliexpress.com/item/32878604935.html) | Lot de 4 | Double Z | ≈ 6 € (estimé) |
| Vis trapézoïdale TR8, **pas 2 / avance 4 mm**, avec écrou laiton à collerette | 1 | [T8 4001339202095](https://fr.aliexpress.com/item/4001339202095.html) | **Avance 4 mm**, 365 mm si la longueur existe, sinon 400 mm à recouper | Double Z | ≈ 10 € (estimé) |
| Tige lisse chromée Ø 10 mm, tolérance h6 | 2 | [Recherche tiges Ø 10 chromées](https://fr.aliexpress.com/w/wholesale-10mm-chrome-rod.html) | **435 mm**, après mesure des tiges d'origine | Double Z | ≈ 20 € (estimé) |
| Accouplement flexible 5 × 8 mm | 1 | [Recherche accouplement 5 × 8](https://fr.aliexpress.com/w/wholesale-flexible-coupling-5x8.html) | Alésages 5 et 8 mm | Double Z | ≈ 3 € (estimé) |

Ne pas prendre les fiches « T8 × 8 pour Ender 3 » : leur avance est de 8 mm.
Les mentions « HIWIN » ou « Gates » sur AliExpress peuvent être des copies.

## Commande 2 — Amazon.fr (complément de visserie et câblage)

Vis à **tête cylindrique six pans creux DIN 912 / ISO 4762** uniquement ;
refuser les têtes bombées ISO 7380, fraisées ou hexagonales. Prix à relever au
moment de la commande.

| Article | Qté utile | Lot | Projet | Usage |
|---|---:|---|---|---|
| M4 × 22 DIN 912 inox A2 | 20 | [SECCARO, 20 pièces](https://www.amazon.fr/dp/B09RWW571D) | Double Z | Bras du plateau. |
| M5 × 12 DIN 912 | 20 | [KONGKI, 50 pièces](https://www.amazon.fr/dp/B0CQJTMJWJ) | Double Z | Supports Z sur le châssis. Vérifier sur la fiche que la tête est cylindrique. |
| M5 × 14 et M5 × 25 DIN 912 | 1 + 5 | Recherche [M5 × 14](https://www.amazon.fr/s?k=vis+M5x14+DIN+912+t%C3%AAte+cylindrique) et [M5 × 25](https://www.amazon.fr/s?k=vis+M5x25+DIN+912+t%C3%AAte+cylindrique), petits lots | Mercury + double Z | M5 × 14 pour la jonction de l'adaptation NG REVO, M5 × 25 pour le double Z. |
| Écrous en T M5 pour profilé 2020 | 20 | [100 écrous marteau M5](https://www.amazon.fr/dp/B0GT5LGWYK) | Double Z | Les 20 du kit 3D-Matrix servent à la Mercury. |
| Écrous en T M4 pour profilé 2020 | 20 | [50 écrous marteau M4](https://www.amazon.fr/dp/B09J8V3FW1) | Double Z | Si le profilé du plateau a une rainure de 6 mm ; sinon des écrous M4 hexagonaux. |
| Coffret M3 DIN 912 de 801 pièces (M3 × 6 à × 35, écrous, rondelles) | 1 | [Coffret 12.9 noir](https://www.amazon.fr/dp/B0CLCZZR5K) | Les deux | 8 vis pour la collerette des écrous TR8 (longueur choisie au montage à blanc), M3 × 6 éventuelles pour les rails, réserve du kit 3D-Matrix. |
| Équerre de moteur NEMA 17 en acier, avec vis M3 | 1 | [Support NEMA 17 acier](https://www.amazon.fr/dp/B07CM3LZD1) | Double Z | Moteur Z avant. Fixée au profilé bas avant par 2 vis M5 × 12 et 2 écrous en T M5 (lots ci-dessus) ; choisir à la réception les trous oblongs qui placent l'axe moteur sous l'écrou TR8 du bras. |
| Carte de répartition pour 2 moteurs Z | 1 | [Adaptateur double Z, 4 broches](https://www.amazon.fr/dp/B0HPF7PRZV) | Double Z | Branche les deux moteurs Z sur le port Z de la V4.2.2. |
| Câbles moteur 2 m, XH2.54 4 broches vers PH2.0 6 broches | 4 | [Lot de 4](https://www.amazon.fr/dp/B0H5YLRJVW) | Les deux | X et Y à leurs nouvelles positions, second Z, et une réserve. Vérifier le brochage moteur avant de brancher. |
| Gaine tressée, serre-câbles | à mesurer | — | Les deux | Faisceau de la tête et des moteurs. |
| Filament ABS ou ASA | 1 kg | Au choix | Mercury | Pièces ZeroG. Les pièces du double Z sont en PETG (stock). |

## Optionnel

| Article | Qté | Lien | Pourquoi |
|---|---:|---|---|
| Accéléromètre USB ADXL345 | 1 | [Recherche Amazon.fr](https://www.amazon.fr/s?k=ADXL345+USB+klipper) | Recalibrer l'Input Shaper après la conversion CoreXY. |
| Moteurs NEMA 17 de 48 mm | 2 | [17HS19-2004S1](https://fr.aliexpress.com/item/1005006225352525.html) | Seulement si les moteurs d'origine manquent de couple ou si leurs arbres ne conviennent pas. |
| Carte à 5 pilotes | 1 | — | Non retenue. Seulement pour un `z_tilt` automatique plus tard ; la carte de répartition ne serait alors plus utile. |

## Budget estimé

| Poste | Montant |
|---|---:|
| Kits POWGE et 3D-Matrix (prix relevés) | 84 € |
| Rails, LM10LUU, TR8, tiges, accouplement (estimé) | 85–100 € |
| Complément Amazon.fr : visserie, écrous, coffret M3 (estimé) | 50–65 € |
| Carte de répartition, câbles moteur, équerre moteur Z (estimé) | 30–40 € |
| Filament ABS ou ASA (estimé) | 20–25 € |
| **Total, sans les options** | **≈ 270–315 €** |

## À vérifier avant de payer

- Mesurer les tiges Ø 10 et la vis TR8 d'origine pour confirmer 435 mm et 365 mm.
- Mesurer la largeur des galets dentés reçus pour choisir l'entretoise imprimée de
  8,5, 9 ou 10 mm.
- Confirmer la longueur M4 × 22 au montage à blanc des bras du double Z.
- Vérifier la longueur et le méplat de l'arbre des moteurs X et Y d'origine, et
  que l'arbre traversant du moteur Y ne gêne pas son support.

## Points de montage sans incidence sur la commande

La liste ci-dessus est complète pour les deux projets. Les points suivants se
règlent au montage avec des pièces imprimées ou du stock :

- Fixation du BLTouch sur la tête Mercury : pièce imprimée, avec les vis du
  coffret M3.
- Éjecteur (`ender5pro_ejector_v2`) : il évacue les pièces par l'avant, où se
  trouvent désormais la vis et le moteur Z avant. Vérifier le dégagement ou
  déplacer l'éjecteur.
