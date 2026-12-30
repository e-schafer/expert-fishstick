# Ender 5 Pro → ZeroG Mercury One.1

Préparation du 24 décembre 2026 à partir de la [configuration actuelle](../README.md) :
Ender 5 Pro, Micro Swiss NG REVO direct drive, BLTouch, plateau en verre,
carte Creality V4.2.2 et Klipper. Le Z d'origine et ses jambes de force sont
conservés ; Hydra et le remplacement de la tête ne font pas partie de cette
sélection.

**Le support ajouté convient au chariot MGN12H sur plan, mais pas à notre
configuration complète tel quel.** Il faut une fixation BLTouch adaptée et
un montage à blanc pour valider le NG REVO et le portique sur la Pro. Ne pas
démonter la machine ni commander les pièces spécifiques à la tête sur la
seule base de ce dossier.

## Fichiers imprimables

Le [configurateur officiel](https://docs.zerog.one/manual/build/mercury_eva/printed_files)
a été utilisé avec les choix **Ender 5/Pro**, **galet denté 8,5 mm** et
**plaque T-nut**.

- [STL ZeroG](STL-ZeroG-5Pro-8.5mm-Tnut/) : 25 STL et un PDF.
  Les fichiers décompressés sont identiques à ceux des deux archives ZeroG,
  retirées comme doublons. Le lot contient aussi des outils et des pièces
  optionnelles. Le dossier [customExtrusion](STL-ZeroG-5Pro-8.5mm-Tnut/customExtrusion/)
  concerne une extrusion spéciale ; son fichier `PLUS` n'est pas destiné à
  cette Ender 5 Pro.
- [Entretoises alternatives 9 et 10 mm](STL-variantes-poulies/) : choisir
  **un seul jeu** selon la largeur réelle du galet denté, et non la largeur de
  courroie. Le choix 8,5 mm est provisoire. Suivre le
  [guide de mesure ZeroG](https://docs.zerog.one/assets/images/instructions/m1_1/spacer_instruction.pdf).
- La plaque T-nut évite le taraudage du profilé ; elle utilise des vis M5 et
  des écrous en T. Les adaptateurs Z sont ceux pour Ender 5/Pro ; vérifier leur
  compatibilité avec les jambes de force et le plateau en verre.

Les STL ZeroG sont distribués sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/),
crédit ZeroG ; voir aussi le [dépôt source](https://github.com/ZeroGDesign/docs/tree/gh-pages/docs/assets/stl/m1_1).
Le [manuel de montage](mercury_one_1_instruction_18-02-2024.pdf) est déjà présent.

### Adaptation Micro Swiss : vérification du support ajouté

La contribution [MicroSwiss NG for Mercury One with Cable Chain](https://www.thingiverse.com/thing:7050319)
de GupperKay est extraite dans [microswiss_revo_bracket](microswiss_revo_bracket/) :
[15 STL](microswiss_revo_bracket/files/), [illustrations](microswiss_revo_bracket/images/),
[notice](microswiss_revo_bracket/page.txt) et [licence CC BY-SA](microswiss_revo_bracket/LICENSE.txt).
Ce n'est pas une tête EVA. Le configurateur EVA 2.4 ne propose pas notre kit ;
un choix E3D V6 ou un support de sonde EVA ne le remplace pas.

| Élément | Vérification | Décision |
|---|---|---|
| [Support CoreXY](microswiss_revo_bracket/files/Extruder_-_CoreXY_Bracket.stl) et chariot X | Maillage fermé ; encombrement 88,1 × 12,55 × 52,65 mm. Les coupes du STL montrent quatre passages Ø 3,2 mm environ en carré de **20 × 20 mm**, conforme à l'implantation M3 du [chariot MGN12H](https://www.hiwin.cz/download/28d58579631bcce7bd8ba23096a797f9), pas du MGN12C. | Compatible côté entraxes. L'appui fait 4 mm d'épaisseur : une M3 × 8 sans rondelle en dépasse de 4 mm. Le modèle HIWIN ne donne que 3,5 mm de profondeur filetée nominale : vérifier la longueur utile sur le chariot réel pour éviter le talonnage ou un blocage. |
| NG REVO M3302 et [carénage](microswiss_revo_bracket/files/Extruder_-_Fan_Shroud.stl) | Le carénage est dérivé d'un [modèle conçu pour le REVO](https://www.thingiverse.com/thing:6351154). Cela ne confirme pas les trois appuis de l'extrudeur ni la position buse/conduit. Le STL du carénage a trois arêtes ouvertes et une arête commune à quatre triangles. | Vérifier les trois fixations de l'extrudeur réel. Contrôler ou réparer le maillage du carénage et vérifier les couches dans OrcaSlicer avant impression ; valider ensuite les ventilateurs, le dégagement du HeaterCore et l'accès à la buse. |
| [Support de sonde](microswiss_revo_bracket/files/Extruder_-_MicroProbe_Bracket.stl) | Conçu pour la **BTT MicroProbe**, pas le BLTouch. Les deux perçages de sonde sont espacés de 17 mm dans le STL. La [vue de montage](microswiss_revo_bracket/images/Screenshot_2025-05-19_at_10.44.57PM.png) montre une fixation spécifique au carénage. | Ne pas imprimer pour notre BLTouch. Vérifier si le support actuel ou le [support officiel Micro Swiss M3302](https://www.thingiverse.com/thing:5979809) peut se monter sur cette adaptation ; sinon prévoir un adaptateur dédié et régler sa hauteur. |
| Jonctions X, [serre-courroies](microswiss_revo_bracket/files/Extruder_-_Belt_Clamps.stl) et [butée X](microswiss_revo_bracket/files/X-Stop_Switch_-_Bracket.stl) | L'auteur prévoit les **quatre jonctions modifiées** avec le rail X côté avant. Les pièces gauches mesurent 59,58 mm de profondeur, contre 54,58 mm pour celles de ZeroG ; le [montage de référence ToeRungo v2](https://www.thingiverse.com/thing:7000091) est sur Ender 5 **Plus**. | Ce n'est pas un remplacement isolé du chariot EVA. Vérifier l'ensemble, notamment l'alignement des deux courroies, la fixation de la traverse 370 mm, l'actionnement de la butée avant collision et la course utile sur la Pro. Ne pas combiner les jonctions des deux versions sans cette vérification. |
| Chaîne et supports de câbles | Optionnels d'après la notice ; les longueurs du montage Plus ne sont pas validées sur la Pro. | Ne pas imprimer le lot de maillons par défaut. Choisir le chemin du faisceau et vérifier son rayon de courbure et sa liberté sur toute la course. |

Pour l'essai, garder la base ZeroG Ender 5/Pro, y compris ses adaptateurs Z.
Présenter le support, son serre-courroie, ses quatre jonctions et sa butée
ensemble, machine froide et hors tension. Vérifier la course sur tout le
plateau, les pinces du verre, les dégagements du moteur et du faisceau, et le
passage des courroies sans frottement. La pointe du BLTouch doit rester
au-dessus de la buse rentrée et descendre sous la buse déployée. Une fois la
sonde testée, remesurer les décalages X/Y, refaire le Z et les maillages ;
les valeurs actuelles ne sont pas transférables.

L'autre [adaptateur communautaire explicitement NG REVO](https://www.thingiverse.com/thing:7210368/files)
n'est pas inclus et ne doit pas être mélangé à la contribution de GupperKay
sans vérification des interfaces.

## Liste d'achat provisoire

Ne pas additionner cette liste à un kit complet sans vérifier son contenu.
La [nomenclature ZeroG](https://docs.zerog.one/manual/build/mercury_eva/bill_of_material)
se dit elle-même incomplète et comprend des éléments pour EVA : les quantités
ci-dessous constituent une base d'approvisionnement, avec pièces de rechange
pour les vis, pas un décompte garanti de la tête NG. La colonne « à acheter »
suppose qu'aucun kit Mercury ni stock de vis n'est déjà disponible.

### Mouvement et structure

| À acheter | Quantité | Précisions |
|---|---:|---|
| Rails linéaires MGN12H avec chariot H | 3 | **330 mm**, confirmé par la [nomenclature ZeroG](https://docs.zerog.one/manual/build/mercury_eva/bill_of_material) pour l'Ender 5 / Pro. La [BOM du kit DREMC](https://support.dremc.com.au/support/solutions/articles/51000348211-zero-g-mercury-one-1-motion-hardware-bom) indique 300 mm ; on retient la valeur ZeroG. |
| Profilé aluminium 2020 | 1 | Longueur 370 mm pour le portique standard ; le profilé léger est une alternative, pas un second profilé à acheter automatiquement. |
| Moteurs NEMA 17 XY | 0 (réemploi) | **Les moteurs X et Y d'origine sont réutilisés** : NEMA 17 standard, arbre de 5 mm, déjà reconnus par la V4.2.2. Des conversions Ender 5 les ont gardés ([r/ender5](https://www.reddit.com/r/ender5/comments/pgrzvv/mercury_1_corexy_conversion/)). Des moteurs de 48 mm (LDO-42STH48, recommandés par DREMC) ne sont utiles que pour viser de fortes accélérations. Prévoir de rallonger ou remplacer leurs câbles, comme le signale [ZeroG](https://docs.zerog.one/manual/build/mercury_eva). Vérifier que l'arbre traversant du moteur Y ne gêne pas le support moteur. |
| Courroie GT2 / 2GT largeur 6 mm | 6 m | Gates LL-2GT ou équivalent adapté ; longueur de kit DREMC, à vérifier si achat séparé. |
| Poulies motrices GT2 20 dents, courroie 6 mm | 2 | Alésage adapté à l'arbre moteur choisi. |
| Galets dentés GT2 20 dents, courroie 6 mm | 2 | Vérifier l'alésage et mesurer la largeur totale pour choisir l'entretoise imprimée. |
| Roulements à collerette F695-2RS, 5 × 13 × 4 mm | 20 | Pour les empilements du système de mouvement. |
| Axes de précision 5 × 30 mm | 10 | Axes cylindriques, pas vis M5. |
| Inserts thermiques M3, Ø extérieur 5 × longueur 4 mm | 50 | Base ZeroG. La contribution NG utilise 9 inserts M3 dans le support et 1 dans le carénage ; comparer les inserts disponibles aux logements avant de les monter. |
| Écrous hexagonaux M3 | 10 | Base ZeroG. |
| Rondelles M3 | 10 | Base ZeroG. |
| Rondelles/cales M5 | 40 | ZeroG indique des rondelles ; DREMC demande d'utiliser les entretoises de précision fournies par son kit pour les piles de roulements. Suivre la notice du kit choisi. |
| Écrous en T M3 pour profilé 2020 | 35 | Type à ressort, insertion dans la rainure. |
| Écrous en T M5 pour profilé 2020 | 20 | Type à ressort ; comprend la sélection de principe T-nut. |

### Visserie standard ZeroG

Vis à tête cylindrique six pans creux ISO 4762 / DIN 912. Les quantités ZeroG
incluent une réserve et ne sont pas corrigées pour l'abandon de la tête EVA.
La visserie M4 × 20 réservée à l'Ender 5 Plus est exclue.

| Taille | Quantité | Taille | Quantité |
|---|---:|---|---:|
| M3 × 8 | 65 | M5 × 8 | 6 |
| M3 × 12 | 8 | M5 × 12 | 6 |
| M3 × 16 | 8 | M5 × 20 | 4 |
| M3 × 20 | 14 | M5 × 50 | 6 |
| M3 × 25 | 5 | | |
| M3 × 30 | 8 | | |
| M3 × 35 | 12 | | |

DREMC ajoute 12 vis M3 × 6 pour ses rails/chariots LDO : les prévoir **si ce
kit ou ces rails les demandent**, pas comme exigence universelle. La longueur
de vis de chaque rail doit correspondre au chariot et ne pas le bloquer.

### Impression, câblage et éléments à vérifier

| Article | Statut |
|---|---|
| Filament ABS ou ASA | À prévoir ; quantité à déterminer après sélection des pièces et tranchage. ZeroG conçoit ses pièces pour ces matériaux, avec retrait ; une enceinte et une ventilation/filtration adaptées sont nécessaires. |
| Carte de contrôle | V4.2.2 déjà installée : sa conservation n'est pas validée avec les moteurs et le câblage choisis. Ne pas acheter une carte de remplacement sans vérification des pilotes, courants et sorties nécessaires. |
| NG REVO, moteur d'extrudeur, HeaterCore, BLTouch | Déjà installés ; ne pas racheter. Vérifier la référence, l'état et les fixations. |
| Ventilateurs de tête | Réutilisation à confirmer sur le carénage retenu. Le modèle d'origine du remix prévoit une turbine 4020 ; vérifier l'empreinte du STL et des ventilateurs actuels avant commande, ainsi que leur tension. |
| Rallonges, connecteurs, gaine et serre-câbles | Quantités et longueurs à mesurer après implantation des moteurs fixes et du faisceau mobile ; ne pas supposer que les câbles actuels suffisent. |
| Vis de la tête NG et du portique | Pour son montage, GupperKay indique 4 × M3 × 8 pour le chariot, 3 × M3 × 12 pour l'extrudeur, M3 × 12 et M3 × 16 pour le carénage, et une M5 × 14 à la jonction gauche hors BOM ZeroG. Vérifier les longueurs sur le matériel réel (notamment le chariot) avant achat et déduire le stock. |
| Fixation BLTouch | À confirmer ou adapter. Les 2 vis M3 × 6 du support MicroProbe ne valident pas la fixation de notre BLTouch. |
| Accéléromètre USB | Recommandé pour recalibrer l'Input Shaper ; non indispensable au montage. |

## Préparation et mise en service

- [Réglages ZeroG](https://docs.zerog.one/standard/print/settings) : première
  couche 0,25 mm, couches 0,20 mm, largeur forcée 0,40 mm, quatre parois,
  cinq couches supérieures et inférieures, remplissage 40 %, jointure arrière,
  sans supports pour les pièces ZeroG. Conserver l'orientation fournie. Ces
  consignes ne s'appliquent pas nécessairement aux pièces communautaires :
  GupperKay demande des supports pour le bracket CoreXY et le carénage.
- Projets OrcaSlicer non tranchés, communs à la machine `E3D Ender-5 Pro Klipper NG REVO 0.4 nozzle`,
  au processus intégré `0.20mm ZeroG Mercury One.1` (réglages ci-dessus, bordure 3 mm, plaque
  haute température) et au filament `eSUN ASA+` (260 / 100 °C, ventilateur 10–40 %, 8 mm³/s ;
  voir le [README des profils](../orca_profiles/README.md)). Aucun G-code n'a été généré.
  - [Structure Mercury](Mercury-One.1_E5Pro_structure_eSUN-ASA%2B_0.4.3mf) : deux plateaux
    200 × 200 mm, 20 + 8 pièces physiques (24 objets) : base ZeroG, outils, adaptateurs Z,
    bras arrière, quatre jonctions X et butée X GupperKay. Sans supports.
  - [Platine NG REVO](NG-REVO_platine_Mercury-One.1_eSUN-ASA%2B_0.4.3mf) : un plateau, support
    CoreXY, carénage et deux serre-courroies, placés dans la zone de maillage X20–170 / Y20–200.
    Supports activés pour le support CoreXY et le carénage ; contrôler l'aperçu.
- État constaté le 29 décembre 2026 par lecture Moonraker : Klipper en `shutdown`,
  `max_temp` buse 250 °C, `nozzle_diameter` déclaré 0,8 mm, maillage X20–170 / Y20–200.
  L'utilisateur indique qu'une buse 0,4 mm est montée : la déclarer dans Klipper. Les projets
  ASA+ ne sont pas imprimables en l'état : ne relever `max_temp` qu'après vérification du
  HeaterCore et des composants, prévoir enceinte, extraction extérieure et maillage à 100 °C.
- La machine actuelle n'a pas de validation d'impression ABS/ASA documentée :
  qualifier le matériau et l'adhésion entre couches avant d'imprimer les pièces
  structurelles ; ne pas remplacer par du PLA sans validation du concepteur.
- Avant démontage, sauvegarder la configuration Klipper active du portable.
  Après transformation, adapter la cinématique CoreXY, les sens et fins de
  course, les limites et les courants ; ne pas réutiliser les anciennes
  positions ou macros sans vérification. Vérifier à froid les câbles et
  dégagements sur toute la course, la sonde, puis recalibrer Z, maillage et
  Input Shaper. Ne pas faire de chauffe ou de déplacement non surveillé.
