---
chantier: PERF-1
statut: livré
---

# PERF-1 — modifier une grille ouverte, sans attendre

**Arrêté sur** — 2026-12-09, `60c9931` : « Fusionner dans… » se calcule en une lecture de
la version au lieu d'une requête par paire d'entrées. Pour une grille de la taille de
« Linguistique », un geste passe de 4,9 s à 0,2 s sur le poste. Suite dans l'image verte le
même jour (3 675 réussis, aucun échec) ; déployé le 2026-12-09, la version servie disant
`a7685a0` ; le geste est rapide en production (Hugo, 2026-12-09). Reste à voir si les autres écrans ralentissent encore pendant qu'on modifie une grille.

## Reste

### La cause (2026-12-09)

- [x] **Un geste sur une grille ouverte ne relit plus les relevés une fois par paire d'entrées** — attendu : `grille_ecriture.emplois` lit les relevés de la version une seule fois (`grille_import.Doubles`), et la réponse garde sa forme, donc le formulaire et la page Annotation ne changent pas (`60c9931`). Mesuré sur le poste avec 58 entrées employées et environ 12 900 relevés : modifier une définition prenait 4,9 s, dont 3 306 requêtes de fusion, et prend 0,2 s, dont 0,1 s pour la lecture
- [x] **Le calcul groupé répond comme la règle du refus** — attendu : `tests/test_doubles_de_fusion.py` compare `Doubles.en_double` à `_fusion_en_double`, paire par paire et pour les deux cardinalités, sur 60 tirages de relevés (régions et surfaces aux mêmes numéros, variantes, relevés sur des mots, autres versions et grilles) ; six mutants de `Doubles`, six tués, et le témoin neutre survit (`60c9931`)

### En production

- [x] **Modifier une entrée de « Linguistique » répond en moins d'une seconde** — attendu : après le déploiement de `60c9931`, dans la fiche du projet de l'Administration, ouvrir le formulaire de la grille « Linguistique », changer la définition d'une entrée employée et l'enregistrer : « ✓ enregistré » paraît en moins d'une seconde, et l'onglet Réseau des outils du navigateur donne moins d'une seconde à la requête `PATCH /api/grilles/<id>/entrees/<cle>`. Le 2026-12-09, avant le correctif, le même geste prenait plusieurs secondes au ressenti de Hugo ; après, rapide, constaté par Hugo en production le 2026-12-09
- [ ] **Le reste de l'application ne ralentit plus pendant qu'on modifie une grille** — attendu : pendant qu'une personne enregistre des modifications dans le formulaire de « Linguistique », une autre qui change de planche dans l'Atelier voit la planche s'afficher sans délai perceptible. Si l'Atelier rame encore, la cause est ailleurs et reste à chercher (la mémoire : cf. `CONC-2`)

## Contexte

Le 2026-12-09, Hugo trouvait que « tout tourne au ralenti, notamment la modification d'une
grille ». Aucun code n'avait changé depuis le 2026-11-27 : ce n'était pas une régression,
c'était la croissance des données. Après chaque geste sur une grille, et à l'ouverture de
son formulaire, le serveur renvoie à qui gère le projet ce qui est employé (`emplois`) et,
pour une grille ouverte, les entrées où chaque entrée employée pourrait fusionner
(`fusionner_dans`). Ce calcul faisait une requête par entrée employée et par destination
possible, et chacune relisait tous les relevés de la grille, faute d'un index plus fin que
`idx_releve_grille`. Le coût était proportionnel au carré du nombre d'entrées employées,
multiplié par le nombre de relevés.

Relevé en production le 2026-12-09 : la grille « Linguistique » portait 58 entrées employées
et 12 862 relevés ; les autres grilles avaient au plus six entrées employées. La mémoire
n'était pas en cause ce jour-là : `free -m` donnait 1,8 Go disponibles et 305 Mo de swap
utilisés ; bd-app occupait 756 Mo (`VmRSS` 730 Mo, contre 558 Mo le 2026-11-27 ; `VmHWM`
1,65 Go). Le ralentissement des autres écrans est une hypothèse, non mesurée : un geste
qui occupe le processeur du VPS pendant plusieurs secondes fait attendre les requêtes qui
arrivent au même moment.

Trois remèdes ont été pesés :
- Un index `releve(grille_id, version_id, entree_cle)` rendait le calcul environ 7 fois plus
  rapide (essayé : 6,3 s → 0,85 s sur la mesure à 150 entrées). Le coût restait quadratique,
  et l'index demandait une migration v41 avec sa vraie base v40. Écarté.
- Calculer « Fusionner dans… » seulement pour l'entrée qu'on ouvre : proposé à Hugo, mais
  cela changeait la forme d'une réponse que deux écrans lisent.
- Calculer les doubles de toutes les paires en une lecture : retenu. La cause disparaît et
  aucun écran ne change.

`_fusion_en_double` reste la règle du refus d'une fusion (réimport, suppression, montée,
« Passer dans une grille… »). `Doubles` en est une seconde écriture, tenue à la première par
le test d'accord. `_vers_possibles` reste quadratique, mais en Python et sans requête :
47 ms pour 58 entrées.

La mesure est rejouable avec un script hors dépôt, dans le scratchpad de la session du
2026-12-09 (`bench/mesure.py <entrées> <relevés par entrée>`, `INDEX=1` pour poser
l'index). Il crée une base temporaire, un album, et une grille de travail dont toutes les
entrées peuvent fusionner entre elles : c'est le pire cas.
