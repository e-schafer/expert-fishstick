# Ender 5 Pro – éjecteur par butoir de tête (variante)

> Variante sans matériel supplémentaire. Le système principal de ce dossier est l'[éjecteur à lame indépendante](README.md). Les deux ne s'installent pas ensemble : inclure soit `ejector.cfg`, soit `lame.cfg`. Le « README.md » cité dans [ejector.cfg](klipper/ejector.cfg) désigne ce fichier.

Un butoir intégré au carénage des ventilateurs de la tête (Micro Swiss NG REVO) pousse les pièces refroidies hors du plateau par l'avant. Il n'y a ni moteur, ni carte, ni câblage supplémentaire : ce sont les axes X, Y et Z de l'imprimante qui travaillent, pilotés par des macros Klipper.

**État : validé hors machine seulement.** Le maillage a été contrôlé et les macros simulées, mais rien n'a encore été imprimé, monté ni essayé sur l'imprimante. Suivre la [mise en service](#mise-en-service) dans l'ordre.

## Principe

![Carénage avec butoir intégré : monté, vu de côté et en position d'impression](plans/carenage_butoir.png)

1. En fin d'impression, la tête recule et attend que le plateau refroidisse.
2. Le plateau remonte jusqu'à mettre la buse à 1 mm du verre, donc la barre à 3 mm.
3. La tête avance et la barre pousse les pièces vers l'avant, en trois couloirs qui se recouvrent.
4. Entre deux couloirs, le plateau redescend pour que la tête revienne au-dessus des pièces.

Pendant l'impression, la barre reste 2 mm au-dessus de la couche en cours.

## Fichiers

| Fichier | Rôle |
|---|---|
| [stl/carenage_butoir.stl](stl/carenage_butoir.stl) | Carénage avec butoir intégré : la pièce à imprimer (85 × 69 × 50 mm). |
| [stl/REVO_FanShroud_NGR4010A_STL.stl](stl/REVO_FanShroud_NGR4010A_STL.stl) | Carénage d'origine Micro Swiss, repris tel quel comme base. |
| [cad/carenage_butoir.py](cad/carenage_butoir.py) | Ajoute le butoir au carénage d'origine et contrôle le résultat. |
| [plans/carenage_butoir.png](plans/carenage_butoir.png) | Vue de la pièce montée et en position d'impression. |
| [cad/vue_carenage.py](cad/vue_carenage.py) | Régénère cette vue à partir des STL. |
| [klipper/ejector.cfg](klipper/ejector.cfg) | Réglages et macros d'éjection. |
| [klipper/moonraker_job_queue.conf](klipper/moonraker_job_queue.conf) | File d'attente Moonraker, enchaînement automatique désactivé. |

Les fichiers `butoir_tete` et `vue_montage` appartiennent à la [variante vissée](#variante-vissée), première version du butoir.

## Cotes utilisées

| Cote relevée sur la machine | Valeur |
|---|---|
| Hauteur entre les vis basses du ventilateur avant et la pointe de buse | 26 mm |
| Distance horizontale entre la buse et les têtes de vis du ventilateur | 35 mm |
| Espace libre devant le ventilateur, tête tout à l'avant | 10 mm |
| Plateau | verre collé, sans pince |

Le reste est relevé sur le STL Micro Swiss : vis du ventilateur à l'entraxe de 32 mm, ventilateur logé dans une poche de 10 mm, conduit d'air de la soufflante sous la poche.

**Contrôle à faire avant d'imprimer.** Avec la cote de 26 mm, les deux bouches d'air du carénage actuel, de part et d'autre de la buse, se trouvent environ 4 mm au-dessus de la pointe de buse. Si ce n'est pas ce que montre la machine, corriger `--screw-to-tip` et [régénérer](#régénérer-les-fichiers).

Ce qui en découle :

- La barre fait 80 mm de large, centrée sur la buse. Elle reste dans la largeur actuelle de la tête, entre la sonde BLTouch à gauche et la soufflante à droite.
- Son dessous est 2 mm au-dessus de la pointe de buse, soit 2,2 mm sous les bouches d'air.
- Sa face avant est 5,2 mm devant le ventilateur. Il reste donc environ 5 mm de garde quand la tête est à Y = 0.
- `butoir_avant` vaut 40 mm par défaut (35 + 5,2, sans retrancher la hauteur des têtes de vis). Cette valeur est à remesurer une fois le carénage monté.
- La zone éjectable par défaut est X de 0 à 220, Y jusqu'à 172, pour des pièces de 6 à 50 mm de haut.

```
vue de dessus                      arrière (Y = 220)
        ┌────────────────────────┐
        │ interdit : la tête et  │  Y > 172
        │ le butoir y descendent │
        ├────────────────────────┤
        │                        │
        │     zone éjectable     │
        │                        │
        └────────────────────────┘
          │       │       │         couloirs X = 40, 110, 180
          ▼       ▼       ▼         avant (Y = 0) : chute des pièces
```

## Impression du carénage

Imprimer [carenage_butoir.stl](stl/carenage_butoir.stl) dans l'orientation du fichier : face arrière à plat sur le plateau, butoir en haut. C'est l'orientation du STL Micro Swiss. Ne pas retourner la pièce : les dessous du butoir sont inclinés à 45° ou plus pour cette orientation.

| Réglage | Valeur | Raison |
|---|---|---|
| Matériau | PETG | Voir la tenue à la chaleur ci-dessous. |
| Buse | 0,6 mm | Les parois du carénage font 0,7 à 1,2 mm : une ou deux lignes. |
| Hauteur de couche | 0,16 mm, première couche à 0,24 mm | Donne des dessous à 45° propres sous le butoir. |
| Largeur de ligne | 0,62 mm | |
| Générateur de parois | Arachne | Adapte la largeur des lignes aux parois fines, que le mode classique imprime mal. |
| Parois | 3 | |
| Couches pleines dessus et dessous | 5 | |
| Remplissage | 40 %, gyroïde | Ne concerne que le butoir, le plancher du ventilateur et ses montants. |
| Supports | arborescents, sur le plateau uniquement, seuil 45° | Voir ci-dessous. |
| Distance Z des supports | 0,2 mm, 2 couches d'interface | Le PETG colle fort à ses supports. |
| Bordure | 5 mm, extérieure | 8,6 cm² d'appui en deux zones, pour 50 mm de haut. |
| Températures | buse 240 °C, plateau 75 °C | À ajuster selon la bobine ; `max_temp` est à 250 °C. |
| Ventilation | 40 %, 100 % sur les ponts, coupée sur les 3 premières couches | |
| Vitesses | première couche 20 mm/s, parois extérieures 40, intérieures 60, remplissage 80 | Débit limité à 10 mm³/s. |

Ces réglages sont des valeurs de départ raisonnées, pas des valeurs essayées sur cette pièce. Compter de l'ordre de 50 à 60 g de PETG.

**Supports.** Le butoir n'en demande aucun. Le carénage, lui, en a besoin comme l'original : environ 19 cm² sous le plancher du ventilateur, à 29 mm du plateau, et deux petites zones vers 16 mm. Les deux toits intérieurs (paroi avant du conduit, logement de la soufflante) s'impriment en pont. Ne pas choisir des supports « partout » : ils rempliraient les conduits d'air et ne pourraient plus en sortir. Après tranchage, vérifier dans l'aperçu que le plancher du ventilateur est soutenu et que les conduits sont vides.

**Tenue à la chaleur.** Les bouches d'air passent à environ 4 mm de la pointe de buse, près du bloc de chauffe, et le PETG ramollit vers 80 °C. Il convient pour imprimer du PLA et du PETG, chaussette en silicone en place et ventilateur de tête en marche. Pour de l'ABS, de l'ASA ou une enceinte fermée, imprimer plutôt le carénage en ASA ou en ABS. Le PLA est exclu.

**Plateau en verre.** Le PETG peut arracher des éclats de verre : mettre une couche de séparation (colle en bâton). Le maillage `default` chargé par `START_PRINT` a été mesuré à 55 °C ; voir le [guide général](../README.md) pour un maillage à la température du PETG.

**Après impression.**

1. Retirer les supports et vérifier que l'air passe dans le conduit, du logement de la soufflante aux deux bouches.
2. Présenter les deux ventilateurs dans leurs logements et les deux vis M3 dans les pattes de fixation. Avec une buse de 0,6 mm, les trous sortent un peu serrés : les repasser au foret si besoin.
3. Contrôler que la face avant du butoir est plane et que son dessous est net.

## Montage

1. Imprimante éteinte, débranchée et froide.
2. Retirer les deux vis M3 qui tiennent le carénage sur l'extrudeur et le dégager, sans tirer sur les fils des ventilateurs.
3. Dévisser les deux ventilateurs du carénage d'origine et les revisser sur le nouveau. Leurs vis forment leur filet dans le plastique : serrer modérément.
4. Remonter le carénage avec ses deux vis M3. Garder l'ancien en réserve.
5. Vérifier que les deux ventilateurs tournent librement et qu'aucun fil ne frotte.
6. Vérifier qu'il reste du jeu entre le butoir et la sonde BLTouch, pointe sortie comme rentrée.
7. Moteurs coupés, amener la tête à la main dans les quatre coins : rien ne doit toucher, en particulier à l'avant.

Le conduit d'air de la soufflante et la position de la buse ne changent pas : le Z et le refroidissement des pièces n'ont en principe pas à être recalibrés.

## Installation Klipper

Les fichiers du dossier général ne sont pas modifiés. Sur le portable :

1. Copier [ejector.cfg](klipper/ejector.cfg) dans `~/printer_data/config/`.
2. Ajouter `[include ejector.cfg]` au `printer.cfg` actif, puis redémarrer Klipper.
3. Fusionner [moonraker_job_queue.conf](klipper/moonraker_job_queue.conf) dans `moonraker.conf` si la file d'attente est utilisée.

## Mise en service

À faire plateau vide, la main près de l'interrupteur.

1. `EJECT_PLAN` : affiche la zone, les couloirs et les blocages, sans mouvement.
2. `G28`, puis `EJECT_CONTROLE` : la buse vient au centre à Z = 1.
   - La clé Allen de 2,5 mm doit passer sous la barre sur toute sa largeur. Sinon le butoir est trop bas : régénérer le carénage avec un `--gap` plus grand.
   - Mesurer la distance entre la buse et la face avant de la barre, et la reporter dans `variable_butoir_avant`.
3. `EJECT_ESSAI` : joue toute la trajectoire à 30 mm du plateau. Surveiller la garde à l'avant.
4. `EJECT_ESSAI Z=10`, même contrôle plus bas.
5. Passer `variable_verifie` à `True` dans [ejector.cfg](klipper/ejector.cfg), redémarrer, puis `EJECT_ESSAI Z=1`.
6. Imprimer un cube de 20 mm dans la zone, avec `END_PRINT_EJECT HEIGHT={max_layer_z}` comme G-code de fin (voir [Utilisation](#utilisation)), et rester devant la machine. Avec `END_PRINT`, les moteurs sont coupés et l'éjection est refusée. Si le cube part sans effort à 30 °C, essayer ensuite un seuil plus haut dans `variable_temp_decollement` pour gagner du temps.

## Utilisation

Dans OrcaSlicer, pour les impressions à éjecter :

- Remplacer le G-code de fin `END_PRINT` par `END_PRINT_EJECT HEIGHT={max_layer_z}`.
- Placer les pièces dans la zone éjectable (Y inférieur à 172 avec les réglages par défaut).
- Désactiver la jupe : elle n'est pas attachée à la pièce et elle est trop fine pour être poussée, elle resterait donc sur le verre.
- La bordure part en général avec la pièce, mais elle augmente la surface collée : à éviter si la pièce tient sans elle.
- Activer « Exclure des objets » : la macro reçoit alors l'emprise de chaque pièce et refuse l'éjection si l'une d'elles sort de la zone. Sans cette option, ce contrôle n'a pas lieu.

| Macro | Effet |
|---|---|
| `END_PRINT_EJECT HEIGHT=…` | Fin d'impression : coupe les chauffes, rétracte, puis éjecte. |
| `EJECT_PART` | Attend le refroidissement puis pousse. Options : `HEIGHT`, `TEMP`, `DWELL`, `WAIT=0`, `Z_PUSH`. |
| `EJECT_PLAN` | Affiche le plan et les blocages, sans mouvement. |
| `EJECT_ESSAI Z=…` | Trajectoire à vide, sans attente, à la hauteur demandée. |
| `EJECT_CONTROLE` | Amène la buse au centre à la hauteur de poussée, pour contrôler le butoir. |

## Sécurités intégrées

- **Verrou de mise en service** : tant que `variable_verifie` vaut `False`, aucune poussée à moins de 10 mm du plateau.
- **Axes référencés obligatoires** : la macro ne fait jamais de `G28` complet avec une pièce sur le plateau. `END_PRINT_EJECT` ne coupe les moteurs qu'après l'éjection, pour garder la référence Z.
- **Hauteur et emprise des pièces** contrôlées avant tout mouvement.
- **Détection de pièce collée** : avant et après chaque poussée, la tête revient à 3 mm du fin de course Y. S'il est enfoncé, le moteur a perdu des pas : la macro s'arrête en erreur.
- **File d'attente** : une éjection en erreur termine l'impression en erreur, et Moonraker met alors la file en pause.
- **Recalage** : `G28 X Y` après chaque éjection réussie.

## Limites connues

- **Le plateau vide n'est pas vérifié.** Une éjection sans erreur ne prouve pas que tout est tombé. Laisser `automatic_transition: False` tant qu'une détection (caméra) n'existe pas.
- **La ligne de purge de `START_PRINT` reste sur le verre**, comme toute matière de moins de 3 mm de haut. Il faut la retirer à la main entre deux impressions.
- **Le butoir est rigide.** Une pièce qui se relève de plus de 2 mm en cours d'impression peut l'accrocher.
- **L'effort passe par le carénage imprimé et ses deux vis M3.** Le butoir ne doit pousser que des pièces déjà décollées par le refroidissement. Il n'y a pas de limitation de force : si une pièce reste collée, le moteur Y saute des pas ou le carénage casse.
- **Une pièce plus large que la barre (80 mm) pivote** au lieu de glisser droit. Elle peut demander plusieurs couloirs, ou rester en travers.
- **L'attente est sans limite de durée** : si le plateau ne redescend pas sous le seuil (pièce chaude en été), elle ne se termine pas. Relever alors le seuil avec `TEMP=`.
- Rien ne reçoit les pièces à l'avant : prévoir un bac.

## Régénérer les fichiers

Le butoir dépend des cotes relevées. Pour les changer :

```
uv run cad/carenage_butoir.py --screw-to-tip 26 --gap 2 --front-clearance 10
uv run cad/vue_carenage.py
```

`uv run cad/carenage_butoir.py --help` liste tous les paramètres. Le script repère les vis du ventilateur, le chanfrein et le conduit sur le STL d'origine, puis refuse d'écrire le fichier si l'un de ces contrôles échoue :

- le carénage d'origine est intact, sans ouverture bouchée ni créée ;
- les sections du conduit d'air sont inchangées ;
- le butoir n'ajoute aucun surplomb de plus de 50° ;
- il reste au moins 3 mm de garde à l'avant.

La barre peut déborder de 47 mm au plus de chaque côté de la buse. Après un changement de largeur ou d'avancée, reporter les valeurs affichées par le script dans `variable_butoir_gauche`, `variable_butoir_droite` et `variable_butoir_avant`.

## Variante vissée

La première version du butoir est une plaque de 11 g vissée sur les quatre vis du ventilateur avant, par-dessus le carénage d'origine. Elle évite de démonter le carénage, mais elle a été dessinée sans le modèle Micro Swiss et son ajustement sur le carénage réel n'est pas vérifié. Ne pas la monter avec le carénage à butoir.

- Pièce : [stl/butoir_tete.stl](stl/butoir_tete.stl), à imprimer à plat, sans support. Source : [cad/butoir_tete.py](cad/butoir_tete.py).
- Vue : [plans/butoir_monte.png](plans/butoir_monte.png), générée par [cad/vue_montage.py](cad/vue_montage.py) avec une tête simplifiée.
- Réglages à mettre dans [ejector.cfg](klipper/ejector.cfg) : `butoir_avant` 41, `butoir_gauche` 52, `butoir_droite` 40.
- Les vis du ventilateur mordent 1,2 mm de moins qu'à l'origine : prévoir des vis plus longues de 2 mm si elles ne serrent plus franchement.
