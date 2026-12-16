# Format des modèles (`anatomo-models/1`)

Chaque modèle publié est un trio de fichiers : un `.glb` (glTF 2.0 binaire), un manifeste `.json` du même
nom et ses repères anatomiques `.landmarks.json`.

| Fichier | Contenu |
|---|---|
| `upper_limb.glb` / `.json` | Membre supérieur droit et ceinture scapulaire (MVP) : os, muscles, artères, veines, nerfs, ligaments et capsules |
| `full_body.glb` / `.json` | Corps entier (contexte), tous systèmes, dont les nerfs et les ligaments des quatre membres, les sinus de la dure-mère et des nerfs du tronc |
| `<modèle>.landmarks.json` | Repères anatomiques : osseux, attaches musculaires, pouls, repères cliniques |

## Repère

Mètres, repère glTF : **+Y vers le haut**, **+Z vers l'avant** (face antérieure du sujet),
**+X vers la gauche du sujet**. Le membre supérieur droit est donc du côté des X négatifs.
Les deux modèles partagent le même repère : ils se superposent sans recalage, et les repères
osseux sont dans ce repère.

## Le glb : un maillage par système

Un nœud, un maillage et une seule primitive (triangles indexés, index `uint32`) par système
anatomique. L'ordre des nœuds suit l'ordre d'affichage : `os`, `muscles`, `arteres`, `veines`,
`nerfs`, `organes`, `ligaments` (1.11.0), `peau` (les systèmes vides sont omis). Le nom du nœud est la clé du système.
Depuis la 1.7.0, les nœuds des articulations du squelette suivent les nœuds des systèmes (sans maillage, voir
[Squelette articulé et mouvements](#squelette-articulé-et-mouvements-rig-optionnel)) : un lecteur cherche les
systèmes par leur nom, pas par leur rang.

### Systèmes

| Clé | Contenu |
|---|---|
| `os` | Os, cartilages costaux (partie des côtes dans la TA) et dents (tissu dur, montré avec le crâne dans les atlas) |
| `muscles` | Muscles squelettiques et leurs parties tendineuses : tendons, aponévroses, raphés (ligne blanche, raphé pharyngien), rétinaculums, anneau tendineux commun, tractus iliotibial |
| `arteres` | Artères |
| `veines` | Veines, sinus de la dure-mère (Z-Anatomy, `full_body`) |
| `nerfs` | Nerfs et ganglions (BodyParts3D n'a que des nerfs crâniens et orbitaires ; nerfs des membres : Open3DModel, membre supérieur dans `upper_limb`, membres supérieurs et inférieurs des deux côtés dans `full_body` ; dans `full_body`, nerfs du tronc de Z-Anatomy) |
| `organes` | Tout le reste : viscères, encéphale, cœur (y compris ses muscles papillaires), cartilages hors côtes (larynx, nez), disques intervertébraux, ligaments et membranes qui ne sont pas des articulations des membres (larynx, œil) |
| `ligaments` | (1.11.0) Articulations des membres, de leurs ceintures et du bassin : ligaments, ménisques, capsules articulaires, labrums, disques articulaires, membrane obturatrice, rétinaculums patellaires (Open3DModel), membranes interosseuses de l'avant-bras et de la jambe et ligament plantaire long (BodyParts3D). Le ligament inguinal, partie de l'aponévrose de l'oblique externe, reste en `muscles` comme la ligne blanche |
| `peau` | Peau et phanères (cheveux, sourcils, poils pubiens) |

Le système vient du classement BodyParts3D/FMA (arbre is-a, noms anglais en secours). Les structures que ce
classement range mal sont corrigées par FMA ID dans `pipeline/anatomo_models/overrides.py`, avec la raison de
chaque correction ; le build applique cette table avant d'écrire les maillages, et échoue si une entrée ne
correspond plus à aucune structure.

Attributs de sommet :

| Attribut glTF | Nom three.js | Type | Sens |
|---|---|---|---|
| `POSITION` | `position` | `vec3` float | Position (m) |
| `NORMAL` | `normal` | `vec3` float | Normale lissée, par structure |
| `_STRUCTURE` | `_structure` | `float` | Indice de la structure dans le manifeste (entier exact) |
| `_FIBER` | `_fiber` | `vec3` byte normalisé | Direction des fibres musculaires (unitaire, tangente à la surface lissée, sans sens) ; `muscles` seulement, optionnel |
| `_TENDON` | `_tendon` | `float` (ubyte normalisé) | Masque tendon : 0 = charnu, 1 = tendon ; `muscles` seulement, optionnel |
| `_BULGE` | `_bulge` | `vec3` byte normalisé | Déplacement du sommet à contraction pleine, en unités de `rig.bulge.scale` mètres (1.9.0) ; nul pour les muscles qui ne travaillent dans aucun mouvement ; `muscles` seulement, optionnel |
| `_AO` | `_ao` | `float` (ubyte normalisé) | Ouverture ambiante (1.10.0) : 1 = dégagé, 0 = enfoui ; `os`, `muscles`, `organes`, optionnel |
| `JOINTS_0` | `skinIndex` | `vec4` ubyte | `os` : l'articulation qui porte le sommet, puis 0, 0, 0 ; autres systèmes (1.8.0) : jusqu'à 4 articulations ; optionnel |
| `WEIGHTS_0` | `skinWeight` | `vec4` ubyte normalisé | `os` : toujours 1, 0, 0, 0 (os rigides) ; autres systèmes : poids de somme 1, le plus lourd d'abord ; optionnel |

### Fibres et tendons (`_FIBER`, `_TENDON`, optionnels)

Le maillage `muscles` peut porter deux attributs de plus, pour dessiner des fibres et des tendons procéduraux
sans texture ni UV (stries dans le sens de `_FIBER`, éclaircissement nacré là où `_TENDON` est élevé). Ils sont
optionnels et ajoutés sans changer le format : un lecteur qui les ignore lit le fichier comme avant, et l'app
doit rendre normalement un modèle qui ne les a pas (versions antérieures).

- `_FIBER` : accessor `VEC3`, `BYTE` normalisé (`normalized: true`, composante / 127), dans son propre
  bufferView avec `byteStride` 4 (un octet de bourrage par sommet). Vecteur unitaire à la quantification près ;
  son signe n'a pas de sens (une fibre n'a pas d'orientation).
- `_TENDON` : accessor `SCALAR`, `UNSIGNED_BYTE` normalisé (valeur / 255), bufferView avec `byteStride` 4.

Coût : 8 octets par sommet du maillage `muscles` (+1,7 Mo pour `upper_limb`, +2,7 Mo pour `full_body`).

Les deux sont calculés géométriquement par le pipeline (`pipeline/anatomo_models/fibers.py`), sur le maillage
publié de chaque structure :

- **direction** : champ qui court sur la surface de l'origine du muscle à son insertion. Les extrémités sont les
  repères `origine` et `insertion` du muscle quand il a les deux (les sommets autour d'eux, et ceux qui touchent un
  os près d'eux : une attache est une surface, pas un point), sinon les deux bouts de la structure le long de son
  axe principal (ACP), le plus étroit jouant l'insertion. Depuis chaque extrémité, une diffusion de chaleur sur la
  surface (Laplacien cotangent, méthode de la chaleur) donne la direction des géodésiques qui en partent ; la fibre
  suit leur différence, pondérée vers l'insertion. Le champ suit les muscles courbes et converge vers l'insertion
  des muscles en éventail (grand pectoral, deltoïde, grand dorsal). Il est moyenné sur environ 1 cm et tangent à
  la surface lissée (à quelques degrés près de `NORMAL`, qui suit le relief sculpté des maillages) ;
- **tendon** : parties de la structure nettement plus fines que son corps (épaisseur locale, mesurée là où la
  normale rentrante franchit l'axe médian) et de moins de 5 mm environ, dans les structures de plus de 5 à 9 cm
  (les petits muscles de la face, du cou profond ou du pied restent charnus). Les structures entièrement
  tendineuses (tendons, aponévroses, raphés, rétinaculums, ligne blanche, tractus iliotibial, ligament inguinal,
  anneau tendineux commun) valent 1 partout.

BodyParts3D ne sépare presque jamais le tendon du corps charnu : le masque est une estimation, à ne pas
présenter comme une limite anatomique.

Dans un maillage de système, les structures sont posées les unes après les autres (triées par
identifiant) : chacune occupe une plage **contiguë** de sommets et de triangles, et aucun sommet
n'est partagé entre deux structures. Chaque matériau porte une couleur indicative par système ;
l'app est censée appliquer ses propres matériaux.

`asset.copyright` contient l'attribution des sources avec l'URI de leurs licences ; `asset.extras`
contient `format`, `model`, `version` et `license` (`{id, url}`), la licence du modèle. Le glb ne
contient ni image, ni texture, ni coordonnées de texture.

### Ombres de contact (`_AO`, optionnel, 1.10.0)

Les maillages `os`, `muscles` et `organes` portent l'occlusion ambiante de chaque sommet, précalculée par le
pipeline (`pipeline/anatomo_models/occlusion.py`) pour que l'app assombrisse les creux (sillons de l'encéphale,
base du cœur, gouttières entre les ventres musculaires) sans calcul d'ombre à l'exécution.

- Accessor `SCALAR`, `UNSIGNED_BYTE` normalisé (valeur / 255), bufferView avec `byteStride` 4. 1 = aucun obstacle
  à moins de la portée, 0 = enfoui. Coût : 4 octets par sommet de ces trois systèmes.
- Calcul : 32 rayons par sommet sur l'hémisphère de la normale (pondération en cosinus, spirale d'or tournée d'un
  angle aléatoire à graine fixe : le résultat est déterministe). Un rayon qui touche la surface à la distance d
  bloque `1 − d / portée` de sa part (portée : 2,5 cm pour les organes, 2 cm pour les os et les muscles), pour un
  ombrage local.
- Occultants : tout le système pour `organes` (les organes se montrent surtout ensemble, et leurs maillages
  grossiers n'ont guère d'autre relief ; limite : un organe isolé garde l'ombre de ses voisins masqués, par
  exemple le poumon contre le cœur) ; chaque structure seule pour `os`
  et `muscles`, car l'app montre un muscle profond sans ceux qui le couvrent : une ombre portée par un voisin
  masqué ferait une tache.
- Les vaisseaux, les nerfs et la peau n'en ont pas (tubes fins, enveloppe).
- Usage conseillé : multiplier la couleur diffuse par `mix(1 − force, 1, _ao)`. L'occlusion ne suit pas les
  mouvements (calculée au repos) ; un lecteur qui l'ignore rend le modèle comme avant.

### Squelette articulé et mouvements (`rig`, optionnel)

Depuis la 1.7.0, le maillage `os` est un maillage à peau glTF (*skin*) : le squelette peut prendre des positions et
jouer des mouvements (flexion du coude, abduction des épaules, marche…). Les attributs, nœuds et animations sont
ajoutés sans changer les autres : les positions de `os` restent celles du repos (position anatomique), et l'app
doit rendre normalement un modèle qui n'a pas de `rig`. Mais un lecteur glTF générique **voit la peau** : avec
three.js (`GLTFLoader`), `os` devient un `SkinnedMesh` lié aux nœuds d'articulation, ce qui demande :

- de copier la scène avec `SkeletonUtils.clone` (`three/examples/jsm/utils/SkeletonUtils.js`) et non
  `Object3D.clone(true)` : ce dernier garde le squelette de l'original, et un mouvement joué sur la copie
  déplace les os jusqu'à près d'un mètre de leur place (ou ne les déplace pas du tout) ;
- pendant un mouvement, `frustumCulled = false` sur le maillage `os` (ou recalculer sa sphère englobante avec
  `computeBoundingSphere()`, qui tient compte de la pose) : la sphère d'origine est celle du repos, et un os levé
  peut en sortir et disparaître au bord de l'écran ;
- de ne pas supposer que `os` est un `Mesh` simple (le lancer de rayon de three.js sur un `SkinnedMesh` teste la
  pose courante).

Depuis la 1.8.0, les autres maillages (muscles, artères, veines, nerfs, organes, peau ; ligaments depuis la 1.11.0) partagent la même peau
(`skin: 0`) : tout le corps suit les mouvements. Les mêmes précautions valent pour chacun d'eux (`rig.skinned`
les liste).

- **Os rigides.** Chaque structure du maillage `os` est liée tout entière à une seule articulation (`JOINTS_0` =
  l'articulation, `WEIGHTS_0` = 1) : un os ne se déforme jamais. Les dents suivent le crâne ou la mandibule, la
  patella a sa propre articulation (elle suit le genou sur la trochlée puis les condyles, voir plus bas), le carpe, le
  métacarpe et les doigts suivent le poignet, le tarse, le métatarse et les orteils la cheville, les côtes, le
  sternum, les cartilages costaux et les vertèbres thoraciques forment un seul bloc (`thorax`). Le rattachement se
  fait par le nom anglais de la structure (`pipeline/anatomo_models/rig.py`, `MIDLINE_RULES` et `SIDE_RULES`) ; le
  build échoue si un os n'est rattaché à rien.
- **Articulations.** Un nœud glTF par articulation, nommé en ASCII sans point (`coude-d`, `hanche-g`,
  `lombaire-3`, `tete` ; les noms de nœuds avec `.` ou `:` ne sont pas adressables par les animations de
  three.js). Ils suivent les nœuds des systèmes et forment un seul arbre, de racine `squelette`, ajoutée à la scène :

  `squelette` → `bassin` → `lombaire-5` … `lombaire-1` → `thorax` → `cervicale-7` … `cervicale-2` → `atlas` →
  `tete` → `mandibule` ; `thorax` → `ceinture-d|g` → `epaule` → `coude` (ulna) → `avant-bras` (radius) →
  `poignet` ; `bassin` → `hanche` (fémur) → `genou` (tibia, fibula) → `cheville`, et `hanche` → `patella`.

  Un modèle n'a que les articulations de ses os (`upper_limb` : `squelette`, `ceinture-d`, `epaule-d`, `coude-d`,
  `avant-bras-d`, `poignet-d`) ; une articulation absente confie ses enfants à son parent.
- **Centres de rotation**, calculés sur la géométrie publiée et les repères osseux : centre de la sphère ajustée à la
  tête humérale et à la tête fémorale (moindres carrés, sur les sommets à moins de 2,4 et 3 cm des repères
  `humerus.tete` et `femur.tete`) ; centre de la sphère du capitulum (coude) ; tête radiale (pronation, autour de
  l'axe tête radiale → tête ulnaire) ; centre du lunatum (poignet) ; milieu des épicondyles fémoraux (genou) ;
  milieu des pointes des malléoles (cheville) ; milieu des processus condylaires (mandibule) ; extrémité sternale
  de la clavicule (ceinture) ; centre du plateau inférieur du corps vertébral, 3 mm sous lui (vertèbres) ; dent de
  l'axis (atlas, rotation de la tête). Les axes viennent des os quand l'anatomie en donne un (épicondyles huméraux,
  processus styloïdes, malléoles, tête radiale → tête ulnaire), inclinés au plus de 12° (20° pour la pronation) par
  rapport à l'axe du repère du même mouvement, sinon des axes du repère. Ce sont des approximations géométriques,
  à faire valider comme les repères.
- **Repos.** La rotation de repos de chaque articulation est l'identité et sa translation est l'écart entre son
  centre et celui de son parent : les axes locaux sont ceux du repère du modèle en position anatomique. Les
  `inverseBindMatrices` sont des translations de `-centre`. Le nœud `os` porte `skin: 0` (`skeleton` = la racine),
  comme, depuis la 1.8.0, les nœuds des autres systèmes.
- **Parties molles (1.8.0)** : chaque sommet des muscles, vaisseaux, nerfs, organes et ligaments suit les articulations des os
  les plus proches de lui, avec un poids en (distance à l'os le plus proche / distance aux os de l'articulation)⁴,
  4 articulations au plus : un sommet collé à un os le suit seul, un sommet entre deux os (autour d'une
  articulation) se partage entre eux et s'étire avec le mouvement. Une structure ne suit que les articulations
  proches, dans l'arbre, de la sienne (celle dont les os sont les plus proches de la majorité de ses sommets ; deux
  liens au plus, un lien entre deux articulations du rachis comptant pour 0,2, jamais une articulation du côté
  opposé), ou les plus proches d'au moins 10 % de ses sommets : un muscle de l'avant-bras ne suit pas l'os coxal
  qu'il frôle, mais les muscles de l'abdomen suivent le thorax et le bassin. Un sommet suit toujours un os à moins
  de 1,5 cm de lui : l'extrémité de la veine céphalique suit le poignet, comme les veines de la main qu'elle
  rejoint (au-delà, un tel os s'efface vite, continûment). La peau, d'une seule structure pour tout le corps, prend les poids du muscle le plus proche de chacun de
  ses sommets. Sans le thorax (`upper_limb`), les structures dont au moins un quart des sommets sont à plus de 4 cm
  de tout os (muscles du tronc : grand dorsal, grand pectoral, trapèze…) suivent aussi la racine, immobile, comme
  si les os manquants étaient à 4 cm : leur partie sur le tronc reste en place et elles s'étirent jusqu'au bras.
  Les poids varient continûment avec les distances aux os, sans lissage, si bien que deux structures qui se touchent
  (un vaisseau et sa branche) ont les mêmes poids à leur jonction et ne s'écartent pas. Ceux de la peau, pris au
  muscle le plus proche, sont lissés sur son maillage (3 passes de moyenne entre voisins) pour éviter une couture
  là où ce muscle change. C'est un *skinning* linéaire sans muscles
  qui se contractent : un pli d'articulation s'aplatit, un muscle qui croise l'articulation s'étire ou se
  comprime, sans glisser sur l'os.
- **Mouvements** : une animation glTF par mouvement, nommée par sa clé ; rotations des articulations
  (quaternions, `LINEAR`, 24 images par seconde) et, pour la marche, translation verticale de la racine (le point
  le plus bas des deux pieds, sur tous leurs sommets, reste au niveau du sol de la position de repos ; cette
  piste a 4 fois plus d'images que les autres, parce que le point le plus bas glisse le long de la plante).
- **Patella** : quand le genou fléchit, elle tourne autour de l'axe du genou d'un angle choisi pour garder la
  longueur du ligament patellaire (repères `tibia.tuberosite` → `patella.apex`), puis glisse vers l'axe jusqu'à
  retrouver l'écart de repos avec le fémur (au moins 1,5 mm) ; table de 0 à 140° par pas de 1,25°, interpolée.
  Elle a donc une rotation et une translation par mouvement qui plie le genou. Le build échoue si elle s'écarte du
  fémur de plus d'1 mm au-delà de l'écart de repos, et rapporte l'écart maximal sur les images des animations.
- **Flexion de l'épaule** : l'angle est celui du bras dans le plan sagittal (150° : environ 120° à la
  gléno-humérale et 30° d'élévation de la ceinture) ; l'épaule annule la rotation de la ceinture à chaque image,
  pour que le bras monte droit devant lui pendant que la ceinture soulève l'épaule. Chaque mouvement **part de la position anatomique et y revient** (première et dernière
  images exactement au repos). Les angles sont des courbes simples écrites dans `rig.py` (montée, tenue, retour ;
  cycle de marche approché des courbes de manuel de la hanche, du genou et de la cheville), pas des mesures ni des
  animations reprises d'ailleurs.

| Clé | Nom | Articulations | `full_body` | `upper_limb` |
|---|---|---|---|---|
| `flexion-coude` | Flexion du coude (droit, 135°) | `coude-d` | ✓ | ✓ |
| `pronation-supination` | Pronation et supination (coude fléchi à 90°, de la supination du repos à la pronation complète, 160°, et retour) | `coude-d`, `avant-bras-d` | ✓ | ✓ |
| `flexion-extension-poignet` | Flexion et extension du poignet (70° / 60°) | `poignet-d` | ✓ | ✓ |
| `abduction-epaule` | Abduction des épaules (gléno-humérale 120° + ceinture 30°) ; « de l'épaule » dans `upper_limb` | `epaule-*`, `ceinture-*` | ✓ | ✓ (droite) |
| `flexion-epaule` | Flexion de l'épaule (150° : gléno-humérale ~120° + ceinture 30°) | `epaule-d`, `ceinture-d` | ✓ | ✓ |
| `flexion-hanche` | Flexion de la hanche, genou fléchi (110°) | `hanche-d`, `genou-d`, `patella-d` | ✓ | |
| `abduction-hanche` | Abduction de la hanche (40°) | `hanche-d` | ✓ | |
| `flexion-genou` | Flexion du genou (125°) | `genou-d`, `patella-d` | ✓ | |
| `flexion-cheville` | Flexion dorsale (20°) et plantaire (45°) | `cheville-d` | ✓ | |
| `flexion-extension-tronc` | Flexion (50°) et extension (25°) du tronc, réparties sur L1–L5 | `lombaire-*` | ✓ | |
| `inclinaison-tronc` | Inclinaison latérale du tronc (30° de chaque côté) | `lombaire-*` | ✓ | |
| `flexion-extension-tete` | Flexion et extension de la tête (C2–C7 et atlanto-occipitale) | `cervicale-*`, `tete` | ✓ | |
| `rotation-tete` | Rotation de la tête (atlanto-axoïdienne 40° + C2–C7 30°) | `atlas`, `cervicale-*` | ✓ | |
| `ouverture-bouche` | Ouverture de la bouche (25°) | `mandibule` | ✓ | |
| `marche` | Marche simplifiée, sur place (3 cycles) | hanches, genoux, patellas, chevilles, épaules, coudes, `squelette` | ✓ | |

Les mouvements d'un côté sont joués à droite. Jusqu'à la 1.7.0, les autres systèmes n'avaient pas de peau et ne
suivaient pas les os ; depuis la 1.8.0, ils les suivent (`rig.skinned`).

#### Muscles qui travaillent (1.9.0)

Pendant un mouvement, ses muscles moteurs se contractent : ils gonflent, et leurs antagonistes, étirés, s'amincissent
un peu. Chaque mouvement de `rig.movements` porte `muscles`, une liste de courbes de contraction échantillonnées
régulièrement de 0 à `duration` (une valeur par image d'animation, 24 par seconde), chacune pour un groupe de
structures du système `muscles` :

- **+1** : le muscle raccourci au maximum (le mouvement qu'il produit à son amplitude pleine) ;
- **0** : au repos, au début et à la fin de chaque mouvement ;
- **−0,4** au plus : le muscle étiré par le mouvement opposé, un peu plus mince.

Les courbes suivent les angles des articulations du mouvement, à travers un tableau des muscles moteurs de chaque
degré de liberté (`pipeline/anatomo_models/contraction.py`, tableau de manuel, pas une mesure d'activité ; un muscle
qui ne fait que stabiliser est laissé de côté). Un muscle produit au plus une contraction par instant : la plus forte
de ses actions ; il n'est étiré que s'il ne produit rien.

La forme contractée est l'attribut `_BULGE` du maillage `muscles` : à ajouter à la position **avant** la peau,
multiplié par la contraction (`position + _BULGE × rig.bulge.scale × contraction`). Le ventre du muscle gonfle le long
des normales, au plus au milieu de la longueur de ses fibres (chaque face s'écarte de 60 % de la demi-épaisseur mesurée en ce sommet, accentué pour se lire sur un téléphone ; une nappe mince comme les obliques gonfle de quelques dixièmes de millimètre, pas de sa courbure), pas du tout aux extrémités ni
sur les tendons (`_TENDON`) : le muscle garde ses attaches. Un lecteur qui ignore `_BULGE` voit les muscles suivre les
os sans gonfler, comme en 1.8.0. Coût : 4 octets par sommet du maillage `muscles` : `full_body` 67,7 → 69,0 Mo,
`upper_limb` 23,0 → 23,8 Mo.

Coût : 8 octets par sommet (`JOINTS_0` + `WEIGHTS_0`) de chaque maillage à peau, plus les animations : +0,31 Mo pour
`upper_limb` (6 articulations, 5 mouvements), +0,67 Mo pour `full_body` (35 articulations, 15 mouvements), soit
1 à 1,5 % du fichier en 1.7.0 (os seuls). Les parties molles ajoutent 8 octets par sommet en 1.8.0 : +8,2 Mo pour
`full_body` (59,5 → 67,7 Mo, environ un million de sommets), +2,6 Mo pour `upper_limb` (20,4 → 23,0 Mo).

## Licence de chaque modèle

| Modèle | `license.id` | Sources |
|---|---|---|
| `upper_limb` | `CC-BY-SA-4.0` | BodyParts3D (CC BY-SA 2.1 JP, adaptable sous une version ultérieure) et Open3DModel membre supérieur (CC BY-SA 4.0) pour les nerfs et les ligaments |
| `full_body` | `CC-BY-SA-4.0` | BodyParts3D, Open3DModel membres supérieur et inférieur (CC BY-SA 4.0) pour les nerfs et les ligaments des membres et Z-Anatomy (CC BY-SA 4.0) pour les sinus de la dure-mère et des nerfs du tronc (jusqu'à la 1.4.1 : `CC-BY-SA-2.1-JP`, BodyParts3D seul) |

L'app lit la licence et l'attribution dans le manifeste du modèle affiché (`license`, `attribution`),
sans les supposer identiques d'un modèle à l'autre.

## Le manifeste

```jsonc
{
  "format": "anatomo-models/1",
  "model": "upper_limb",
  "version": "1.0.0",
  "glb": "upper_limb.glb",
  "frame": {"units": "m", "up": "+Y", "anterior": "+Z", "subject_left": "+X"},
  "license": {"id": "CC-BY-SA-4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"},
  "attribution": "BodyParts3D, © The Database Center for Life Science, … Nerves and joints: \"Open3DModel - Upper limb …",
  "sources": [{"name": "BodyParts3D 4.0", "url": "…", "license": "CC-BY-SA-2.1-JP"}, …,
              {"name": "Open3DModel, upper limb (AnatomyTOOL), geometry only", "url": "…", "license": "CC-BY-SA-4.0"}],
  "systems": [
    {"key": "os", "node": "os", "vertices": 61234, "triangles": 120345, "structures": 32}
  ],
  "structures": [
    {
      "index": 0,                 // valeur de _STRUCTURE, unique dans le fichier
      "id": "FMA23130",           // FMA ID : clé stable entre versions, fiches, quiz, repères
      "en": "right humerus",      // nom FMA anglais (BodyParts3D)
      "fr": "Humérus",            // nom français, ou null si pas encore traduit
      "system": "os",
      "vertices": [0, 4210],      // [premier sommet, nombre] dans le maillage du système
      "triangles": [0, 8400],     // [premier triangle, nombre] dans le maillage du système
      "bbox": [[-0.21, 0.98, -0.05], [-0.15, 1.31, 0.02]],
      "source": "bodyparts3d-3.0"   // ou "bodyparts3d-4.0", "open3dmodel" (nerfs et ligaments des membres)
    }
  ],
  "rig": {                        // optionnel (1.7.0) : squelette articulé, voir plus haut
    "node": "os",
    "skinned": ["os", "muscles", "arteres", "veines", "nerfs", "organes", "ligaments", "peau"],  // 1.8.0 : nœuds à peau, os d'abord
    "joints": [                   // dans l'ordre des joints de la peau glTF, parents d'abord ; racine en premier
      {"name": "squelette", "fr": "Squelette", "parent": null, "pivot": [0, 0, 0], "structures": []},
      {"name": "coude-d", "fr": "Coude droit", "parent": "epaule-d", "pivot": [-0.232, 1.046, 0.07],
       "structures": ["FMA23467"]}   // os liés à l'articulation : chaque os du maillage `os` une fois
    ],
    "movements": [                // dans l'ordre des animations du glb, `key` = nom de l'animation
      {"key": "flexion-coude", "fr": "Flexion du coude", "side": "right", "plane": "sagittal", "duration": 4.0,
       "joints": ["coude-d"],
       "muscles": [                // 1.9.0 : courbes de contraction, 24 valeurs par seconde, voir plus haut
         {"structures": ["FMA37670", "FMA37689"], "values": [0, 0.01, 0.02, "…", 0]}
       ]}
    ],
    "bulge": {"node": "muscles", "scale": 0.0087}  // 1.9.0 : `_BULGE` × scale = mètres (de l'ordre du centimètre)
  }
}
```

Dans `rig.movements`, `side` vaut `right` pour un mouvement d'un seul côté (joué à droite), `null` sinon ; `plane`
(`sagittal`, `frontal`, `transverse`) est le plan où le mouvement se voit le mieux ; `duration` est en secondes ;
`joints` liste les nœuds animés.

`source` vaut `bodyparts3d-4.0` ou `bodyparts3d-3.0` (os et muscles du membre supérieur, muscles absents de la
4.0 dans `full_body` : face, mastication, paroi abdominale, grand dorsal…), `open3dmodel` (nerfs et ligaments des membres) ou
`z-anatomy` (sinus de la dure-mère, veines ophtalmiques et nerfs du tronc de `full_body`). Une
structure dont la géométrie vient de deux sources joint les deux par `+` : `bodyparts3d-4.0+z-anatomy` (veines
jugulaires internes : 4 cm de BodyParts3D prolongés jusqu'au foramen jugulaire par Z-Anatomy) et
`open3dmodel+z-anatomy` (troncs sympathiques : parties lombaire et sacrale de l'Open3DModel, cervicale et thoracique
de Z-Anatomy). Un lecteur qui teste la source doit donc chercher un des noms dans la valeur, pas l'égalité.

`index` est propre à un fichier et peut changer d'une version à l'autre : l'app ne doit stocker
que `id` (FMA ID). Dans `full_body`, quelques structures sans concept FMA gardent l'identifiant
de leur fichier élément BodyParts3D (`FJ…`).

Les nerfs Open3DModel portent aussi un FMA ID, choisi à la main. Un objet source qui regroupe plusieurs
nerfs (divisions du plexus brachial, nerfs digitaux, nerfs cluniaux…) est rattaché au concept FMA d'ensemble
ou générique, qui n'a pas de côté dans la FMA :

- dans `upper_limb`, son nom anglais est celui de la FMA, sans côté (`set of anterior divisions of brachial
  plexus`, `proper palmar digital branch of median nerve`…) : le côté est celui du modèle (droit) ;
- dans `full_body`, qui a les deux côtés, le nom anglais porte le côté (`set of anterior divisions of right
  brachial plexus`, `… of left brachial plexus`), comme tous les autres nerfs. Le côté droit garde le FMA ID du
  concept générique (le même que dans `upper_limb`) ; le côté gauche prend ce FMA ID suivi de **`-L`**
  (`FMA77549-L`), seul cas d'identifiant qui n'est ni un FMA ID ni un fichier `FJ…`. Les ensembles de Z-Anatomy
  suivent la même règle : `FMA75467` / `FMA75467-L` (nerfs intercostaux droits / gauches), `FMA75599` /
  `FMA75599-L` (rameaux communicants des troncs sympathiques). Une structure gauche
  se relie à son homologue droite par le nom anglais (`left` → `right`), comme les autres structures paires.

Les ligaments, ménisques et capsules Open3DModel (1.11.0, système `ligaments`) suivent la même règle, avec une
différence : leurs concepts génériques (ensembles de ligaments de la main et du pied, capsules des articulations
des doigts, ligaments du carpe que la FMA ne nomme qu'en générique) ont le côté dans le nom anglais **dans les deux
modèles** (`set of dorsal carpometacarpal ligaments of right hand`), et `FMA…-L` à gauche dans `full_body`. Quelques
concepts récents de la FMA ont un identifiant à zéro initial (`FMA0323794`, complexe fibrocartilagineux
triangulaire ; `FMA0323747`, ligament scapho-lunaire). Les structures médianes (symphyse pubienne, disque
interpubien, ligament interclaviculaire) n'ont pas de côté.

## Repères anatomiques

```jsonc
{
  "format": "anatomo-models/1", "model": "full_body", "version": "1.1.0", "frame": { … },
  "license": { … }, "attribution": "…",
  "landmarks": [
    {"id": "humerus.tete", "structure": "FMA23130", "side": "right", "fr": "Tête de l'humérus",
     "kind": "articulaire", "position": [-0.17, 1.30, -0.01]},
    {"id": "biceps-brachial-long.origine", "structure": "FMA37686", "side": "right",
     "fr": "Tubercule supraglénoïdal", "kind": "origine", "position": [ … ]},
    {"id": "manubrium.incisure-jugulaire", "structure": "FMA7486", "side": null, … }
  ]
}
```

- `id` (`<structure>.<repère>`, ASCII) est stable d'une version à l'autre et **ne porte pas le côté** : les fiches
  et les quiz s'y réfèrent. Un repère d'une structure paire existe une fois par côté : la clé unique d'un repère
  dans un fichier est le couple (`id`, `side`).
- `structure` est le FMA ID de la structure qui porte le repère (celle du côté du repère).
- `side` vaut `right`, `left`, ou `null` pour un repère médian (incisure jugulaire, processus épineux…). Une
  structure médiane peut porter des repères pairs (processus transverses, incisures claviculaires du manubrium) :
  `side` est alors renseigné et le côté droit est en X négatif.
- `kind` :

  | `kind` | Porté par | Sens |
  |---|---|---|
  | `saillie` | os (ou cartilage du larynx) | Processus, tubercule, épine, épicondyle… |
  | `articulaire` | os | Surface articulaire (tête, condyle, cavité) |
  | `depression` | os | Fosse, sillon, incisure |
  | `repere` | os | Autre repère (col, bord, repère de niveau ou de nerf) |
  | `origine` | muscle | Attache d'origine ; `fr` nomme le site osseux |
  | `insertion` | muscle | Attache terminale ; `fr` nomme le site osseux |
  | `pouls` | artère | Point de prise du pouls |
  | `clinique` | vaisseau, organe | Voie d'abord, ponction, point clinique (McBurney…) |

- `position` est sur la surface publiée de la structure, décalée de 1,5 mm vers l'extérieur, dans le repère du
  modèle.

Les positions sont **calculées géométriquement**, pas placées par un anatomiste : point extrême dans une direction
anatomique, fond d'une fosse, centre d'une surface, partie d'un muscle au contact de son os, point d'une artère le
plus proche d'un os ou d'un autre repère. Les règles, structure par structure, sont dans
`pipeline/anatomo_models/landmark_catalog.py` ; elles tournent sur les maillages pleine résolution, puis le point est
ramené sur la surface publiée. Toutes les positions restent à faire valider. Une attache dont le muscle n'atteint
pas l'os dans le modèle est omise, sauf pour un chef qui rejoint le tendon commun porté par un autre chef (chef court
du biceps brachial, chef ulnaire du fléchisseur ulnaire du carpe, depuis la 1.10.1) : le repère est alors placé à
l'extrémité du chef, à quelques centimètres de l'os, et `fr` le dit (« Tendon commun, vers la tubérosité radiale »). Si l'os manque au modèle (pas de
côtes ni de sternum dans `upper_limb`), le repère est placé à l'extrémité correspondante du muscle.

Les repères liés aux nerfs sont portés par les os (sillon du nerf ulnaire, col de la fibula) : BodyParts3D n'a pas
les nerfs périphériques, et les nerfs Open3DModel n'ont pas encore de repères.

Jusqu'à la v1.0.0, seul `upper_limb` avait des repères (12, sur l'humérus) et ils n'avaient pas de `side`.

## Utilisation côté app (three.js)

- **Sélection** : `raycaster.intersectObject(systemMesh)` donne `hit.face.a` ; la structure est
  `geometry.attributes._structure.getX(hit.face.a)`, à relier au manifeste par `index`.
  Alternative sans attribut : recherche dichotomique de `hit.faceIndex` dans les plages `triangles`.
- **Surbrillance, masquage, couleur par structure** : une `DataTexture` (une texel par structure)
  lue dans le shader via `_structure` ; un changement d'état = une écriture dans la texture,
  sans reconstruire la géométrie.
- **Transparence (fantôme)** : dessiner le maillage du système deux fois, une passe opaque qui
  écarte (`discard`) les structures fantômes, puis une passe transparente qui ne garde qu'elles.
- **Masquer beaucoup de structures** : `geometry.setDrawRange` ou des groupes construits à partir
  des plages `triangles`, puisque les structures sont contiguës.
- **Cadrage sur une structure** : `bbox`.
- **Squelette articulé** : avec `GLTFLoader`, le nœud `os` devient un `SkinnedMesh` et `gltf.animations` contient
  les mouvements (`AnimationClip` nommés par leur clé). Copier la scène avec `SkeletonUtils.clone` (un
  `Object3D.clone` garde le squelette de l'original). Jouer un mouvement : `AnimationMixer` sur la scène, puis
  `mixer.setTime(t)` à chaque image tant que `t < duration` ; à la fin, `mixer.stopAllAction()` remet la position de
  repos. Coût par image : une trentaine de pistes interpolées et autant de matrices d'os, le skinning sur GPU des
  64 000 sommets du maillage `os` (`full_body`), et du million de sommets des autres maillages quand ils sont
  affichés. La sélection reste un lancer de rayon sur les positions au repos : ramener le rayon dans le repère de
  repos de l'os touché (inverse de `bone.matrixWorld × inverseBindMatrix`, rigide) suffit pour les os, puisque chaque
  os suit une seule articulation (`rig.joints[].structures`) ; une partie molle, elle, se déforme.
- **Fibres** : si `geometry.attributes._fiber` existe, three.js le lit normalisé (`vec3` dans [-1, 1]) et
  `_tendon` comme un `float` dans [0, 1] ; les positions sont en mètres dans l'espace objet, ce qui fixe la
  fréquence d'un bruit procédural.
