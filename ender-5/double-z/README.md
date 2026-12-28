# Ender 5 Pro → double axe Z

Étude du 24 décembre 2026 du modèle [Ender 5 Pro Dual Z](https://www.printables.com/model/1214293-ender-5-pro-dual-z)
de kornel052 (remix inspiré du VORON Legacy), pour la [machine actuelle](../README.md).

**Verdict : pas montable sur la machine actuelle.** L'auteur indique
explicitement que le mod ne fonctionne **que sur une Ender 5 Pro déjà
convertie en CoreXY, sans galets**. Il vient donc **après** la
[conversion ZeroG Mercury One.1](../zeroG%20mercury%20one/README.md), pas avant.
Ne rien commander de spécifique avant d'avoir levé les points bloquants
ci-dessous.

## Fichiers

- [stl/](stl/) : les 5 STL publiés, extraits de
  [l'archive Printables](ender-5-pro-dual-z_stl-model_files.zip). La page
  indique **« Print x2 » pour chaque fichier**, soit 10 pièces.
- [printables-1214293-ender-5-pro-dual-z.pdf](printables-1214293-ender-5-pro-dual-z.pdf) :
  copie de la page du modèle (description, nomenclature, licence).
- Les deux fichiers Fusion 360 (`ender5pro_dualz_arms.f3d`,
  `ender5pro_dualz_assembly.f3d`) ne sont pas dans l'archive STL. Ils seraient
  utiles pour lever les questions de montage listées plus bas.

Licence : [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/),
crédit kornel052. Usage non commercial uniquement.

## Analyse des STL

Les STL sont exportés dans le repère de l'assemblage : leurs positions
relatives permettent de reconstituer le montage.

| Fichier | Qté | Dimensions (mm) | Volume | Rôle déduit |
|---|---:|---|---:|---|
| [arm_top_left.stl](stl/arm_top_left.stl) | 2 | 106,8 × 47,8 × 22 | 34,7 cm³ | Bras haut : alésage de roulement, semelle vissée au profilé du plateau, extrémité vers le centre. |
| [arm_top_right.stl](stl/arm_top_right.stl) | 2 | 106,8 × 47,8 × 22 | 34,7 cm³ | Symétrique du précédent. |
| [arm_bottom_left.stl](stl/arm_bottom_left.stl) | 2 | 55,4 × 47,8 × 22 | 20,0 cm³ | Bras bas : second appui du même roulement. |
| [arm_bottom_right.stl](stl/arm_bottom_right.stl) | 2 | 55,4 × 47,8 × 22 | 20,0 cm³ | Symétrique du précédent. |
| [leadscrew_block.stl](stl/leadscrew_block.stl) | 2 | 32,6 × 48 × 20 | 18,9 cm³ | Support de l'écrou TR8, fixé par 2 vis M5 dans un profilé. |

Disposition reconstituée :

- Les bras haut et bas sont **coaxiaux** et superposés (cotes Z 405–427 et
  433–455 mm) : ils tiennent ensemble **un roulement long LM10LUU de 55 mm**.
- Une rangée comprend **2 tiges espacées d'environ 194 mm**, les deux bras
  hauts se rejoignant au centre. Chaque fichier en double correspond donc à
  l'ensemble **arrière** (remplace le chariot Z d'origine) et à un nouvel
  ensemble **avant**. Le plateau n'est plus en porte-à-faux.

Cotes relevées dans les maillages :

| Élément | Mesure | Conséquence |
|---|---|---|
| Alésage des roulements | Ø 19,8 mm sur toute la hauteur (Ø 20,1 sur la première couche) pour un roulement de Ø 19 mm | Environ 0,8 mm de jeu au diamètre dans le fichier. Imprimer d'abord un bras bas et vérifier que le roulement est tenu sans jeu ni contrainte. |
| Trous M4 des bras | Ø 4,2 mm, par paires espacées de 32 mm ; semelle de **12 mm** | Une M4 × 22 dépasse de 10 mm sous la semelle, plus que la profondeur d'une rainure de 2020 (environ 6 mm). Le type d'écrou et la longueur sont à confirmer sur le profilé réel. |
| Extrémité des bras hauts | Ø 4,3 mm sur 7 mm, lamage Ø 12 mm au-dessus | Fixation M4 tête noyée ; la pièce réceptrice n'est pas identifiée. |
| Trous M5 du bloc | Ø 5,4 mm, entraxe 32,4 mm, **20,6 mm** de matière | Une M5 × 25 laisse environ 4,4 mm de filet dans l'écrou de profilé : cohérent. |
| Logement d'écrou | Alésage Ø 11 mm et 4 lobes jusqu'à R 10,6–12 mm | Correspond à un écrou TR8 à collerette (corps Ø 10,2, vis sur Ø 16). **Il faut 4 vis M3 par écrou**, absentes de la liste de l'auteur. |

Qualité des maillages : quatre fichiers sont fermés. `arm_bottom_right.stl`
contient deux fragments de surface sans volume en plus du corps principal,
qui est fermé et de même volume que son symétrique : les trancheurs les
ignorent, aucune réparation n'est nécessaire.

## Compatibilité avec notre machine

| Point | Situation | Décision |
|---|---|---|
| Cinématique CoreXY | **Prérequis de l'auteur.** La machine est encore cartésienne à galets ; la conversion Mercury est préparée mais pas faite. | Bloquant : monter le double Z après la conversion. |
| Supports hauts des tiges | L'auteur recommande les supports Z ZeroG en haut et les supports d'origine en bas. Le dossier ZeroG contient une paire [Z_DropBracket_5Pro_1](../zeroG%20mercury%20one/STL-ZeroG-5Pro-8.5mm-Tnut/Z_DropBracket_5Pro_1.stl) / [_2](../zeroG%20mercury%20one/STL-ZeroG-5Pro-8.5mm-Tnut/Z_DropBracket_5Pro_2.stl) pour les tiges arrière. | Imprimer **une paire de plus** pour l'avant, sous réserve de dégagement avec les tours avant et les plaques de tension ZeroG. Les 4 supports d'origine (2 hauts, 2 bas) servent alors en bas. |
| Jambes de force du plateau | Elles renforcent le chariot Z d'origine, remplacé par les bras arrière. | Elles seront déposées. |
| Éjecteur par butoir | L'[éjecteur](../ender5pro_ejector_v2/README.md) pousse les pièces par l'avant du plateau, là où arrivent les tiges, la vis et les bras avant. | **Conflit probable** : vérifier le passage des pièces ou renoncer à l'un des deux projets. |
| Moteur et palier de la vis avant | Le mod ne fournit **ni support moteur ni palier** pour la seconde vis. | **Décidé** : équerre NEMA 17 en acier du commerce sur le profilé bas avant, en miroir du moteur arrière (le `leadscrew_block` avant est symétrique de l'arrière). **Pas de palier haut**, comme la vis d'origine : l'accouplement flexible absorbe le faux-rond et évite le *Z-binding*. |
| Carte Creality V4.2.2 | Un seul port Z, et ses 4 pilotes (X, Y, Z, E) sont tous utilisés, en CoreXY aussi. | **Décidé** : carte de répartition, deux moteurs en parallèle sur le port Z, sans `z_tilt`. Une carte à 5 pilotes reste une option non retenue. |
| Pas de la vis | `rotation_distance: 4` dans la configuration Klipper : la vis d'origine est une TR8 de **pas 2 mm, avance 4 mm**. | La seconde vis doit être identique (TR8 × 4, P2). Une T8 × 8 ou T8 × 2 décalerait les deux côtés. |
| Calibration | Le chariot Z et la géométrie du plateau changent. | Refaire le Z, les vis du plateau, les maillages et le contrôle des décalages de la sonde. |

Avec deux moteurs sur un seul pilote, ils partagent le courant réglé : vérifier
le réglage du pilote et l'échauffement des moteurs. Moteurs hors tension, les
deux vis peuvent se décaler : contrôler le parallélisme plateau/portique avant
chaque mise en service.

## Liste d'achat et comparaison avec le stock

Stock pris en compte : la machine montée (2 tiges Ø 10, 1 vis TR8 avec son
écrou, 1 moteur Z, 2 roulements, 4 supports de tiges) et le stock déclaré le
24 décembre : **un moteur NEMA 17 de rechange, un câble ou une rallonge
moteur, du filament PETG**.

### Liste de l'auteur

| Article | Besoin total | En stock | À commander | Précisions |
|---|---:|---:|---:|---|
| Roulements LM10LUU 10 × 19 × 55 mm | 4 | 2 (machine) | **2** (ou 4) | L'auteur conseille 4 roulements sans collerette pour l'aspect ; ceux d'origine ont une collerette. Mesurer ceux de la machine avant commande. |
| Tiges lisses Ø 10 × 435 mm | 4 | 2 (machine) | **2** | Mesurer la longueur des tiges d'origine ; sinon en acheter 4 identiques. Plus longues possible, à recouper. |
| Vis trapézoïdale TR8, 365 mm, avec écrou laiton à collerette | 2 | 1 (machine) | **1** | **Pas 2 mm, avance 4 mm**, comme l'origine. Écrou identique à celui d'origine pour le bloc. |
| Moteur NEMA 17 | 2 | 1 (machine) + **1 de rechange** | **0** | Couvert par le moteur de rechange : vérifier pas de 1,8°, arbre Ø 5 mm et sa longueur, courant, et le même modèle que le Z d'origine en cas de câblage en parallèle. Ne pas l'affecter en même temps aux moteurs XY de la Mercury. |
| Écrous M5 à insertion (roll-in) pour 2020 | 20 | 0 | **20** | Pour les supports Z. S'ajoutent aux 20 écrous en T M5 de la liste Mercury. |
| Vis M5 × 12 | 20 | 0 | **20** | Supports Z. |
| Vis M5 × 25 | 5 | 0 | **5** | 2 par bloc d'écrou, soit 4, plus 1 de réserve. |
| Vis M4 × 22 | 20 | 0 | **20** | 12 dans les bras hauts, 8 dans les bras bas. Longueur à confirmer (voir analyse). |

### Ajouts non listés par l'auteur

| Article | Qté | En stock | À commander | Précisions |
|---|---:|---:|---:|---|
| Écrous M4 (en T pour 2020 ou hexagonaux selon le profilé) | 20 | 0 | **20** | Les M4 × 22 doivent se visser dans quelque chose : à confirmer sur le profilé du plateau. |
| Vis M3 pour la collerette des écrous TR8 | 8 | 0 | **8** | 4 par écrou ; longueur, et écrous M3 éventuels, à définir au montage à blanc. |
| Accouplement 5 × 8 mm | 1 | 0 | **1 si nécessaire** | Seulement si le moteur de rechange n'a pas de vis intégrée et si le Z d'origine est accouplé de la même façon. |
| Carte de répartition pour 2 moteurs Z | 1 | Câble/rallonge en stock | **1** | La rallonge en stock peut servir pour le moteur avant ; elle ne remplace pas la carte de répartition. |
| Équerre de moteur NEMA 17 en acier | 1 | 0 | **1** | Moteur Z avant, fixée par 2 vis M5 × 12 et 2 écrous en T M5. Pas de palier haut. |
| Filament PETG ou ABS | ≈ 330 g au maximum | PETG en stock | **0** | Volume plein des 10 pièces : 257 cm³, soit environ 330 g de PETG ; moins avec 30–40 % de remplissage. S'ajoute la paire de supports Z ZeroG. |

**Bilan** : seuls le moteur, la rallonge et le filament sont couverts. Il reste
à commander 2 roulements, 2 tiges, 1 vis TR8 × 4 avec écrou, la visserie, la
carte de répartition, l'équerre du moteur avant et l'accouplement. La liste
consolidée est dans [README-a-commander.md](../README-a-commander.md).

## Impression

Réglages de l'auteur : couches de 0,2 mm, buse 0,4 mm, remplissage 30 à 40 %,
PETG ou ABS. Le PETG en stock convient d'après l'auteur ; les supports Z ZeroG
sont conçus pour l'ABS ou l'ASA (voir le [guide Mercury](../zeroG%20mercury%20one/README.md#préparation-et-mise-en-service)).
Commencer par un bras bas pour valider l'ajustement du roulement avant
d'imprimer le reste. Le profil OrcaSlicer 0,4 mm existe ; la buse 0,4 mm doit
être montée et le maillage PETG réalisé avant impression.

## Ordre de travail

1. Terminer et mettre en service la conversion Mercury One.1.
2. Commander selon [README-a-commander.md](../README-a-commander.md).
3. Trancher le sort de l'éjecteur ou de son trajet d'évacuation.
4. Monter l'équerre du moteur avant en miroir du moteur arrière, et confirmer
   la fixation M4 des bras.
5. Montage à blanc, machine hors tension : coulissement libre sur toute la
   course Z, parallélisme des deux vis, dégagement avec les pièces ZeroG.
6. Mise en service à basse vitesse, puis BLTouch, Z, vis du plateau et
   maillages. Ajuster le `run_current` de `[stepper_z]` pour deux moteurs, et
   mettre les deux vis à niveau à la main, hors tension, avant chaque mise en
   service.
