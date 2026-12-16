"""Joint structures of the limbs from the Open3DModel: ligaments, menisci, articular capsules, labra and discs.

Same source files, licence and geometry-only rule as the nerves (open3d.py, open3d_lower.py): the upper- and
lower-limb OBJ exports, CC BY-SA 4.0. BodyParts3D has no menisci, cruciate ligaments, labra or joint capsules.
The Open3D project remodelled the capsule, cruciate ligaments and synovial membrane of the knee and completed
the ligaments of the pubic symphysis; Z-Anatomy, its other predecessor, declares no third-party model of a joint
(see CREDITS.md). Only the objects listed here are read (explicit whitelist).

Left out on purpose: bursae, articular cartilages, synovial sheaths and the synovial membrane of the knee, the
infrapatellar fat pad, the retinacula of the wrist and ankle and the annular and cruciform pulleys of the digits
(tendon apparatus, not joints), and the objects that BodyParts3D already draws (interosseous membranes of the
forearm and leg, long plantar ligament, flexor retinaculum of the wrist). Also left out: duplicates in the
source ("Quadriceps_common_tendon_and_patellar_ligament" without ".r" is a part of the one with ".r";
"Collateral_ligaments_of_metacarpal_joints.r" doubles the collateral ligaments of the metacarpophalangeal
joints; "Anterior/Posterior_ligament_of_fibular_head.r" are the two halves of "Ligaments_of_fibular_head.r"), and the
wholes drawn over their own parts ("Coracoclavicular_ligament.r" over its conoid and trapezoid parts,
"Bifurcatum_ligament" over its calcaneonavicular and calcaneocuboid parts: the parts are kept, one structure per
place). The anterior and posterior talocalcaneal ligaments (the FMA has only the generic "ligament of talocalcaneal
joint") and the intersesamoid ligaments (no FMA concept) are left out too.

FMA ids and English names checked against the FMA (EBI OLS, December 2026). Like the nerve tables:
Open3D object -> (FMA id, FMA English name, French name); a right-sided concept when the FMA has one. Objects
that share a concept are merged into one structure. When the FMA has no concept for an object, it is merged into
the FMA concept that contains it (comments below). Concepts without a sided FMA concept are in `SIDED` (the left
side takes the id with "-L", like the grouped nerves); median concepts are in `MEDIAN` (one structure, not
mirrored). French names: international anatomical terminology in French, no side (docs/NOMS.md).
"""
SYSTEM = "ligaments"
# Thin bands and shells: decimated like the nerves of upper_limb (half), never below MIN_TRIS triangles.
KEEP, MIN_TRIS = 0.5, 200

UPPER = {
    # Sternoclavicular joint and girdle
    "Sternoclavicular_capsule.r": ("FMA26015", "articular capsule of right sternoclavicular joint",
                                   "Capsule de l'articulation sterno-claviculaire"),
    "Anterior_sternoclavicular_ligament.r": ("FMA26019", "right anterior sternoclavicular ligament",
                                             "Ligament sterno-claviculaire antérieur"),
    "Posterior_Sternoclavicular_ligament.r": ("FMA26021", "right posterior sternoclavicular ligament",
                                              "Ligament sterno-claviculaire postérieur"),
    "Articular_disc_of_steroclavicular_joint.r": ("FMA26017", "articular disk of right sternoclavicular joint",
                                                  "Disque articulaire de l'articulation sterno-claviculaire"),
    # A median ligament between the two clavicles: the right-side object only.
    "Interclavicular_ligament.r": ("FMA26013", "interclavicular ligament", "Ligament interclaviculaire"),
    "Costoclavicular_ligament.r": ("FMA26023", "right costoclavicular ligament", "Ligament costo-claviculaire"),
    # Acromioclavicular joint
    "Acromioclavicular_capsule.r": ("FMA26042", "articular capsule of right acromioclavicular joint",
                                    "Capsule de l'articulation acromio-claviculaire"),
    # FMA: no "acromioclavicular ligament" concept, the ligament of the joint.
    "Acromioclavicular_ligament.r": ("FMA322812", "ligament of right acromioclavicular joint",
                                     "Ligament acromio-claviculaire"),
    "Acromioclavicular_disc.r": ("FMA26038", "articular disk of right acromioclavicular joint",
                                 "Disque articulaire de l'articulation acromio-claviculaire"),
    # Coracoclavicular ligament and its two parts
    "Conoid_ligament_(part_of_coracoclavicular_ligament).r": ("FMA26032", "conoid part of right coracoclavicular "
                                                              "ligament", "Ligament conoïde"),
    "Trapezoid_ligament_(part_of_coracoclavicular_ligament).r": ("FMA26034", "trapezoid part of right "
                                                                 "coracoclavicular ligament", "Ligament trapézoïde"),
    # Ligaments of the scapula
    "Coraco-acromial_ligament.r": ("FMA26002", "right coraco-acromial ligament", "Ligament coraco-acromial"),
    "Superior_transverse_scapular_ligament.r": ("FMA26004", "right superior transverse scapular ligament",
                                                "Ligament transverse supérieur de la scapula"),
    "Inferior_transverse_scapular_ligament.r": ("FMA26006", "right inferior transverse scapular ligament",
                                                "Ligament transverse inférieur de la scapula"),
    # Glenohumeral joint
    "Articular_capsule_of_glenohumeral_joint.r": ("FMA34945", "articular capsule of right glenohumeral joint",
                                                  "Capsule de l'articulation gléno-humérale"),
    "Glenoid_labrum.r": ("FMA23291", "right glenoid labrum", "Labrum glénoïdal"),
    "Superior_glenohumeral_ligament.r": ("FMA35439", "right superior glenohumeral ligament",
                                         "Ligament gléno-huméral supérieur"),
    "Middle_glenohumeral_ligament.r": ("FMA35441", "right middle glenohumeral ligament",
                                       "Ligament gléno-huméral moyen"),
    "Inferior_glenohumeral_ligament.r": ("FMA35443", "right inferior glenohumeral ligament",
                                         "Ligament gléno-huméral inférieur"),
    "Coracohumeral_ligament.r": ("FMA34952", "right coracohumeral ligament", "Ligament coraco-huméral"),
    "Transverse_humeral_ligament.r": ("FMA38407", "right transverse humeral ligament",
                                      "Ligament transverse de l'humérus"),
    # Elbow and radio-ulnar joints
    "Articular_capsule_of_elbow_joint.r": ("FMA38888", "articular capsule of right elbow joint",
                                           "Capsule de l'articulation du coude"),
    "Ulnar_collateral_ligament_of_elbow.r": ("FMA38870", "ulnar collateral ligament of right elbow",
                                             "Ligament collatéral ulnaire du coude"),
    "Radial_collateral_ligament_of_elbow.r": ("FMA38867", "radial collateral ligament of right elbow joint",
                                              "Ligament collatéral radial du coude"),
    "Radial_annular_ligament.r": ("FMA38879", "anular ligament of right radius", "Ligament annulaire du radius"),
    "Quadrate_ligament.r": ("FMA38901", "quadrate ligament of right radius", "Ligament carré"),
    "Oblique_cord_or_radio-ulnar_syndesmosis.r": ("FMA39485", "oblique cord of right radio-ulnar syndesmosis",
                                                  "Corde oblique"),
    # The FMA has no dorsal or palmar radio-ulnar ligament: with the articular disc they make up the triangular
    # fibrocartilage complex.
    "Triangular_fibro_cartilage_disc": ("FMA0323794", "triangular fibrocartilage complex of right wrist",
                                        "Complexe fibrocartilagineux triangulaire"),
    "Dorsal_radio-ulnar_ligament.r": ("FMA0323794", "triangular fibrocartilage complex of right wrist",
                                      "Complexe fibrocartilagineux triangulaire"),
    "Palmar_radio-ulnar_ligament": ("FMA0323794", "triangular fibrocartilage complex of right wrist",
                                    "Complexe fibrocartilagineux triangulaire"),
    # Wrist joint
    "Articular_capsule_of_radiocarpal_joint": ("FMA40037", "articular capsule of right wrist joint",
                                               "Capsule de l'articulation radio-carpienne"),
    "Dorsal_radiocarpal_ligament.r": ("FMA40007", "right dorsal radiocarpal ligament",
                                      "Ligament radio-carpien dorsal"),
    "Palmar_radiocarpal_ligament.r": ("FMA40009", "right palmar radiocarpal ligament",
                                      "Ligament radio-carpien palmaire"),
    "Radioscaphocapitate_ligament": ("FMA0323754", "radioscaphocapitate ligament of right wrist",
                                     "Ligament radio-scapho-capital"),
    # The ulnotriquetral and ulnopisiform ligaments are parts of the palmar ulnocarpal ligament (no FMA concept).
    "Palmar_ulnocarpal_ligament.r": ("FMA40013", "right palmar ulnocarpal ligament", "Ligament ulno-carpien palmaire"),
    "Ulnotriquetral_ligament": ("FMA40013", "right palmar ulnocarpal ligament", "Ligament ulno-carpien palmaire"),
    "Ulnopisiform_ligament": ("FMA40013", "right palmar ulnocarpal ligament", "Ligament ulno-carpien palmaire"),
    "Dorsal_ulnocarpal_ligament": ("FMA40011", "right dorsal ulnocarpal ligament", "Ligament ulno-carpien dorsal"),
    "Radial_collateral_ligament_of_wrist.r": ("FMA40017", "radial collateral ligament of right wrist joint",
                                              "Ligament collatéral radial du carpe"),
    "Ulnar_collateral_ligament_of_wrist.r": ("FMA40015", "ulnar collateral ligament of right wrist joint",
                                             "Ligament collatéral ulnaire du carpe"),
    # Intercarpal joints. The FMA names the scapholunate and lunotriquetral ligaments, not the smaller dorsal,
    # palmar and interosseous ones between the other carpal bones: those go into the dorsal, palmar and
    # interosseous intercarpal ligaments.
    "Radiate_carpal_ligament": ("FMA42306", "right radiate carpal ligament", "Ligament radié du carpe"),
    "Dorsal_intercarpal_ligament": ("FMA42308", "right dorsal intercarpal ligament", "Ligament intercarpien dorsal"),
    "Dorsal_scaphotriquetral_ligament": ("FMA42308", "right dorsal intercarpal ligament",
                                         "Ligament intercarpien dorsal"),
    "Palmar_scaphotriquetral_ligament": ("FMA42310", "right palmar intercarpal ligament",
                                         "Ligaments intercarpiens palmaires"),
    "Scaphocapitate_ligament": ("FMA42310", "right palmar intercarpal ligament", "Ligaments intercarpiens palmaires"),
    "Triquetrocapitate_ligament": ("FMA42310", "right palmar intercarpal ligament",
                                   "Ligaments intercarpiens palmaires"),
    "Triquetrohamate_ligament": ("FMA42310", "right palmar intercarpal ligament", "Ligaments intercarpiens palmaires"),
    "Palmar_capitohamate_ligament": ("FMA42310", "right palmar intercarpal ligament",
                                     "Ligaments intercarpiens palmaires"),
    "Palmar_trapezoideocapitate_ligament": ("FMA42310", "right palmar intercarpal ligament",
                                            "Ligaments intercarpiens palmaires"),
    "Capitohamate_interosseus_ligament": ("FMA42316", "right interosseous intercarpal ligament",
                                          "Ligaments intercarpiens interosseux"),
    "Trapeziotrapezoidal_interosseous_ligament": ("FMA42316", "right interosseous intercarpal ligament",
                                                  "Ligaments intercarpiens interosseux"),
    "Trapezoideocapitate_interosseous_ligament": ("FMA42316", "right interosseous intercarpal ligament",
                                                  "Ligaments intercarpiens interosseux"),
    "Scapholunate_interosseus_ligament": ("FMA0323747", "scapholunate ligament of right wrist",
                                          "Ligament scapho-lunaire"),
    "Lunotriquetral_interosseous_ligament": ("FMA0323748", "lunotriquetral ligament of right wrist",
                                             "Ligament luno-triquétral"),
    "Palmar_lunotriquetral_ligament": ("FMA0323748", "lunotriquetral ligament of right wrist",
                                       "Ligament luno-triquétral"),
    "Scaphotrapeziotrapezoidal_ligament": ("FMA0323750", "scaphotrapeziotrapezoid ligament of right wrist",
                                           "Ligament scapho-trapézo-trapézoïdien"),
    # Pisiform joint
    "Pisotriquetral_ligament": ("FMA42336", "articular capsule of right pisotriquetral joint",
                                "Capsule de l'articulation piso-triquétrale"),
    "Pisohamate_ligament": ("FMA42312", "right pisohamate ligament", "Ligament piso-hamatal"),
    "Pisometacarpal_ligament.r": ("FMA42314", "right pisometacarpal ligament", "Ligament piso-métacarpien"),
    # Carpometacarpal and intermetacarpal joints
    "Dorsal_carpometacarpal_ligaments": ("FMA71402", "set of dorsal carpometacarpal ligaments of right hand",
                                         "Ligaments carpo-métacarpiens dorsaux"),
    "Palmar_carpometacarpal_ligaments": ("FMA71403", "set of palmar carpometacarpal ligaments of right hand",
                                         "Ligaments carpo-métacarpiens palmaires"),
    "Dorsal_metacarpal_ligaments": ("FMA71404", "set of dorsal metacarpal ligaments of right hand",
                                    "Ligaments métacarpiens dorsaux"),
    "Palmar_metacarpal_ligaments": ("FMA71405", "set of palmar metacarpal ligaments of right hand",
                                    "Ligaments métacarpiens palmaires"),
    "Interosseous_metacarpal_ligaments": ("FMA71406", "set of interosseous metacarpal ligaments of right hand",
                                          "Ligaments métacarpiens interosseux"),
    "Deep_transverse_metacarpal_ligament": ("FMA42462", "right deep transverse metacarpal ligament",
                                            "Ligament métacarpien transverse profond"),
    "Superficial_transverse_metacarpal_lig.": ("FMA42460", "right superficial transverse metacarpal ligament",
                                               "Ligament métacarpien transverse superficiel"),
    # Metacarpophalangeal and interphalangeal joints (the FMA sets do not split proximal and distal joints)
    "Articular_capsules_of_metacarpophalangeal_joints": (
        "FMA40202", "articular capsule of right metacarpophalangeal joint",
        "Capsules des articulations métacarpo-phalangiennes"),
    "Collateral_ligaments_of_metacarpophalangeal_joints.r": (
        "FMA71407", "set of collateral ligaments of metacarpophalangeal joints of right hand",
        "Ligaments collatéraux des articulations métacarpo-phalangiennes"),
    "Palmar_ligaments_of_metacarpophalangeal_joints.r": (
        "FMA71408", "set of palmar ligaments of metacarpophalangeal joints of right hand",
        "Ligaments palmaires des articulations métacarpo-phalangiennes"),
    "Articular_capsules_of_proximal_interphalangeal_joints": (
        "FMA322753", "articular capsule of proximal interphalangeal joint of right finger",
        "Capsules des articulations interphalangiennes proximales de la main"),
    "Articular_capsules_of_distal_interphalangeal_joints": (
        "FMA322754", "articular capsule of distal interphalangeal joint of right finger",
        "Capsules des articulations interphalangiennes distales de la main"),
    "Collateral_ligaments_of_interphalangeal_joints.r": (
        "FMA71409", "set of collateral ligaments of interphalangeal joints of right hand",
        "Ligaments collatéraux des articulations interphalangiennes de la main"),
    "Collateral_ligaments_of_distal_phalangeal_joints.r": (
        "FMA71409", "set of collateral ligaments of interphalangeal joints of right hand",
        "Ligaments collatéraux des articulations interphalangiennes de la main"),
    "Palmar_ligaments_of_interphalangeal_joints.r": (
        "FMA71410", "set of palmar ligaments of interphalangeal joints of right hand",
        "Ligaments palmaires des articulations interphalangiennes de la main"),
    "Palmar_ligaments_of_distal_phalangeal_joints.r": (
        "FMA71410", "set of palmar ligaments of interphalangeal joints of right hand",
        "Ligaments palmaires des articulations interphalangiennes de la main"),
}

LOWER = {
    # Sacro-iliac joint and ligaments of the pelvis
    "Anterior_sacro-iliac_ligament.r": ("FMA21465", "right ventral sacroiliac ligament",
                                        "Ligament sacro-iliaque antérieur"),
    # One object for the interosseous and posterior ligaments: the posterior (dorsal) one is the visible part.
    "Interossea_/_Posterior_sacro-iliac_ligament.r": ("FMA21473", "right dorsal sacroiliac ligament",
                                                      "Ligaments sacro-iliaques postérieur et interosseux"),
    "Iliolumbar_ligament_.r": ("FMA21494", "right iliolumbar ligament", "Ligament ilio-lombaire"),
    "Sacrotuberal_ligament.r": ("FMA21483", "right sacrotuberous ligament", "Ligament sacro-tubéral"),
    "Sacrospinous_ligament.r": ("FMA21486", "right sacrospinous ligament", "Ligament sacro-épineux"),
    "Intercornual_ligament.r": ("FMA21507", "right intercornual ligament", "Ligament intercornual"),
    "Obturator_membrane.r": ("FMA25727", "right obturator membrane", "Membrane obturatrice"),
    # Pubic symphysis (median): the FMA has the superior and arcuate pubic ligaments, not the anterior and
    # posterior ones, and the source has one object for the superior and inferior ones: all are merged.
    "Interpubic_disc": ("FMA21491", "interpubic disk", "Disque interpubien"),
    "Anterior_pubic_ligament": ("FMA21488", "ligament of pubic symphysis", "Ligaments de la symphyse pubienne"),
    "Posterior_pubic_ligament": ("FMA21488", "ligament of pubic symphysis", "Ligaments de la symphyse pubienne"),
    "Sup,_Inf,_Ant,_Post,_Pubic_ligaments": ("FMA21488", "ligament of pubic symphysis",
                                             "Ligaments de la symphyse pubienne"),
    # Hip joint
    "Hip_joint_capsule.r": ("FMA42979", "articular capsule of right hip joint",
                            "Capsule de l'articulation coxo-fémorale"),
    "Acetabular_labrum.r": ("FMA43528", "right acetabular labrum", "Labrum acétabulaire"),
    "Transverse_acetabular_ligament.r": ("FMA43519", "right transverse acetabular ligament",
                                         "Ligament transverse de l'acétabulum"),
    "Ligament_of_head_of_femur.r": ("FMA43236", "ligament of head of right femur", "Ligament de la tête fémorale"),
    "Transverse_part_of_Iliofemoral_ligament.r": ("FMA43022", "right iliofemoral ligament", "Ligament ilio-fémoral"),
    "Descending_part_of_Iliofemoral_ligament.r": ("FMA43022", "right iliofemoral ligament", "Ligament ilio-fémoral"),
    "Pubofemoral_ligament.r": ("FMA43025", "right pubofemoral ligament", "Ligament pubo-fémoral"),
    "Ishciofemoral_ligament.r": ("FMA43028", "right ischiofemoral ligament", "Ligament ischio-fémoral"),
    # Knee joint
    "Articular_capsule_of_knee_joint.r": ("FMA43610", "articular capsule of right knee joint",
                                          "Capsule de l'articulation du genou"),
    "Anterior_cruciate_ligament.r": ("FMA44615", "right anterior cruciate ligament", "Ligament croisé antérieur"),
    "Posterior_cruciate_ligament.r": ("FMA44618", "right posterior cruciate ligament", "Ligament croisé postérieur"),
    "Medial_collatertal_ligament.r": ("FMA44601", "right tibial collateral ligament", "Ligament collatéral tibial"),
    "Fibular_collateral_ligament.r": ("FMA44609", "right fibular collateral ligament", "Ligament collatéral fibulaire"),
    "Medial_meniscus.r": ("FMA44622", "right medial meniscus", "Ménisque médial"),
    "Anterior_horn_of_Medial_meniscus.r": ("FMA44622", "right medial meniscus", "Ménisque médial"),
    "Posterior_horn_of_Medial_meniscus.r": ("FMA44622", "right medial meniscus", "Ménisque médial"),
    "Lateral_meniscus.r": ("FMA44632", "right lateral meniscus", "Ménisque latéral"),
    "Anterior_horn_of_Lateral_meniscus.r": ("FMA44632", "right lateral meniscus", "Ménisque latéral"),
    "Posterior_horn_of_Lateral_meniscus.r": ("FMA44632", "right lateral meniscus", "Ménisque latéral"),
    "Transverse_ligament_of_knee.r": ("FMA312035", "transverse ligament of right knee",
                                      "Ligament transverse du genou"),
    "Posterior_meniscofemoral_ligament.r": ("FMA312023", "right posterior meniscofemoral ligament",
                                            "Ligament ménisco-fémoral postérieur"),
    "Oblique_popliteal_ligament.r": ("FMA44583", "right oblique popliteal ligament", "Ligament poplité oblique"),
    "Arcuate_ligament.r": ("FMA44597", "right arcuate popliteal ligament", "Ligament poplité arqué"),
    # One object for the patellar ligament and the common quadriceps tendon above the patella (BodyParts3D has
    # neither): named after both.
    "Quadriceps_common_tendon_and_patellar_ligament.r": ("FMA44585", "right patellar ligament",
                                                         "Ligament patellaire et tendon quadricipital"),
    "Medial_patellar_retinaculum_(vertical_part).r": ("FMA44588", "right medial patellar retinaculum",
                                                      "Rétinaculum patellaire médial"),
    "Medial_patellar_retinaculum_(horizontal_part).r": ("FMA44588", "right medial patellar retinaculum",
                                                        "Rétinaculum patellaire médial"),
    "Lateral_patellar_retinaculum_(vertical_part).r": ("FMA44591", "right lateral patellar retinaculum",
                                                       "Rétinaculum patellaire latéral"),
    "Lateral_patellar_retinaculum_(horizontal_part).r": ("FMA44591", "right lateral patellar retinaculum",
                                                         "Rétinaculum patellaire latéral"),
    # Tibiofibular joints. The FMA has no anterior or posterior ligament of the head of the fibula: the object
    # that holds both takes the ligament of the proximal tibiofibular joint. The inferior transverse ligament is
    # the deep part of the posterior tibiofibular ligament (no FMA concept).
    "Ligaments_of_fibular_head.r": ("FMA322819", "ligament of right proximal tibiofibular joint",
                                    "Ligaments de la tête fibulaire"),
    "Anterior_tibiofibular_ligament.r": ("FMA312031", "right anterior tibiofibular ligament",
                                         "Ligament tibio-fibulaire antérieur"),
    "Posterior_tibiofibular_ligament.r": ("FMA312027", "right posterior tibiofibular ligament",
                                          "Ligament tibio-fibulaire postérieur"),
    "Transverse_tibiofibular_ligament.r": ("FMA312027", "right posterior tibiofibular ligament",
                                           "Ligament tibio-fibulaire postérieur"),
    # Ankle joint
    "Capsule_of_talocrural_joint.r": ("FMA44047", "articular capsule of right ankle joint",
                                      "Capsule de l'articulation talo-crurale"),
    "Anterior_talofibular_ligament.r": ("FMA44085", "right anterior talofibular ligament",
                                        "Ligament talo-fibulaire antérieur"),
    "Posterior_talofibular_ligament.r": ("FMA44087", "right posterior talofibular ligament",
                                         "Ligament talo-fibulaire postérieur"),
    "Calcaneofibular_ligament.r": ("FMA44090", "right calcaneofibular ligament", "Ligament calcanéo-fibulaire"),
    # The four parts of the medial (deltoid) ligament
    "Anterior_tibiotalar_ligament_(Tibiospring_lig.).r": (
        "FMA44068", "anterior tibiotalar part of medial ligament of right ankle joint",
        "Ligament collatéral médial de la cheville, partie tibio-talienne antérieure"),
    "Posterior_tibiotalar_ligament.r": (
        "FMA44070", "posterior tibiotalar part of medial ligament of right ankle joint",
        "Ligament collatéral médial de la cheville, partie tibio-talienne postérieure"),
    "Tibionavicular_ligament.r": ("FMA44072", "tibionavicular part of medial ligament of right ankle joint",
                                  "Ligament collatéral médial de la cheville, partie tibio-naviculaire"),
    "Tibiocalcaneal_ligament.r": ("FMA44074", "tibiocalcaneal part of medial ligament of right ankle joint",
                                  "Ligament collatéral médial de la cheville, partie tibio-calcanéenne"),
    # Subtalar and transverse tarsal joints
    "Interosseus_talocalcaneal_ligament.r": ("FMA44295", "right interosseous talocalcaneal ligament",
                                             "Ligament talo-calcanéen interosseux"),
    "Cervical_ligament_(anterior_talocalcaneal_ligament).r": ("FMA44374", "cervical ligament of right talocalcaneal "
                                                              "joint", "Ligament cervical du tarse"),
    "Medial_talocalcaneal_ligament.r": ("FMA44289", "right medial talocalcaneal ligament",
                                        "Ligament talo-calcanéen médial"),
    "Talonavicular_ligament.r": ("FMA44217", "right talonavicular ligament", "Ligament talo-naviculaire"),
    "Calcaneonavicular_ligament.r": ("FMA44237", "right calcaneonavicular ligament",
                                     "Ligament bifurqué, partie calcanéo-naviculaire"),
    "Calcaneocuboid_ligament.r": ("FMA44235", "right calcaneocuboid ligament",
                                  "Ligament bifurqué, partie calcanéo-cuboïdienne"),
    "Plantar_calcaneonavicular_ligament.r": ("FMA44255", "right plantar calcaneonavicular ligament",
                                             "Ligament calcanéo-naviculaire plantaire"),
    "Plantar_calcaneocuboid_ligament.r": ("FMA44252", "right plantar calcaneocuboid ligament",
                                          "Ligament calcanéo-cuboïdien plantaire"),
    "Dorsal_calcaneocuboid_ligament.r": ("FMA44243", "right dorsal calcaneocuboid ligament",
                                         "Ligament calcanéo-cuboïdien dorsal"),
    # Intertarsal joints
    "Dorsal_cuboidonavicular_ligament.r": ("FMA44221", "right dorsal cuboideonavicular ligament",
                                           "Ligament cuboïdo-naviculaire dorsal"),
    "Plantar_cuboideonavicular_ligament.r": ("FMA44261", "right plantar cuboideonavicular ligament",
                                             "Ligament cuboïdo-naviculaire plantaire"),
    "Dorsal_cuneocuboid_ligament.r": ("FMA44229", "right dorsal cuneocuboid ligament",
                                      "Ligament cunéo-cuboïdien dorsal"),
    "Plantar_cuneocuboid_ligament.r": ("FMA44267", "right plantar cuneocuboid ligament",
                                       "Ligament cunéo-cuboïdien plantaire"),
    "Dorsal_cuneonavicular_ligaments.r": ("FMA44240", "right dorsal cuneonavicular ligament",
                                          "Ligaments cunéo-naviculaires dorsaux"),
    "Plantar_cuneonavicular_ligaments.r": ("FMA44258", "right plantar cuneonavicular ligament",
                                           "Ligaments cunéo-naviculaires plantaires"),
    "Dorsal_intercuneiform_ligaments.r": ("FMA44219", "right dorsal intercuneiform ligament",
                                          "Ligaments intercunéiformes dorsaux"),
    "Plantar_intercuneiform_ligaments.r": ("FMA44264", "right plantar intercuneiform ligament",
                                           "Ligaments intercunéiformes plantaires"),
    "Intercuneiform_interosseus_ligaments.r": ("FMA44208", "right intercuneiform interosseous ligament",
                                               "Ligaments intercunéiformes interosseux"),
    # Tarsometatarsal and intermetatarsal joints
    "Dorsal_tarsometatarsal_ligaments.r": ("FMA44273", "right dorsal tarsometatarsal ligament",
                                           "Ligaments tarso-métatarsiens dorsaux"),
    "Plantar_tarsometatarsal_ligaments.r": ("FMA44275", "right plantar tarsometatarsal ligament",
                                            "Ligaments tarso-métatarsiens plantaires"),
    "Cuneometatarsal_interosseus_ligaments.r": ("FMA44277", "right cuneometatarsal interosseous ligament",
                                                "Ligaments cunéo-métatarsiens interosseux"),
    "Dorsal_metatarsal_ligaments.r": ("FMA71422", "set of dorsal metatarsal ligaments of right foot",
                                      "Ligaments métatarsiens dorsaux"),
    "Plantar_metatarsal_ligaments.r": ("FMA71423", "set of plantar metatarsal ligaments of right foot",
                                       "Ligaments métatarsiens plantaires"),
    "Metatarsal_interosseous_ligaments.r": ("FMA71421", "set of metatarsal interosseous ligaments of right foot",
                                            "Ligaments métatarsiens interosseux"),
    "Deep_transverse_metatarsal_ligament.r": ("FMA44491", "right deep transverse metatarsal ligament",
                                              "Ligament métatarsien transverse profond"),
    "Superficial_transverse_metatarsal_ligament.r": ("FMA44562", "right superficial transverse metatarsal ligament",
                                                     "Ligament métatarsien transverse superficiel"),
    # Metatarsophalangeal and interphalangeal joints
    "Articular_capsules_of_metatarsophalangeal_joints.r": (
        "FMA43578", "articular capsule of right metatarsophalangeal joint",
        "Capsules des articulations métatarso-phalangiennes"),
    "Collateral_ligaments_of_metatarsophalangeal_joints.r": (
        "FMA71424", "set of collateral ligaments of metatarsophalangeal joints of right foot",
        "Ligaments collatéraux des articulations métatarso-phalangiennes"),
    "Palmar_ligaments_of_metatarsophalangeal_joints.r": (
        "FMA71425", "set of plantar ligaments of metatarsophalangeal joints of right foot",
        "Ligaments plantaires des articulations métatarso-phalangiennes"),
    "Articular_capsules_of_proximal_interphalangeal.r": (
        "FMA322774", "articular capsule of proximal interphalangeal joint of right toe",
        "Capsules des articulations interphalangiennes proximales du pied"),
    "Articular_capsules_of_distal_interphalangeal_joints": (
        "FMA322775", "articular capsule of distal interphalangeal joint of right toe",
        "Capsules des articulations interphalangiennes distales du pied"),
    "Collateral_ligament_of_proximal_interphalangeal_joints.r": (
        "FMA71426", "set of collateral ligaments of interphalangeal joints of right foot",
        "Ligaments collatéraux des articulations interphalangiennes du pied"),
    "Collateral_ligaments_of_distal_interphalangeal_joints.r": (
        "FMA71426", "set of collateral ligaments of interphalangeal joints of right foot",
        "Ligaments collatéraux des articulations interphalangiennes du pied"),
    "Palmar_ligament_of_proximal_interphalangeal_joints.r": (
        "FMA71427", "set of plantar ligaments of interphalangeal joints of right foot",
        "Ligaments plantaires des articulations interphalangiennes du pied"),
    "Palmar_ligaments_of_distal_interphalangeal_joints.r": (
        "FMA71427", "set of plantar ligaments of interphalangeal joints of right foot",
        "Ligaments plantaires des articulations interphalangiennes du pied"),
}

# Median concepts: one structure from the source object, not mirrored.
MEDIAN = {"FMA26013", "FMA21488", "FMA21491"}

# Concepts without a sided FMA concept: the right side keeps the id, the left side takes the id with "-L"
# (open3d_full_body.sided). The English names above say "right"; the left one says "left".
SIDED = {"FMA322812", "FMA0323794", "FMA0323754", "FMA0323747", "FMA0323748", "FMA0323750", "FMA71402",
         "FMA71403", "FMA71404", "FMA71405", "FMA71406", "FMA40202", "FMA71407", "FMA71408", "FMA322753",
         "FMA322754", "FMA71409", "FMA71410", "FMA322819", "FMA71422", "FMA71423", "FMA71421", "FMA43578",
         "FMA71424", "FMA71425", "FMA322774", "FMA322775", "FMA71426", "FMA71427"}

# Right-sided FMA concept -> its left counterpart (FMA label with "left" for "right", EBI OLS, December 2026).
LEFT = {
    "FMA26015": "FMA26016", "FMA26019": "FMA26020", "FMA26021": "FMA26022", "FMA26017": "FMA26018",
    "FMA26023": "FMA26024", "FMA26042": "FMA26043", "FMA26038": "FMA26039",
    "FMA26032": "FMA26033", "FMA26034": "FMA26035", "FMA26002": "FMA26003", "FMA26004": "FMA26005",
    "FMA26006": "FMA26007", "FMA34945": "FMA34946", "FMA23291": "FMA23292", "FMA35439": "FMA35440",
    "FMA35441": "FMA35442", "FMA35443": "FMA35444", "FMA34952": "FMA34953", "FMA38407": "FMA38408",
    "FMA38888": "FMA38889", "FMA38870": "FMA38871", "FMA38867": "FMA38868", "FMA38879": "FMA38880",
    "FMA38901": "FMA38902", "FMA39485": "FMA39486", "FMA40037": "FMA40038", "FMA40007": "FMA40008",
    "FMA40009": "FMA40010", "FMA40013": "FMA40014", "FMA40011": "FMA40012", "FMA40017": "FMA40018",
    "FMA40015": "FMA40016", "FMA42306": "FMA42307", "FMA42308": "FMA42309", "FMA42310": "FMA42311",
    "FMA42316": "FMA42317", "FMA42336": "FMA42337", "FMA42312": "FMA42313", "FMA42314": "FMA42315",
    "FMA42462": "FMA42463", "FMA42460": "FMA42461",
    # lower limb
    "FMA21465": "FMA21466", "FMA21473": "FMA21474", "FMA21494": "FMA21495", "FMA21483": "FMA21484",
    "FMA21486": "FMA21487", "FMA21507": "FMA21508", "FMA25727": "FMA25728", "FMA42979": "FMA42980",
    "FMA43528": "FMA43529", "FMA43519": "FMA43520", "FMA43236": "FMA43237", "FMA43022": "FMA43023",
    "FMA43025": "FMA43026", "FMA43028": "FMA43029", "FMA43610": "FMA43611", "FMA44615": "FMA44616",
    "FMA44618": "FMA44619", "FMA44601": "FMA44602", "FMA44609": "FMA44610", "FMA44622": "FMA44623",
    "FMA44632": "FMA44633", "FMA312035": "FMA312037", "FMA312023": "FMA312025", "FMA44583": "FMA44584",
    "FMA44597": "FMA44599", "FMA44585": "FMA44586", "FMA44588": "FMA44589", "FMA44591": "FMA44592",
    "FMA312031": "FMA312033", "FMA312027": "FMA312029", "FMA44047": "FMA44048", "FMA44085": "FMA44086",
    "FMA44087": "FMA44088", "FMA44090": "FMA44091", "FMA44068": "FMA44069", "FMA44070": "FMA44071",
    "FMA44072": "FMA44073", "FMA44074": "FMA44075", "FMA44295": "FMA44296", "FMA44374": "FMA44375",
    "FMA44289": "FMA44290", "FMA44217": "FMA44218", "FMA44237": "FMA44238",
    "FMA44235": "FMA44236", "FMA44255": "FMA44256", "FMA44252": "FMA44253", "FMA44243": "FMA44244",
    "FMA44221": "FMA44222", "FMA44261": "FMA44262", "FMA44229": "FMA44230", "FMA44267": "FMA44268",
    "FMA44240": "FMA44241", "FMA44258": "FMA44259", "FMA44219": "FMA44220", "FMA44264": "FMA44265",
    "FMA44208": "FMA44209", "FMA44273": "FMA44274", "FMA44275": "FMA44276", "FMA44277": "FMA44278",
    "FMA44491": "FMA44492", "FMA44562": "FMA44563",
}


# Structures that rest between two bones and are seated after the registration (open3d_full_body.seat): the
# menisci and the transverse ligament of the knee lie on the tibial plateau, a few millimetres thick, under the
# femoral condyles. The remaining error of the fit (2 to 4 mm at the bone ends) sank 40 to 90 % of their vertices
# into the BodyParts3D tibia, and the medial joint space of BodyParts3D is narrower than the medial meniscus.
# Right-side ids -> (bone they rest on, bone above them), right side.
SEATS = {f: ("FMA24477", "FMA24474") for f in ("FMA44622", "FMA44632", "FMA312035")}
