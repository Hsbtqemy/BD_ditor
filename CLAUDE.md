# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Langue

Tout le projet est en **français** : commentaires, docstrings, noms de fonctions/variables/routes/colonnes, UI, messages d'erreur, commits, docs. Écris dans le même registre — code, commentaires et messages de commit en français.

## Pilotage

Le suivi ticket-par-ticket vit dans `pilotage/`, lu par [`pilote`](https://github.com/Hsbtqemy/pilote)
(`npm run journal` → `localhost:4124`). Un chantier interrompu, différé ou à venir a un
fichier `pilotage/<CODE>.md` ; une QA visuelle est une passe rejouable dans
`pilotage/qa/<nom>.md`. Voir `pilotage/_TEMPLATE.md`. `docs/backlog.md` n'est plus qu'un
renvoi ; `docs/roadmap.md` reste la vue stratégique par pistes et n'est PAS remplacé.

IMPORTANT — respecter exactement `## Reste` et les H3 de zone : l'outil ne lit que ces
sections. Une case ailleurs est invisible (le contrôleur la signale en ERREUR).

- **Vocabulaire de codes : `PREFIXE-N`**, celui du backlog (`ANN-3`, `SEC-2`, `INFRA-1`,
  `A11Y-2`…). Décision arrêtée le 2026-08-27, et elle ne se rattrape pas : l'outil date un
  chantier en cherchant son code dans les sujets de commit. Les codes de piste de la
  roadmap (`A5`, `B3`, `C1`, `D1`) restent citables **en plus**, jamais à la place.
- **Le commit de code d'abord, le commit de fiche ensuite, séparément** : une fiche ne peut
  pas citer le commit qui la met à jour, et les commits qui ne touchent que `pilotage/` (ou
  `docs/`) sont exclus du datage.
- **Le commit de code doit CITER le code du chantier**, dans son sujet ou son corps. Sans
  citation : `0 commit`, aucune date, aucune barre sur la fresque, quel que soit le travail
  fait.
- Fin de session : mettre à jour le `Reste` du chantier travaillé, et son `**Arrêté sur**`
  (l'écran le signale décalé dès qu'il ne cite plus le dernier commit de code).
- `statut:` se prend dans `à venir` · `interrompu` · `différé` · `clos` · `livré` ·
  `abandonné`, et rien d'autre. `différé` = mis en attente exprès (autre chose doit aboutir
  d'abord) ; `interrompu` = arrêté en plein travail ; `abandonné` = décidé de ne pas le
  faire, la fiche gardant son `Reste` ouvert exprès plutôt que d'être supprimée avec son
  raisonnement. **`livré` est le seul qui parle d'INTÉGRATION, et l'outil la mesure** :
  tant que le dernier commit du chantier ne vit sur aucune ref d'intégration, l'écran
  DÉMENT la fiche et l'annonce « hors de <refs> ». Déclarer reste utile — le journal se
  charge de contredire, et c'est le push qui lève le démenti.
- `audit:` (facultatif) donne le chemin du document qui porte le tableau des constats.
  **Il ne se met QUE sur une fiche qui vient réellement d'un audit** — trois aujourd'hui
  (`AUDIT-1`, `AUDIT-2`, `CONC-1`). Le contrôleur signale son absence sur toute fiche à
  items ouverts ; pour les autres, cet avertissement EST la bonne réponse : elles viennent
  du backlog, de la roadmap ou d'un travail de conception, et rien ne les remonterait.
- Une case = **une affirmation vérifiable, avec son attendu**. « Vérifier le rendu » se
  contemple ; « sur 375 px, la barre ne masque pas le geste » se coche.
- QA visuelle : écrire une passe dans `pilotage/qa/`, jamais dans le fil de conversation.
  **Ne jamais cocher soi-même une case d'une passe de QA** — la rédiger, la rendre, et
  laisser cocher.
- Ne pas écrire `derniere:` dans une passe — le bouton *réinitialiser* le pose —, et
  commiter une partie avant de la réinitialiser.
- Ne pas créer de fiche pour un finding traité en un seul commit.
- Avant de clore une session : `npm run verifier` (code de retour non nul = l'outil lira
  mal le dossier). `-- --strict` rend les AVERTISSEMENTS bloquants : ici il sort en 1, et
  c'est attendu — deux familles d'avertissements sont des états assumés, décrits
  ci-dessous. Ne pas l'utiliser comme porte de sortie de session tant qu'elles tiennent.

Le journal se lance avec `--days 90` (dans le script npm) : l'historique du dépôt s'arrête
au 2026-07-19, et la fenêtre de 60 jours par défaut en couperait le début. Et sur
`--port 4124`, parce que le port par défaut (4123) sert le journal d'un autre dépôt sur
cette machine — un dépôt à la fois par port, c'est le modèle de l'outil.

**Deux familles d'avertissements sont ASSUMÉES, et il ne faut pas partir les corriger.**

1. *« N items ouverts sans `audit:` »* sur une vingtaine de fiches — voir ci-dessus : leurs
   constats ne viennent d'aucun audit, il n'y a rien vers quoi pointer, et inventer un lien
   pour éteindre l'avertissement serait une fausse déclaration.
2. *« AUDIT.md : aucun tableau de constats reconnu … le compte n'est pas 0, il est
   INCONNU »*. `journal-contrat.mjs` ne lit qu'un code de forme `[A-Z]{1,5}-\d+` ; les
   codes de cet audit — `P1`, `T2`, `S1`, `G1`, `B6`, `O1` — n'ont pas de tiret.
   Renuméroter fermerait l'angle mort et casserait tous les renvois existants (fiches,
   messages de commit déjà poussés) pour un gain d'affichage : **écarté le 2026-09-01**, et
   la décision est écrite en tête d'`AUDIT.md`. `INCONNU` est d'ailleurs le bon mot — il
   distingue « aucun constat ouvert » de « je ne sais pas lire ce document », ce qu'un
   « 0 ouvert » silencieux ne ferait pas.

## Vue d'ensemble

Outil de recherche pour annoter des bandes dessinées numérisées (corpus franco-belge). Aucune IA dans la boucle d'annotation : le travail interprétatif est 100 % humain ; les moteurs ML ne font que du **pré-remplissage éditable**. Auto-hébergé, traitement local, mono-utilisateur par défaut. **L'application n'authentifie personne** : elle fait confiance aux en-têtes d'identité posés par un proxy d'auth (Authelia), et seulement si `BD_AUTH_PROXY` déclare qu'il est bien devant — sans quoi tout acte reste anonyme (AUTH-1). Aucun secret en base : `utilisateur` (v22) n'est qu'un miroir d'affichage, et les groupes ne sont jamais stockés, relus dans `Remote-Groups` à chaque requête. **Elle LIT l'annuaire** (AUTH-6), pour composer la vue « 👥 Comptes et groupes » — et, depuis AUTH-12 puis COL-3, pour proposer des groupes et vérifier un nom à qui règle les accès d'une collection ou les membres d'un projet — et rien d'autre : lire pour COMPOSER n'est ni authentifier ni autoriser — `autorisation.py` n'atteint pas `annuaire.py` (un test le verrouille), aucune portée ne change selon ce qu'il rend, rien n'en est stocké, et le compte de service ne fait que lire. **Elle AUTORISE en revanche** (AUTH-2, v23) : le cloisonnement par collection est à elle, Authelia ne dit que « qui ». **Au-dessus des collections, un étage PROJET** (COL-3, v29) se nomme et se règle, et n'ouvre qu'UNE collection : sa collection de BASE (v31, D10), née avec lui, dont ses responsables sont propriétaires et où ses membres entrent au niveau que le projet a choisi — écriture, lecture, ou rien ; toutes ses autres collections gardent leur « Qui entre ». **Sous elles, un FONDS** (COL-3, v30) : tout album est la COPIE DE TRAVAIL d'un document qui appartient à l'instance, et une copie supprimée de sa dernière collection y est gardée, avec son travail. Voir `docs/hebergement-securite.md`.

Backend **Python 3.12 / FastAPI** — la couche API se découpe en `main.py` (montage, middlewares, export, et les blocs que les tests ÉPINGLENT), `socle.py` (le socle partagé) et `routes/` (un module par domaine, ARCH-1 ; cf. § Découpage) ; frontend **JavaScript/HTML/CSS vanilla** — aucun framework, **aucune étape de build**. On édite `static/*.js` et `templates/*.html` directement.

## Commandes

```bash
# Lancer (base + dossiers data créés au 1er démarrage)
uvicorn main:app --reload          # → http://127.0.0.1:8000 (API docs : /docs)

# Dépendances
pip install -r requirements.txt          # noyau (FastAPI, Pillow, httpx)
pip install -r requirements-dev.txt      # + pytest, playwright
pip install -r requirements-ocr.txt      # moteurs ML optionnels (bulles YOLOv8, EasyOCR)
pip install -r requirements-nlp.txt && python -m spacy download fr_core_news_sm  # NLP optionnel

# Kumiko (segmentation auto, optionnelle) — cloné à part, pas de requirements.txt
git clone https://github.com/njean42/kumiko.git lib/kumiko
pip install opencv-python-headless numpy requests
```

### Tests

**L'interpréteur qui fait foi est le `.venv` du dépôt, aligné sur les verrous** (tranché le
2026-09-16). Deux Pythons mesuraient ce dépôt sans le dire : le Python système, partagé avec
d'autres projets et qui ne peut donc pas suivre nos verrous, et le `.venv`, qui portait
`fastapi` 0.137 — la version qu'ARCH-2 plafonne. Les commandes ci-dessous se lancent donc
par `.venv\Scripts\python -m pytest …`, et un écart se répare au lieu de se déclarer :
`.venv\Scripts\python -m pip install -r requirements.lock -r requirements-dev.lock`
(`tests/test_ecart_venv_image.py` le signale).

```bash
pytest                       # suite par défaut (exclut e2e ; INCLUT le test `live` = serveur uvicorn en sous-processus)
pytest -m "not e2e and not live"   # sans le test d'intégration sous-processus — RÉPÉTER `not e2e`, cf. ci-dessous
pytest -m e2e                # E2E navigateur Playwright (nécessite : python -m playwright install chromium)
pytest tests/test_api.py::test_nom_du_test      # un seul test
pytest --cov=. --cov-report=term-missing        # couverture (dépend des moteurs optionnels installés)
```

**Un `-m` sur la ligne de commande ÉCRASE celui de `pytest.ini`, il ne s'y ajoute pas.**
`addopts` porte `-m "not e2e"` et se préfixe à la ligne ; le dernier `-m` gagne, donc
`pytest -m "not live"` RÉACTIVE les e2e. Mesuré le 2026-11-13 par `--collect-only` :
`pytest` → **3 523** tests · `pytest -m "not live"` → **4 747** (+1 225 e2e, dans un
Chromium) · `pytest -m "not e2e and not live"` → **3 522** (le 2026-09-07 : 810, 988 et
809). Cette page a documenté la forme fautive comme
un run PLUS PETIT, et l'erreur n'échoue jamais : elle rend seulement la passe très longue,
ce qui se lit comme de la lenteur et non comme un défaut. Elle a coûté une demi-heure de
processeur le jour où on l'a trouvée, sur une passe partie en arrière-plan que plus personne
ne regardait. Toute exclusion ajoutée doit donc RÉPÉTER `not e2e`.

- **Suite DANS l'image** (QA-5) : `docker build -f deploy/Dockerfile --target test -t bdediteur:suite . && docker run --rm bdediteur:suite`. Le venv local n'est PAS l'artefact livré — mesuré le 2026-08-27 : 451 tests verts en local, trois moteurs morts dans l'image le même jour. L'étape `runtime` reste sans outil de test.
- **E2E DANS l'image** (QA-5, 2026-09-09) : `docker build -f deploy/Dockerfile --target e2e -t bdediteur:e2e . && docker run --rm bdediteur:e2e` — 1 225 tests navigateur, **56 min sur quatre processus** (`pytest-xdist`, QA-7, mesuré le 2026-11-13 sur le poste ; `-e BD_E2E_PROCESSUS=0` les joue un par un, et ce sont 2 h 47 pour les 1 291 tests de `22580fc` ; 184 tests et ~23 min en septembre). Étape distincte parce qu'elle pèse **4,79 Go** contre 3,76 pour `test` : Playwright et son Chromium ne doivent toucher NI le livrable (`runtime` reste `FROM base`) NI la suite ordinaire. Elle a rapporté dès sa première passe un défaut invisible sur le poste — `/administration` débordait de 5 px à 320 px, la même chaîne n'ayant pas la même chasse d'une police à l'autre. **Vérifier l'IMAGE et non le code de retour** : sous un pilote `docker-container`, buildx sort 0 en laissant le résultat dans le cache, sans rien produire ; d'où `--load`.
- Le marqueur `e2e` est exclu par défaut via `pytest.ini` (`addopts = -m "not e2e"`).
- **Tests JS purs** (`static/lib/*.js`) : lancés par `tests/test_js_unit.py`, qui appelle `node --test tests/js/*.test.js`. Skippés proprement si Node absent. Pas de runner JS séparé.
- **Accessibilité** : `tests/test_e2e_a11y.py` (marqueur `e2e`) audite les 6 surfaces × thèmes (sombre/clair) via **axe-core** (WCAG 2.1 AA) et échoue à toute violation sérieuse/critique. axe est **vendu hors ligne** dans `tests/js/vendor/axe.min.js` (skip si absent — cf. son README).
- **`expect(…).to_have_text()` de Playwright lit AUSSI un élément caché** : il compare un texte, pas ce qui se voit. Une phrase qui ne doit se lire que dans UN état s'éprouve donc d'abord par `to_be_visible()`, sans quoi le test passe sur un bloc `hidden` qui porte déjà le bon texte. Trouvé le 2026-10-10 par un mutant qui survivait, pas par une relecture (`tests/test_e2e_projets.py`).
- Les tests des moteurs ML (Kumiko, bulles, OCR) et du NLP se **skippent automatiquement** si le moteur n'est pas installé (`requires_kumiko` / `requires_bulles` / `requires_ocr` dans `tests/conftest.py`). La couverture mesurée en dépend (les routes `/api/analyse/*` + correction de tokens ne sont pas encore couvertes — QA-3, livré ; cf. `docs/roadmap.md`).

## Architecture

### Les six surfaces (pages)

Routes HTML servies par `main.py`, chacune avec son fichier JS et son template, partageant `static/style.css` et `static/theme.js` (thèmes clair/sombre + contraste élevé + zoom UI, et nav transverse + skip-link injectés sur les 6 pages ; depuis COL-3, la même bande du haut dit le **projet courant** — cf. sous le tableau) :

| Route | Template | JS | Rôle |
|---|---|---|---|
| `/` | `index.html` | `viewer.js` | **Atelier** : modes Édition / Transcription / Navigation (le mode Annotation n'est plus depuis le basculement d'ANN-7 : la touche A et une adresse en `mode=annotation` mènent à la page Annotation, par le lien d'« Annoter ↗ »), arbre de structure, ShareDocs, deep-link. **Il ne crée plus d'albums** (COL-3, décision de Hugo du 2026-10-15) : un album se crée dans la Bibliothèque, qui demande sa collection — donc son projet, que le document garde comme origine ; créé ici, il tombait dans la collection de repli. L'Atelier importe des planches dans un album qui EXISTE et où l'on écrit (`ecrivable`) ; sans album où l'on écrit, le formulaire ShareDocs le dit et mène à la Bibliothèque. Le serveur le tient aussi : `POST /api/sharedocs/importer` refuse `nouvel_album` par un 422 nommé. **La liste *Album* est celle du PROJET COURANT** (COL-3, tranche 3), comme celle de la Bibliothèque, et suit un changement de projet ; un lien `/?album=<id>…` vers un album d'un autre projet qu'on lit fait basculer le projet courant (`BDProjet.basculeVers`). **Une liste *Collection* la précède** (UX-19, décisions de Hugo du 2026-10-21) : un `<select>` natif, les collections du projet courant qu'on lit — la base en tête, puis A → Z (`BDBiblio.trierCollections`) — et « Toutes les collections du projet », qui rend la liste d'avant ; la liste *Album* ne montre que les albums rangés dans la collection choisie (champ `collections` de `GET /api/albums`). Rien de choisi : la BASE si elle contient un album qu'on lit ; lue mais vide, « Toutes les collections du projet » (Hugo, 2026-10-21 : la v31 a donné à chaque projet existant une base neuve et vide) ; non lue, la première collection lue — une valeur déduite n'est jamais retenue. Un FILTRE de l'Atelier seul, pas une collection courante partagée : retenu projet par projet (stockage local, clé `bd-atelier-collection`, sous try/catch), et la Bibliothèque ne le lit pas. L'adresse le pose : `?collection=<id>`, que portent les liens ↗ des planches dans la fiche d'un album de la Bibliothèque (la collection d'où l'album a été ouvert), et l'album d'un lien, absent de la collection choisie, la fait passer à la première collection qui le contient — jamais un album ouvert hors de la liste. Un changement de collection qui change d'album passe par les gardes d'un changement d'album (CONC-3 : conflit ouvert, enregistrement en cours). La règle vit dans `static/lib/atelier.js` ; le formulaire ShareDocs propose toujours tous les albums du projet où l'on écrit |
| `/annotation` | `annotation.html` | `annotation.js` | **Annotation** (ANN-7, tranche 2 ; ANN-6, l'écran du relevé ; cadrage `docs/ann7-tranche2-cadrage.md`), entre l'Atelier et la Bibliothèque dans la nav (🖍️, groupe de l'Atelier). Trois colonnes de taille STABLE pendant le travail (Hugo, 2026-10-14 ; l'aide en infobulle, jamais en phrases) : la planche — une minicarte qui ne sert qu'à choisir une CASE — et son **Contexte** (locuteur, personnage d'une boîte, note : ce qui n'est pas du vocabulaire ; depuis le commit 8, le locuteur et la note s'y ÉCRIVENT sur un album où l'on écrit, le personnage d'une boîte aussi depuis le 2026-11-05) · la case agrandie (le dérivé de la planche recadré par la `viewBox` et découpé à la case, dans une boîte de hauteur constante ; une zone se choisit au clic, ou par la rangée « Zones de la case », son chemin au clavier ; le fond choisit la case ; des étiquettes à taille d'écran constante, le nom du personnage sur sa boîte) · la grille. Les listes *Collection* · *Album* · *Planche* sont celles du PROJET COURANT, et la collection est le filtre de l'Atelier (`lib/atelier.js`, même clé, même choix : on passe de l'un à l'autre sur la même planche) ; un lien vers un album d'un autre projet fait basculer (`BDProjet.basculeVers`). L'adresse : `?collection=&album=&planche=&region=` (la grille s'y ajoutera), qui l'emporte sur la mémoire de session (`lib/nav.js`) ; « Ouvrir dans l'Atelier ↗ » mène à la même zone, avec son retour. Une surface ordinaire, PAS un module montable (H7, 2026-10-27) : sa logique pure vit dans `static/lib/annotation.js` (`BDAnnotation`) — le rangement d'une planche en cases dans l'ordre de lecture (une région hors de toute case va à celle qui contient son centre, sinon à une case PSEUDO, la planche entière), les étiquettes, l'adresse, « Préparée », le Contexte, la grille et sa recherche, la désignation des mots, la pose, le parcours et « terminée ». Le jalon 1 (`docs/ann7-tranche2-cadrage.md`, « Le découpage ») est entier : la grille en lecture (onglets, plan, filtre, ligne du guide ; chaque rubrique de tête y porte la teinte de ses relevés : un filet sur toute sa hauteur, une pastille dans son titre), désigner des mots et poser les trois formes (le bandeau de CONC-3 à la place de la ligne du guide), le pied à deux lignes — « terminée » pour la grille ou la rubrique affichée (une PASSE, commune et signée), « Suivante », « à faire seulement », Ctrl+Entrée et Ctrl+Maj+Entrée —, le parcours DÉRIVÉ des cibles de la grille (une étape « la planche » sur une case pseudo ajoutée au besoin), les marques de la minicarte (terminée, doute ouvert) et Ctrl+Z (`static/lib/annulation.js`, commun avec l'Atelier). Un survol ne reprend la ligne du guide que si le pointeur a BOUGÉ : le focus qui fait défiler le plan émet un `mouseover` sous un pointeur immobile. Le jalon 2 commence (commit 5) : le DOUTE — « ? » sur une ligne de ce qui est posé, son formulaire dans la boîte du guide, à la même hauteur ; un second « ? » ajoute au fil — et la SYNTHÈSE, second onglet de la colonne de gauche (« Planche » · « Synthèse ») : *Relevés* (toute la planche par case, dans l'ordre de lecture, la case en cours marquée ; un clic ouvre le relevé), *À revoir* (doutes ouverts, avec leur fil, « Répondre » et la levée — « Garder », « Changer… » EN PLACE pour une entrée à variantes, sinon « retirez, puis posez l'autre » (H5), « Retirer » ; relevés à revoir, leurs causes en mots, ce qu'ils désignaient et « Rattacher aux mots désignés » ; à compléter et leur précision sur la ligne — leur valeur aussi, « choisissez une valeur », par un choix natif, comme sur la ligne de ce qui est posé ; doutes levés, par qui, quand, comment), *Décompte* (H6 : cette zone ou la planche, par grille, rubrique, entrée, variante, qualificatif, et « zones terminées n / N »). La Synthèse suit « Relevés : ▾ », sauf le Décompte. Un doute ou une réponse à moitié écrits retiennent la planche. Le serveur rend les doutes LEVÉS (`doutes_leves` de `GET /api/planches/{id}/releves`). Le commit 6 clôt le jalon 2 : DEUX ÉCRANS — « ⟳ Actualiser » dans la bande de la planche quand elle a changé ailleurs, ses régions comme ses relevés, passes et doutes (le signal de CONC-4, `lib/signal-planche.js`, commun avec l'Atelier) ; Actualiser garde la zone, les mots désignés, le doute et les réponses à moitié écrits ; un relevé retiré ailleurs quitte la page, et ce qui avait été écrit pour lui se dit dans le message. Les gardes d'un départ de la planche (`gardesDeSortie`) : un conflit ouvert attend son choix, une précision en vol part d'abord, un brouillon de doute ou de réponse retient la planche qu'on quitte. Le commit 7 corrige ce que la passe du jalon 1 a relevé : la boîte du guide se REPLIE (`aria-expanded`, retenu sur le poste, clé `bd-annotation-guide`) et la liste de ce qui est posé prend sa place — le doute et le bandeau du 409 la déplient d'office ; une grille qu'on ne fait que lire se voit éteinte et le dit au clic ; sur la minicarte, les zones se dessinent par-dessus les cadres des cases, si bien qu'un lien se désigne en cliquant une bulle, et la minicarte dit son rôle ; pendant « Désigner sur la planche », la consigne (« Désignez la zone liée » et « Annuler ») prend la place du titre au-dessus de la minicarte, dans la même cellule et à la même hauteur, sans rien couvrir de la planche (2026-11-02, ANN-6) — « Annuler » et Échap passent par une même fonction, qui rend le focus au bouton du lien, et Échap ne referme plus la feuille que la désignation a rendue ; un lien nomme la zone qu'il désigne ; le relevé de la PLANCHE se lit en bas de la liste de toute zone (Hugo, 2026-10-30) ; la liste suit « Porte sur », qui repart de chaque zone, et passe à la zone après la pose d'une entrée de toute la zone sur des mots désignés (Hugo, 2026-11-01) ; un passage se lit tel qu'il est transcrit. Et l'Atelier et la page Annotation partagent le LIEU — album, planche, zone — quand on passe de l'un à l'autre par la navigation (Hugo, 2026-10-30 ; `Nav.etatAvecLieu`, stockage de session, clé `bd-lieu`) ; une adresse explicite l'emporte toujours. Le jalon 3 commence (commit 8) : les trois restes de la passe des correctifs (le titre d'une entrée à variantes s'éteint en lecture ; une ligne de ce qui est posé garde sa hauteur pendant « Désigner sur la planche », ses gestes passant à la ligne au lieu d'écraser le libellé ; un lien vers une zone d'une AUTRE case nomme sa case, « c2 · b1 « … » ») et le CONTEXTE MODIFIABLE : le locuteur par le champ de l'Atelier, sorti dans `static/lib/champ-personnage.js` (lectures en vol, homonymes, ce que l'autre champ vient de créer), avec `personnage_vu` (CONC-4) ; la note, envoyée après le délai de frappe, à la sortie du champ et avant tout départ de la zone ou de la planche, avec `note_vue` (CONC-3), sa valeur vue tenue zone par zone. Un 409 ouvre le bandeau de la page dans la boîte du guide, comme pour un relevé — le champ en conflit, quel qu'il soit, prend avec lui l'encre d'alerte et dit « En attente de votre choix », sans rien déplacer —, et tant qu'un conflit attend, la note ne part pas ; Ctrl+Z défait ces gestes comme dans l'Atelier. Le commit 9 : TRACER UNE ZONE — un glissé dans la case agrandie (au-delà de quelques pixels d'écran ; le clic qui le termine ne choisit rien), puis « Détail d'image » ou « Texte hors bulle », rangé dans la case (sur la planche pour la case pseudo) ; le NOM d'un détail s'écrit dans le Contexte et sur l'image, la TRANSCRIPTION d'un texte hors bulle dans le Contexte, chacun avec `vu` (CONC-3) et le bandeau de la page ; « Supprimer cette zone », confirmé comme dans l'Atelier, sur les deux sortes que la page trace — détail, texte —, jamais sur une case, une bulle, un cartouche ou une boîte ; Ctrl+Z rend la zone ; une zone tracée se range en fin de sa case jusqu'au recalcul de l'ordre, comme toute région créée à la main. Le commit 11 : « Annoter ↗ », dans le panneau de la région de l'Atelier (`#btn-annoter`, `Nav.lienAnnotation`, le pendant d'« Ouvrir dans l'Atelier ↗ », retour compris ; pas dans sa bande des outils, dont le seuil est mesuré au pixel), mène à la zone courante ; depuis le basculement, le seul chemin de l'Atelier vers l'annotation (H2, I7). Le commit 12 : les ÉCRANS ÉTROITS et le DOIGT, aux formes de la maquette v3. Sous 75em, la planche, la Synthèse et le Contexte passent dans un TIROIR (« ☰ Planche et contexte », `#an-tiroir-planche`), fermé en `visibility: hidden`, qui ne ferme rien derrière lui ; sous 47,5em, la grille est une FEUILLE qui monte du bas (« Poser… ▴ », `#an-barre-poser`, qui dit ce sur quoi on poserait), le reste `inert` le temps qu'elle est là, ouverte d'office pour un conflit ou un doute ; sa hauteur se prend en `svh` (`--svh-visible`, repli `vh`), la fenêtre barres du navigateur affichées, qui ne bouge pas quand la barre se replie — en `vh`, sur un Galaxy couché, « Fermer ✕ » passait sous la barre d'état et le guide sous celle de Firefox (2026-11-02) ; dans une fenêtre étroite ET basse (30em ≤ largeur, hauteur ≤ 34em : un téléphone couché), elle passe en DEUX COLONNES, la grille à gauche, ce qui est posé et le guide à droite — empilée, la liste des entrées n'y avait que 8 px ; désigner un lien l'efface, ouvre le tiroir sur la minicarte, et rend tout ensuite. Le seuil reste au CSS : le script demande si la bascule est affichée (`enTiroir`, `enFeuille`), comme les tiroirs de l'Atelier. Là où un doigt existe (`any-pointer: coarse`), « Étendre » et « Ajouter un mot », deux MODES qui s'excluent (`BDAnnotation.motTouche`) ; au doigt un mot se désigne au `click`, pas au `pointerdown` : un toucher qui devient un défilement n'en produit pas. « Tracer une zone » (`#an-tracer`) arme le glissé au doigt (`touch-action: none`, sur le calque de la case et non sur sa boîte, où il privait de `click` le choix de la sorte) et, au clavier, pose un rectangle que les flèches déplacent et que Maj+flèches redimensionnent (`rectangleInitial`, `rectangleClavier`), Entrée le validant. Une fenêtre basse (`max-height: 50em`) resserre la page une fois pour toutes, et les rangées de la colonne de la case ne rétrécissent plus : un cadre défilant n'a pas de hauteur minimale automatique, si bien que `.an-zones` absorbait tout le manque de place (21 px à 720 de haut) ; c'est la colonne qui défile. Tablette et téléphone restent à jouer sur un vrai appareil (case d'`ANN-6`). Le commit 15 : une saisie en conflit vit dans le CONFLIT et non dans le champ (`S.conflit.saisie`), parce que le champ appartient à la zone affichée et que le bandeau suit d'une zone à l'autre (l'Atelier, lui, retient le changement de bulle) : au retour, le champ montre la saisie, retouchée comprise, et « Remplacer par la mienne » l'écrit, d'où que parte la réponse ; ce qu'un AUTRE conflit a retenu (`RETENUES` : une note, un nom, une transcription) revient de même au champ, et part quand il est réglé ; un 409 revenu sur une zone quittée ouvre le bandeau, qui nomme la zone, au lieu du toast qui perdait le texte, sans prendre le focus. Un contrôle redessiné garde le focus (`redessinerSansPerdreLeFocus`, partout où un bloc se redessine : il reconnaît le contrôle à sa balise et à ses `data-*`, sans en ajouter), et un contrôle parti avec son geste le rend là où le geste mène, jamais à `body` (`focusTombe`, `focusSurLaZone`). Le commit 17 ferme quatre voies de perte : changer de projet passe par les gardes d'un départ, demandées par le sélecteur de la bande AVANT d'écrire quoi que ce soit (`BDProjet.poserGardeDeDepart`, `verdictDeDepart` ; sans garde, les cinq autres surfaces choisissent aussitôt) ; le navigateur demande avant de quitter une page qui perdrait une saisie (`beforeunload`, `BDAnnotation.departPerdrait` : conflit, retenue, brouillon, note pas partie, champ sous les doigts — un envoi en vol n'en est pas une ; l'Atelier de même, tant qu'un conflit attend, Hugo, 2026-11-01) ; une précision écrite pendant un conflit est retenue comme une note, sous la clé du relevé, sans toast ni focus (`retenirPrecision`) ; un dessin de la liste n'envoie plus une précision à moitié tapée (`FOCUS.dessin`) : elle ne part que quand on quitte son champ, ou que sa ligne s'en va. Ctrl+Z qui mène à une autre planche et un projet changé dans un AUTRE onglet passent par les mêmes gardes (2026-11-01) : refusé, on reste, et la bande revient au projet montré, le projet retenu restant celui de l'autre onglet ; une précision déclare la version que sa frappe a vue (`vuePrecision`, sur le champ), et une relecture ne recouvre plus une écriture partie pendant qu'elle était en route (`ECRITS`). Le MODE LIBRE (maquette tranchée par Hugo le 2026-11-06) : la grille de travail du projet est le PREMIER onglet, « Mode libre » quel que soit son nom (`travail`), la page s'ouvrant sur la première autre grille active s'il y en a une ; un champ à lui, « + Nouvelle étiquette… » (`#an-creer`), crée et pose — « nom », « nom : valeur », « ; » entre plusieurs valeurs, chacune un `POST` et un Ctrl+Z —, et ce qu'Entrée fera flotte dessous ; une étiquette NEUVE tapée sur des mots désignés naît sur eux et la liste y reste, la ligne disant « sur les mots désignés » (tranché par Hugo le 2026-11-15 ; `optionsPorteSur` offre alors « des mots ») ; le filtre de cet onglet ne crée plus rien, celui d'une grille FERMÉE propose « Créer « … » dans Mode libre » sans changer d'onglet ; les valeurs d'une entrée « plusieurs » sont des puces qui se cochent (J3) ; « ✎ » remanie sur place (nom et valeurs, la définition, « + valeur », « ✓ enregistré » à droite du champ enregistré, Figer ou Rouvrir, Fusionner dans…, Passer dans une grille… — la grille et l'entrée d'arrivée, la table des valeurs, le bilan du serveur, « Passer », puis l'étiquette vidée proposée au retrait —, Retirer…), chaque geste offert ou éteint selon `remaniable`, l'état provisoire ou défini ne se lisant que là ; l'ordre, « À la main » (celui de la grille, par défaut) ou A → Z, retenu sur le poste (`bd-annotation-tri`), et « ↕ Ranger » (poignée ⠿, ↑ ↓, Ctrl+Z) ; « + » mène au champ, « / » au filtre ; une grille sans rubrique se lit sans « Sans rubrique » |
| `/recherche` | `recherche.html` | `recherche.js` | **Recherche** FTS5 (dialogues, notes, étiquettes, lemmes). Chaque résultat lit les relevés de sa zone EN LIGNE, « Mode libre : … · <grille> : … » (la grille de travail d'abord), et un clic sur l'un d'eux ou la liste « Porte… » (les grilles actives du projet courant) pose un filtre `porte=`, en puce, dans l'adresse et l'export CSV (ANN-7, tranché sur maquette le 2026-11-06 ; la règle dans `static/lib/porte.js`) |
| `/corpus` | `corpus.html` | `corpus.js` | **Bibliothèque** — depuis UX-20 (Hugo, sur maquette, 2026-11-02), **un catalogue** : trois surfaces séparées par une gouttière, les collections en RAIL à gauche, les albums au CENTRE, l'album en VOLET à droite, à 52 % de la zone centrale, qui resserre le catalogue sans le recouvrir ; une carte garde sa taille (10rem), seul leur nombre par rangée change, et l'album ouvert est ramené en vue. D'UX-18 restent le calque et les quatre onglets. Le fil de position, dans la bande d'outils (« Bibliothèque › Collection › Album › Copie », `BDBiblio.filDePosition`), donne son titre à la page ; les chiffres du corpus sont en tête du projet. Le rail : « Tout le projet » (« Tout ce que vous lisez » hors portée totale), puis le bloc **Collections** (celles du PROJET COURANT qu'on lit, la base d'abord, un petit bouton pour le tri A → Z ou récentes), chacune avec son niveau — propriétaire, écriture, lecture, « lecture · par le projet » pour ce que le responsable ne lit que par la 3c (`niveau_par_le_projet`) —, sous un filtre « Les miennes / Où j'écris / Tout » ; sur « Tout », trois sections, « Les vôtres / Où vous écrivez / Où vous lisez » ; une portée totale n'a ni filtre ni sections (`BDBiblio.sectionsCollections`). La **case FILTRE** les albums — la collection est un CALQUE posé sur le corpus ; deux cases ouvrent une **comparaison**, « dans l'une » ou « dans toutes » — et le **nom OUVRE** la collection sur son catalogue. Le catalogue d'une collection EST son onglet *Albums*. Il s'ouvre en GRILLE avec les couvertures (☰ Liste / ▦ Grille, retenu sur le poste, clé `bd-biblio-vue`) : les **albums du projet courant** (`BDProjet.albumsDuProjet`, sans les copies au fonds), une recherche, chaque album avec ses deux marques en mots, « lecture » et « à vous » (`a_moi`), et en liste la colonne « Vit dans », qui nomme toutes les collections lues, celle qu'on regarde en gras. **La couverture** est dérivée, sans geste : la première planche marquée paratexte, sinon la première planche (`couverture` de `GET /api/albums`, `database.sql_couverture_d_album`) ; l'écran en montre la **miniature** (`GET /api/planches/{id}/miniature`), jamais le dérivé, sur un aplat qui porte le titre, seul pour un album sans planche. **Une copie est repliée sous son original** : une pile et « ▸ n copies » (`BDBiblio.grouperCopies`) ; elle s'appelle « Votre copie » ou « Copie de <nom> », « Copie de travail » pour qui ne lit pas ce nom ; l'original lu mais hors de la vue revient éteint, « hors de cette collection » ; l'original qu'on ne lit pas n'est nommé ni situé nulle part (`copie_de` de `GET /api/albums`, `null` comme pour une source détruite). « + Créer une collection », sous la liste des collections, ouvre son champ au geste, dans le projet courant — là où le serveur dit qu'on peut créer (`collection_creable`, v36) ; ÉTEINT pour un membre que le réglage du projet n'y autorise pas (`aria-disabled`, focalisable, la raison en infobulle et dans `#col-creer-raison`, qui NOMME les responsables : `responsables` de `GET /api/projets`, rendu à tout membre du projet depuis la tranche 3c, pour dire aussi à qui part une demande d'effacement) ; absent pour qui n'est d'aucun projet, ou ne voit celui-ci que par une collection (COL-3, écran de la 3b, Hugo, 2026-10-25). La **fiche d'une collection** dit les droits en ACTES (`ecrivable`, `exportable`, `administrable`) et a **quatre onglets** — *Albums* (son catalogue et le **lot au-dessus de la sélection**), *Qui entre* (le module `static/lib/qui-entre.js` MONTÉ, avec `ajusterALaPlace` : il vit dans une colonne ; sa ligne d'ajout ne propose que les MEMBRES du projet qui n'entrent pas encore, comptes et groupes, et « Quelqu'un manque ? » dit qui les fait entrer — le lien vers la fiche du projet à qui le gère, l'invitation dans un bac à sable, sinon ses responsables nommés : COL-3, tranche 3c, F2), *Description* et *Diffusion et dépôt* (lecture d'abord, « Modifier » au geste ; « Supprimer la collection… » à part). Aucun onglet ne porte de garde : chaque BLOC pose sa question (« Exporter : droit manquant »). La **fiche d'un album** s'ouvre dans le volet (« Fermer ✕ » rend le focus à sa carte) : le genre au-dessus du nom (« Album », « Album · copie de travail »), ses droits en actes (l'union de ses collections, `BDBiblio.actesAlbum`), ✎ et ✓ à portée de main et les gestes rares sous « Autres gestes » (un clic de plus, à revoir avec Hugo), chaque bloc dans sa boîte ; *Sur les collections* (sorti de la modale ; COL-3, tranche 3a : une case par collection du projet de l'ALBUM qu'on lit, `BDProjet.pourRanger`, offerte sur les seules collections `ecrivable` — COCHER = rejoindre, fait ou DEMANDÉ, la case passant alors indéterminée « demandé », lu dans `rejoindre_demande` ; DÉCOCHER = supprimer de la collection, avec les mots de « Supprimer… » —, qui remplace le ✕ et « + Ranger ici »), « Ce document », l'original et ses copies qu'on lit (`BDBiblio.versionsDuDocument`), les planches — leurs gestes en émojis APRÈS le nom, la validation en UN bouton qui porte son état (`aria-pressed`) —, le lot sur les planches cochées, et **« ⤓ Importer des planches… »** (UX-11), offert si l'album est `ecrivable` (la question exacte de la route) : un sélecteur multiple (`#bi-import-fichiers`, dans le gabarit, HORS de la fiche que chaque geste redessine), les fichiers envoyés UN PAR UN par la route de l'Atelier, `POST /api/albums/{id}/import`, dans l'ordre de leurs NOMS, « n sur N » puis un bilan qui dit quel fichier est devenu quelle planche et nomme chaque fichier refusé, en mots, sans arrêter les suivants — seul un refus qui porte sur l'album (401, 403, 404) arrête la série ; la logique dans `static/lib/import-planches.js`. À qui écrit dans l'album, l'ordre des planches se change (UX-11, 2026-10-22) : ↑ ↓ sur chaque ligne, ⇈ ⇊ pour l'envoyer tout en haut ou tout en bas (Hugo, 2026-11-26), et « ⇅ Ranger par nom de fichier », qui confirme d'abord ; le nom du fichier d'origine se lit au survol d'une ligne (`nom_fichier_origine`). Les droits d'un album sont l'**union** de ceux de ses collections (`BDBiblio.droitsAlbum`), jamais ceux de la collection d'où l'on vient. La modale `#album-modal` reste, pour les métadonnées et les contributions. Sous une fiche étroite, les tableaux passent en **cartes** (requête de conteneur `lf-fiche`). À l'étroit, le seuil suit la largeur de la zone (requêtes de conteneur `corps`, zoom d'interface compris) : sous 60em le volet prend la place du catalogue, sous 46em une liste *Collection* remplace le rail, que « Collections… » rouvre ; proposition de la maquette, que Hugo tranchera sur l'écran codé. **L'objet ouvert est dans l'adresse** : `?collection=<id>` (sur « Qui entre » si rien d'autre n'est nommé : c'est la cible des liens de l'Administration), `&onglet=`, `?album=<id>`, qui ouvre le volet à côté de la collection nommée, sur son catalogue, et `&groupe=<nom>` présélectionne ce groupe s'il est membre du projet — sinon la ligne d'ajout dit qu'il n'en est pas (Hugo, 2026-11-03) ; une collection ou un album d'un autre projet fait basculer (`BDProjet.basculeVers`). La logique pure — calque, tri, droits, actes, comparaison, adresse — vit dans `static/lib/bibliotheque.js`. Les libellés disent « que vous lisez » : le total du projet ne se dit qu'à une portée totale (« 404, jamais 403 »). Des filtres d'ÉCRAN, pas des gardes. **« Supprimer… »** (COL-3, tranche 2) : UN bouton, offert à qui écrit dans l'album ou peut l'effacer sans y écrire (`effacable`, `BDSuppression.offrir`) (dans sa fiche, sous « Autres gestes » : une carte du catalogue n'en porte aucun), qui ouvre le panneau à DEUX réponses — supprimer de la collection (un bouton par collection où l'on écrit ; c'était la dernière, la copie part au fonds), ou définitivement (tout de suite si `destructible`, sinon une DEMANDE, motif et certification obligatoires) ; ses mots viennent de `static/lib/suppression.js`. Une demande en attente se lit sur l'album (« suppression demandée par … », le nom seulement pour qui le serveur le rend). La corbeille d'une planche ouvre SON panneau (`#planche-modal`, tranche 3c, F5 ; Hugo, sur maquette, 2026-11-02) : supprimer tout de suite là où l'album se supprime sans demande (`destructible`), sinon DEMANDER (`suppression_planche`, motif et certification) ; la ligne d'une planche dit « suppression demandée » ou « repartir demandé » (`BDSuppression.pastillePlanche`). **Les gestes de la tranche 3a de COL-3** (Hugo, sur maquette, 2026-10-17) : « + Prendre du fonds… » au responsable et à l'administrateur SEULEMENT (`gerable`, D3), en tête de la fiche du projet (vers la base) et dans l'onglet Albums d'une collection (vers elle) — les notices cherchées au serveur (`GET /api/fonds/notices`, 25 par page), cochées, une destination (la base en tête), un motif hors portée totale, la réponse document par document ; « + Prendre dans le projet… » à qui écrit dans la collection — « Rejoindre » et « Copie vierge » sur chaque album du projet qu'on lit, la réponse écrite sur place (`repondra`). **L'écran de la tranche 3b** (Hugo, sur maquette, 2026-10-25) : « Copie vierge » devient **« Copie… »**, qui déplie SOUS la ligne l'échelle des cinq crans en TABLEAU — une radio par cran, ce qu'il AJOUTE en nombres, une ligne grise quand la source n'a pas ce travail, lus dans UN aperçu au cran le plus haut (`GET /api/albums/{id}/amorcer/apercu`) ; « Images seules » cochée est la copie vierge d'avant ; au cran des annotations, ce qui RESTE (compté) et les fiches de personnage qui deviennent lisibles ; « Copier … » ou « Demander » (`zero`, ou `amorcer` et son cran). « + Prendre du fonds… » porte un cran PAR notice (`select[data-notice-cran]`, éteint tant qu'elle n'est pas cochée ; « Images seules » = l'entrée de la 3a, au-dessus une demande d'en partir ENTRE DEUX PROJETS qui se lit « demandé », au bit près ; pas à la portée totale, à trancher). Le bloc ⚑ reçoit aussi les demandes d'EN PARTIR dans le projet (l'aperçu, « Accepter : copier dans « … » »). **« À répondre »** (COL-3, tranche 3c ; Hugo, sur maquette, 2026-11-02) : une entrée du rail, sous « Tout le projet » (`#cat-arepondre`, « ⚑ n » ce à quoi l'on peut répondre), ouvre au centre ce que le RESPONSABLE reçoit, en deux blocs — les demandes d'EFFACEMENT (`GET /api/projets/{id}/demandes-d-effacement` : supprimer un document ou une planche, repartir de zéro ; une couleur par genre, « qui perd quoi » déplié, une dernière copie lue éteinte, « Dernière copie : un administrateur répond ») et les demandes d'en partir venues d'un AUTRE projet (`#bi-e7-zone`, `GET /api/projets/{id}/demandes-recues` : « Depuis quelle copie », les trop peu travaillées éteintes, l'aperçu, « Accepter : copier depuis « … » »), où mènent les rappels « n demandes d'effacement » et « n demandes d'en partir » de la bande d'outils. Une ligne d'effacement se dessine par `BDEchelle.htmlDemandeEffacement`, que l'Administration monte aussi en tête de la fiche du projet (⚑ sur sa ligne). Dans la fiche d'un album : **« Repartir de zéro… »** (à qui écrit, ou peut effacer sans écrire : `effacable`) et ↺ sur chaque planche ouvrent le panneau `#repartir-modal` (« Revenir… », « Part » lus dans `GET /api/albums/{id}/repartir/apercu`, « qui perd quoi », faire ou DEMANDER ; une planche se demande comme l'album depuis la tranche 3c, F5) ; **« Retirer du projet… »** (à qui gère le projet de l'album, `gerable`) ouvre `#retirer-modal` (`…/retirer-du-projet/apercu`, un motif facultatif) ; « Supprimer… » dit le CHEMIN réel (`BDEchelle.pouvoir` : responsable du projet, propriétaire de toutes ses collections, administrateur, son bac à sable — court, la règle en infobulle ⓘ, mots tranchés par Hugo sur maquette le 2026-11-02), À QUI part une demande (« La demande part à <nom>, responsable du projet », `BDEchelle.partA` ; un administrateur pour la dernière copie ou un projet sans responsable) et, quand on efface le travail d'autres, « qui perd quoi » (`GET /api/albums/{id}/travail-des-autres`, un tableau) — la DERNIÈRE copie (`derniere_copie`) se demande, et le dit ; la puce « repartie de … le … » (`repartie`) et « copie · jusqu'à … » (`copie_cran`). En tête de l'onglet Albums, chez qui administre une collection quittée, l'avis « « … » a été retiré du projet par … », jusqu'à « Vu » (`…/retraits`). Les mots — l'échelle, la part, qui perd quoi, le chemin, les puces — vivent dans `static/lib/echelle.js`. Les demandes de rejoindre reçues (`GET /api/collections/{id}/demandes`, `repondable`, jamais lues sous une portée totale, qui répond dans « À faire ») : la marque ⚑ sur la collection, la pastille de l'onglet Albums, le bloc ⚑ « Accepter / Refuser » en tête de l'onglet, le compteur dans la bande d'outils (`#bi-rappels`), rien dans la bande du haut ; le rappel des demandes au fonds du responsable y mène à la fiche du projet. « + Nouvel album » présélectionne la base, sauf depuis une collection ouverte. « Supprimer… » d'une copie qui a une sœur dit que ses images restent (`soeur`). Ce qui se décide (offrir, destination, mots d'une réponse) vit dans `static/lib/bibliotheque.js` |
| `/exploration` | `exploration.html` | `exploration.js` | **Exploration** linguistique du corpus — 4 vues : distribution (fréquences), **concordance KWIC** (aligné/liste, deep-link Atelier), **croisement 2D** (tableau de contingence facette×facette, heatmap, cellule→concordance), comparaison A/B ; + panneaux **🎯 Accord** (modèle↔humain) et **👥 Inter** (inter-annotateurs) |
| `/administration` | `administration.html` | `administration.js` | **Administration** (UX-10) : ce qui porte sur l'INSTANCE et non sur un album. **UNE page à cinq VUES adressables** (`?vue=afaire|fonds|projets|comptes|instance`, COL-3, décision de Hugo du 2026-10-16 sur maquette) et non cinq pages : un menu de vues dans la bande d'outils, chaque lien levé seulement si SA vue a répondu ; une vue masque les blocs des autres par la classe `hors-vue`, jamais par `hidden`, que chaque bloc garde pour son autorisation. **L'ouverture** : la vue que nomme l'adresse — `?compte=…`/`?axe=…` ouvrent « Comptes et groupes », `?document=…` le fonds — ; sinon **À faire** dès que quelque chose attend ; sinon la DERNIÈRE vue consultée (stockage local `bd-admin-vue`, sous try/catch) ; sinon « Comptes et groupes ». Elle TRAVERSE les projets : elle ne lit pas le projet courant. **À faire** : les demandes de CINQ genres (COL-3, écran de la 3a) — supprimer un document, supprimer un projet, l'entrée de documents, rejoindre un travail, rendre une copie gardée —, et depuis l'écran de la 3b (Hugo, 2026-10-25) deux tranches de plus — « En partir d'un travail » (VERTE, les deux genres d'en partir : l'aperçu, et entre deux projets « Depuis quelle copie ») et « Repartir de zéro » (ROSE : ce qui part, ce que d'autres que le demandeur y ont fait, « Repartir de … » confirmé / « Garder ») ; une demande consentie dit qui elle ATTEND (`attend`, `sources[].responsables`) ou « aucun responsable ne tient ce travail : à vous » —, la plus ancienne d'abord, une couleur de tranche par genre, auxquelles on RÉPOND SUR PLACE — la ligne se déplie, chaque genre avec SES boutons (« Détruire » / « Garder » pour un document seulement ; « Tout accepter (n) » / « Refuser le reste » et document par document pour une entrée ; « Accepter : ranger aussi dans … » / « Refuser » ; « Rendre à … » / « Garder au fonds »), mots de `static/lib/suppression.js` — ; puis les accès à régler (les signaux d'« À regarder », hors les comptes jamais venus, repliés « à titre d'information ») ; puis l'instance (un référent absent ou injoignable). Elle n'a aucune route : elle lit ce que les blocs qui la nourrissent ont lu, et se lève si l'un d'eux a répondu. **Fonds** (🗄️, COL-3, tranche 2) : une LISTE et une FICHE — on cherche par titre, série ou auteur, par état (demandé, appelé par personne, copie gardée), par projet et par qui l'a importé, la liste n'en dessinant que 400 à la fois ; la fiche dit d'où vient le document, où il est employé, ses « Copies de travail · n » (qui a créé chacune, « notice divergente » quand deux disent deux titres — D7 —, le retour qui attend ; filtre « Plusieurs copies »), « Prendre dans… » (l'administrateur prend une copie vierge pour une collection, groupées par projet, la base en tête), « Rendre » une copie gardée à une collection de son projet, « Détruire » ce que personne n'appelle, et MÈNE à « À faire » pour une demande ; « + Importer au fonds » s'ouvre dans la fiche. Le bloc ne se lève que si `GET /api/fonds` répond : la portée totale seule. **Projets** (🗂️, COL-3 : une LISTE et une FICHE des projets qu'on RÈGLE — la liste se filtre par nom, et chaque ligne dit son nombre de collections et ce qui attend : « sans responsable » (`sans_responsable`, rendu à qui gère ; jamais pour le projet de repli) ou « suppression demandée » ; la fiche ouverte vit dans l'adresse, `?projet=…` ; la fiche dit pourquoi le projet existe, « Qui y entre », celles de ses collections qu'on lit ; créer (« + Nouveau projet », qui s'ouvre dans la fiche), renommer, décrire et justifier, supprimer s'y offrent à qui DÉCIDE des projets ; à qui n'en règle aucun, une phrase dit pourquoi rien ne lui est montré ; le responsable y DEMANDE la suppression de son projet, motif à l'appui ; et, depuis l'écran de la 3a, « Ce que la base ouvre aux membres », « Au fonds · n demandes » et « Copies gardées au fonds · n » avec « Demander à la rendre… » ; depuis l'écran de la 3b (Hugo, 2026-10-25), sous la liste des collections, la case « Les membres peuvent créer des collections » (`membres_creent_collections`, `PUT …/creation-de-collections`), en tête de la fiche le bloc « Demandes d'en partir » (⚑ sur la ligne du projet dans la liste), dans « Au fonds » les demandes d'en partir entre deux projets (« En partir : « … », jusqu'au … → « … » », leur état, jamais le projet source) et sous « Copies gardées » « retiré du projet par … » ; depuis COL-4, à qui DÉCIDE des projets, un axe « Projets · n / Bacs à sable · n » — la forme des axes de « Comptes et groupes » —, la liste des bacs à sable par login (`GET /api/projets?bacs_a_sable=1`), filtre, tri A → Z ou récents d'abord, « ouvert le JJ/MM » par ligne et la date d'effacement UNE fois en tête, leur fiche — propriétaire (lien vers sa fiche de compte), « Ouvert », « S'efface », « Vous n'y entrez pas. Pour aider <login>, faites-vous inviter. » —, aucun geste d'effacement, et dans l'adresse `?bacs&bac=…` ; un bac à sable n'est jamais dans la liste des projets qu'on règle, le sien compris). **Comptes et groupes** (👥, AUTH-12, qui remplace la vue des comptes d'AUTH-7 : une liste et une fiche, axes Comptes · Groupes · Collections, « À regarder » en tête ; il LIT l'annuaire par `GET /api/comptes-et-groupes`, et ne modifie que deux choses : la nature d'un compte, et — dans la fiche d'une collection — **Qui entre**, le module de la Bibliothèque MONTÉ une seconde fois (UX-16) ; ce qu'il peut y régler se demande au serveur collection par collection (`administrable`, dans `GET /api/collections`), jamais parce que la vue est réservée. « Décrire dans la Bibliothèque » y mène, dans le même onglet (UX-16, décision de Hugo du 2026-10-21), pour ce que la collection EST ; une demande de suppression y figure aussi, et son signal mène à « À faire »). **Instance** : 🏷️ Version servie (INFRA-10, réservé aux administrateurs), 📇 Référent de l'instance, 🩺 Moteurs (SANTE-1, ouverts à tous). **Le gabarit liste-et-fiche est celui de l'Administration** (`UX-18`) : les règles `lf-` de `static/style.css`, nées des règles `cg-` de « Comptes et groupes » et généralisées le 2026-10-16 — le fonds les reprend ; les classes `cg-` restent dans le balisage comme prises du code et des tests. La Bibliothèque l'a quitté pour son catalogue (`UX-20`, arbitrage de Hugo du 2026-11-02) : elle garde les éléments de fiche `lf-` et ses tableaux en cartes, pas la disposition. Aucune garde d'écran : chaque bloc pose sa propre question d'autorisation, jamais le contenant (leçon AUTH-4) |

**Un panneau va là où la question se pose** (UX-16, tranché par Hugo le 2026-09-23, monté
deux fois le 2026-10-10). « Qui entre » a DEUX publics, et c'est pourquoi il a déménagé deux
fois en treize jours sans jamais être à sa place : le propriétaire part de son corpus et fait
entrer quelqu'un dans la foulée ; l'administrateur part d'une personne ou d'un groupe et
règle ce que cela ouvre. Quel que soit l'endroit UNIQUE retenu, l'autre traversait deux
écrans. Le panneau est donc monté deux fois — dans l'onglet « Qui entre » de la fiche d'une
collection de la Bibliothèque, et dans la fiche d'une collection de « 👥 Comptes et groupes »
— et ÉCRIT une
seule (`static/lib/qui-entre.js`, cf. les modules montables ci-dessous). **L'Administration
garde la vue TRANSVERSE** — qui a accès à quoi, à travers toutes les collections et tous les
comptes —, et **un second public se sert par un second montage, pas par un déménagement.**
Ce qui n'a qu'UN public ne se monte qu'une fois : la description d'une collection, sa
diffusion, son référent et ses exports restent dans la Bibliothèque, avec les albums qu'elle
range — les en sortir en y laissant la gouvernance d'un album couperait entre deux objets de
même nature. Avant de déplacer un panneau, la question à poser est donc : *qui d'autre se la
pose, et d'où part-il ?* Un propriétaire qui n'administre rien n'a toujours aucune raison
d'ouvrir l'Administration : c'est l'argument qui avait fait pencher pour la Bibliothèque le
2026-09-17, et le second montage le garde entier.

**« Atelier » et « Visionneuse » désignent la MÊME page, `/`.** L'écran dit *Atelier*
(`static/theme.js`), et c'est le nom retenu ici comme dans `docs/guide-utilisateur.md` :
celui qu'on lit à l'écran prime sur celui des notes. Aligné le 2026-09-07 sur ce fichier et
`README.md` seulement — les fiches de `pilotage/` et les notes de `docs/` antérieures
disent encore *Visionneuse*, et on ne les réécrit pas : ce sont des traces DATÉES, et leur
faire dire aujourd'hui ce qu'elles ne disaient pas serait la seule chose pire que le double
nom. Si vous croisez l'un ou l'autre mot, c'est la même surface.

**La bande du haut dit dans quel PROJET on travaille, sur les six surfaces** (COL-3,
2026-10-10 ; `buildProjet` dans `static/theme.js`, source unique comme la navigation).
« Projet » puis le nom seul quand on n'en voit qu'un, un `<select>` NATIF dès deux — pas un
menu à `aria-expanded`, qui entrerait dans l'inventaire des repliables que la mesure de
reflow exige ouverts — et rien du tout sans projet à nommer. Elle ne dépend pas de la
pastille d'identité : en mono-poste il n'y a personne à nommer, et il y a un projet.
`GET /api/projets` est demandé une fois par page et partagé (`window.BDProjets`). **Le
projet COURANT n'existe pas pour le serveur** : le navigateur le retient (stockage local,
clé `bd-projet`, toute lecture sous try/catch), jamais l'adresse — un lien envoyé ne le
porte pas, deux onglets le partagent. Il borne la Bibliothèque, les listes *Collection* et
*Album* de l'Atelier (tranche 3, UX-19) et celles de la page Annotation (ANN-7, tranche 2) ; la Recherche et l'Exploration affichent son nom et traversent
encore les projets. Deux rencontres avec l'adresse, une règle (`BDProjet.basculeVers`) :
`/corpus?collection=<id>` et `/?album=<id>…` d'un AUTRE projet le font basculer, sans
quoi le lien ouvrirait une liste où sa collection ou son album n'est pas. Le nom ne se coupe pas —
ni ellipse, ni passage à la ligne : il est borné à la SOURCE
(`database.LONGUEUR_NOM_PROJET`, fixé par la mesure de cette bande à 320 px et à grande
police).

**« Mon bac à sable » et sa LIGNE, sur les six surfaces** (COL-4, écran tranché par Hugo sur
maquette le 2026-10-24 ; `static/bac-a-sable.js`, un script de surface PARTAGÉ, chargé par
les six gabarits avant le script de la page — ses règles dans `static/lib/bac-a-sable.js`,
`BDBac`, testé sous Node). Le bouton « Mon bac à sable » naît à TROIS places, à qui le serveur
l'ouvrirait (`bac_a_sable_ouvrable`, dans `GET /api/moi`) et tant qu'il n'en a pas : dans la
bande, à côté du projet ; dans le bandeau de portée vide, à droite, visible sans déplier (« En
attendant : ») — `theme.js` lui donne l'identifiant `#portee-vide` et prévient
(`bd:portee-vide`) ; dans la page vide, à qui n'a AUCUN projet (`BDBacEcran.gestePageVide`,
sous `#stage-empty` dans l'Atelier, en carte dans la fiche du projet de la Bibliothèque).
Jamais dans le menu du compte. Après le clic, l'Atelier sur la planche du rôle `pas-a-pas`.
Quand le projet courant est un bac à sable, une RANGÉE RAYÉE est la dernière de la bande
(`#bac-ligne`) : le nom (l'aide en infobulle), « s'efface lundi 26 octobre à 4 h » (heure de
Paris, lue dans `efface_le`), au propriétaire « n / 50 planches importées » (encre d'alerte au
plafond), puis « Inviter… (n) » et « Remettre à neuf… », ou « Quitter… » à l'invité — et le
bandeau de portée vide se MASQUE (`hidden`, que `#body:has(> .portee-vide:not([hidden]))`
respecte), pour revenir hors du bac. Sur la Recherche et l'Exploration, qui ne voient pas le
bac à sable, une PHRASE se pose au-dessus des résultats, juste avant l'élément que leur
gabarit marque `data-bac-hors-recherche` (`#bac-hors-recherche`, Hugo, 2026-10-24) :
« Votre bac à sable n'est ni cherché ni exploré : on y voit le corpus de vos autres
projets. », « Ce bac à sable… » chez un invité (`BDBac.horsRecherche`) — une ligne d'encre
discrète, sans fond ni geste, ni masquable ni repliable, qui tient lieu de liste vide à
l'arrivant ; hors d'un bac à sable elle n'existe pas. Les trois dialogues vivent dans un voile à lui
(`#bac-modal`, `BDDialog`) ; « Inviter… » y MONTE « Qui y entre » (`membres-projet.js`, mode
`bacASable`). L'effacement du lundi se dit à la requête suivante : un 404 d'`apiGet`/`apiSend`
est SIGNALÉ (`bd:introuvable`, `common.js`), le script relit la liste des projets, garde le
message pour la page suivante et repart sans l'adresse ; d'une page à l'autre, les bacs vus
sont retenus (stockage local `bd-bacs-a-sable`, RANGÉ PAR LOGIN : deux comptes se succèdent sur un navigateur, et le souvenir de l'un annonçait à l'autre un faux effacement ou une invitation qui n'était pas la sienne) et celui qui manque se dit une fois. Le bandeau de portée vide naît caché quand ce script est là, et se montre une fois la question tranchée. Après « Remettre à neuf », l'Atelier repart sur la planche du parcours, les autres surfaces restent sur place (Hugo, 2026-10-24). La rayure a son jeton, `--bac-rayure` (le voile de survol, plus discret en contraste élevé sombre, où l'encre d'alerte tombait à 4,28:1) ; axe ne mesurant pas un fond en dégradé, un test e2e calcule le contraste de chaque encre de la ligne sur les deux teintes, dans les quatre thèmes. L'axe « Bacs à sable » de l'Administration ne paraît que là où un bac à sable peut exister (une identité, ou des bacs déjà là) : jamais en mono-poste.

`static/lib/` contient des modules **UMD réutilisables et testés sous Node** (pas d'accès DOM au chargement) : `common.js` (helpers partagés par les SIX surfaces — `$`, `apiGet`, `apiSend`, `escapeHtml`/`esc`, `toast` — exposés en globals pour que les appels nus restent inchangés, et require()-ables par les tests), `nav.js` (navigation/round-trip entre surfaces, et le LIEU — album, planche, zone — que l'Atelier et la page Annotation se partagent dans un onglet), `dialog.js` (modale accessible : piège à focus, Échap, retour du focus), `sante.js` (état affiché des moteurs, SANTE-1 : le croisement présent/éprouvé × absent/en panne, et le bilan d'une épreuve) et `projet.js` (le projet COURANT, COL-3 : lequel choisir parmi ceux qu'on peut nommer — celui qu'on avait retenu s'il est encore visible, sinon le repli —, le stockage local qui peut manquer, les collections d'un projet ; chargé par les six gabarits, lu par la bande du haut, par la Bibliothèque, par l'Atelier et par la page Annotation pour que tous désignent le même) et `atelier.js` (UX-19 : le filtre de collection de l'Atelier — le défaut sur la base, le choix retenu projet par projet, l'adresse qui l'emporte, l'album d'un lien qui fait changer de collection ; chargé par l'Atelier et par la page Annotation, qui partagent le même choix, avec `bibliotheque.js` dont il emprunte l'ordre des collections) et `annotation.js` (ANN-7, tranche 2 : la logique de la page Annotation — le rangement d'une planche en cases et en zones dans l'ordre de lecture, les étiquettes, l'adresse et le lien vers l'Atelier, la taille d'une étiquette à l'écran, « Préparée », le Contexte et ce qui s'y écrit, la recherche dans la grille, la désignation, au doigt comme à la souris, la cible et le geste d'une pose, les couloirs, le parcours et « terminée », le rectangle d'un tracé, à la souris comme au clavier, et ce qu'une zone dit sur l'image, les causes d'un état en mots, « À revoir », les relevés de la planche par case, le décompte et « zones terminées », et le mode libre — la saisie, ce qu'Entrée fera, les gestes offerts, le tri, les déplacements ; chargé par la page Annotation, par l'Atelier pour le rectangle de « ✎ Tracer », UX-6, et par l'Administration pour l'aperçu du formulaire d'une grille, ANN-7) et `annulation.js` (ANN-7, tranche 2 : la partie COMMUNE de Ctrl+Z, sortie de `viewer.js` — l'appel, le message lent du premier appel, « Annulé : … » et ce qui n'a pas été rendu, le refus de CONC-3 et « Passer ce geste », le raccourci hors d'un champ ; chaque surface rafraîchit ce qu'elle montre ; chargé par l'Atelier et la page Annotation, après `conflit.js`) et `champ-personnage.js` (ANN-7, tranche 2, commit 8 : le champ « personnage » de l'Atelier, sorti de `viewer.js` sans changer son comportement — la liste qui ne vaut que pour la saisie qui l'a lue, Entrée qui relit le registre avant de décider, les homonymes à départager, ce que l'autre champ vient de créer, le geste qui vaut pour la zone où il est fait ; ce qu'on fait du choix reste à chaque surface ; chargé par la page Annotation seule depuis le basculement, après `propositions.js`) et `suppression.js` (COL-3, tranche 2 : les MOTS des deux réponses à « Supprimer… » et du fonds — ce que devient le travail, effacer ou demander, la certification, ce que d'autres ont fait sous une demande, les dates SQLite lues comme de l'UTC ; chargé par la Bibliothèque et l'Administration. Il ne déduit aucun droit : il dit ce que le serveur a décidé album par album) et `echelle.js` (COL-3, écran de la 3b : l'ÉCHELLE des crans — ses mots, mesurés contre `database.CRANS` par `tests/test_echelle_ecran.py` —, ce qu'un cran ajoute, ce qu'un retour efface, « qui perd quoi », le CHEMIN par lequel on efface sans demander, « Depuis quelle copie », les puces et l'avis de retrait ; trois fragments que les deux écrans dessinent pareil, échappés ici ; chargé avant `suppression.js`, qui lui emprunte ses mots à l'appel) et `bac-a-sable.js` (COL-4 : ce que l'écran du bac à sable DÉCIDE — qui se voit offrir « Mon bac à sable » et où, la date d'effacement en heure de Paris quel que soit le fuseau du poste, le plafond et l'import éteint, ce qui part et ce qui revient à la remise à neuf, le message d'un bac à sable disparu, la liste de l'Administration, la phrase de la Recherche et de l'Exploration ; chargé par les six gabarits, avec le script partagé `static/bac-a-sable.js` qui le dessine) et `porte.js` (ANN-7, le mode libre : les relevés d'un résultat de la Recherche mis en ligne, le surlignage sans accents, la liste « Porte… » et ses filtres dans l'adresse ; chargé par la Recherche). Un module y entre pour une PROPRIÉTÉ — logique pure, donc vérifiable par table de vérité — et non parce qu'il serait partagé : `sante.js` ne sert qu'à la page d'Administration, et il est là parce qu'un test lisant le source de la surface déclarait sa règle couverte sans l'être (mesuré). Leur logique pure est verrouillée par `tests/js/*.test.js`. **Ne pas redupliquer ces helpers dans un fichier de surface** : c'était le constat « duplication frontend » de l'audit de juin, et `common.js` est ce qui l'a fermé.

**Un module MONTABLE est la seconde sorte de module de `static/lib/`** (UX-16, 2026-10-07). `qui-entre.js` est le premier, et la convention s'écrit ici pour que le suivant s'y range au lieu d'en inventer une (`SHARE-2`, `UX-17`). Il y entre pour une autre PROPRIÉTÉ que la logique pure : un même panneau a deux publics, et un second public se sert par un second montage, pas par un déménagement — ce panneau-là en avait subi deux en treize jours. Cinq règles, chacune née d'une couture mesurée :

- **Aucun accès au document au chargement** : ni `document`, ni `window.matchMedia`, ni l'adresse. Il se charge sous Node, et un test le dit après avoir vérifié que ces globales sont ABSENTES.
- **`monter(cible, options) → { rafraichir, demonter }`**, plus ce que l'hôte doit pouvoir demander sans connaître le balisage (`focaliser`). La cible est une section VIDE de l'hôte, **déjà dans le document** — hors de lui, le montage passerait pour mort dès sa naissance, et `monter` lève plutôt que de se taire. Le module l'**investit** — elle DEVIENT sa partie, il n'y loge pas une enveloppe de plus — et `demonter` la rend vide. Monter deux fois au même endroit remplace.
- **Les identifiants sont propres au montage.** Le premier montage d'un objet garde le suffixe nu, un second montage VIVANT en reçoit un autre, et un montage mort ne retient rien : redessiner ne fait pas dériver un identifiant.
- **Il rend ses messages dans SA ligne et prévient l'hôte ; il n'efface rien ailleurs.** « Un seul message à la fois » est une règle d'ÉCRAN, que l'hôte applique s'il la veut.
- **Il lit SES données, et rien de la page.** Ses routes sont à lui — sans quoi le contrat du serveur vivrait dans deux écrans — ; ce que l'hôte a déjà (la description des droits, l'identité, une présélection lue dans l'adresse) lui est PASSÉ. Et ce que seul l'hôte sait de SON écran se passe en OPTION, absente par défaut : où mènent les noms (`surOuvrir`), à quel rang se range le titre (`niveauTitre`), et s'il loge le panneau dans une COLONNE plus étroite que sa page (`ajusterALaPlace`). Sans l'option, le module rend ce qu'il rendait. La dernière vaut pour tout hôte qui ne donne pas la page au panneau — l'Administration, et la Bibliothèque depuis UX-18, qui le loge dans l'onglet d'une fiche : le seuil de fenêtre du module (48em) suppose qu'il en dispose, et dans la fiche de l'Administration le tableau restait, à moitié hors champ, entre 768 et 1 110 px. Avec elle, le tableau cède la place aux cartes dès qu'il ne TIENT plus dans sa section — le module le pose et lit son débordement, sans qu'aucune largeur soit écrite nulle part, et suit ensuite sa section (`ResizeObserver`) en ne redessinant que le tableau : la ligne d'ajout garde sa saisie et son focus. La mesure suppose une section BORNÉE par l'hôte : dans une grille, la piste doit être `minmax(0, 1fr)`, sinon elle grandit avec le tableau, qui ne déborde alors jamais.

Ce qui tient la convention est un cliquet, pas cette page : `tests/test_qui_entre_module.py` interdit à un hôte d'écrire le balisage du panneau ou d'appeler ses routes, exige que tout script qui le monte soit un hôte DÉCLARÉ — que seul un hôte déclaré comme ouvrant des fiches passe `surOuvrir`, et seul un hôte déclaré comme logeant le panneau à l'étroit `ajusterALaPlace` —, et vérifie d'abord que ses propres motifs mordent sur le module — une garde qui cherche ce qui n'existe nulle part approuve tout. Et `tests/test_e2e_masquage.py` lit désormais les modules montés : en quittant un script de surface, un masquage sortait du balayage sans rien faire tomber.

**`qui-entre.js` a deux hôtes depuis le 2026-10-10**, et le second a montré ce qu'un hôte GARDE — quatre affaires d'écran, dont aucune n'est dans le module. (1) **La question du droit**, posée au serveur : l'Administration lit `administrable` dans `GET /api/collections`, collection par collection, alors même que sa vue est réservée aux administrateurs et que la réponse est aujourd'hui toujours « oui » — sinon le panneau hériterait de la garde de son contenant ; une liste ILLISIBLE s'y dit « on ne sait pas », jamais « non ». (2) **« Un seul message à la fois »** dans son bloc (`cgTaireSauf`, pendant de `colTaireSauf`) : dans ce bloc-là il n'y a qu'une fiche à l'écran, donc ce que la règle fait réellement taire est un message GARDÉ en mémoire — celui de la nature d'un compte, que sa fiche réaffiche quand on y revient par l'historique, et qui resurgirait sinon APRÈS un geste sans rapport. Elle s'arrête au bloc : la fiche d'un projet, à côté, a la sienne. (3) **Ce qu'il relit autour après un geste**, SANS remonter le panneau : « sans propriétaire » et « À regarder » dépendent des accès, mais redessiner la fiche effacerait le message que le module vient d'écrire et lui reprendrait le focus qu'il vient de rendre. (4) **Le démontage avec la fiche** : un panneau détaché du document ne retient aucun identifiant — propriété du module —, mais il parle encore ; quitté pendant un geste, il écrirait son message au retour de sa requête et ferait taire, par la règle (2), la fiche qu'on lit (mesuré par mutation : rien ne lève, et c'est le seul effet du démontage oublié qu'on ait su rendre visible à l'écran). Chaque montage se mesure LÀ OÙ IL EST, sur la requête PARTIE (`tests/test_e2e_qui_entre.py` pour la Bibliothèque, `tests/test_e2e_qui_entre_administration.py` pour l'Administration) : le module étant le même, un test qui relirait l'état final passerait grâce à l'autre. Les noms ne sont des liens que dans l'Administration, qui a des fiches de compte et de groupe à ouvrir ; un propriétaire, dans la Bibliothèque, n'en a aucune.

**Le SECOND module montable s'y est rangé** (COL-3, 2026-10-10) : `membres-projet.js`, « Qui y entre » d'un projet, monté par l'Administration dans la fiche du projet. C'est le FRÈRE de `qui-entre.js`, pas sa généralisation : un accès de collection est une échelle de niveaux, des actes et une case d'export lus dans une description servie ; un membre de projet a un RÔLE parmi deux, et les fondre aurait fait porter à l'un les conditions de l'autre. Les cinq règles valent pour lui telles quelles, et il a SON cliquet, `tests/test_membres_projet_module.py`, qui importe la lecture « hors commentaires » de son aîné au lieu de la recopier. Ce qu'il ajoute à la convention : **une valeur que le serveur ne publie par aucune route ne se recopie qu'UNE fois.** Les rôles et le plafond d'un nom vivent dans `lib/projet.js`, où `tests/test_projet_ecran.py` mesure leur accord avec `autorisation.ROLES_PROJET` et `database.LONGUEUR_NOM_PROJET` — ordre compris, « + Faire entrer » posant le PREMIER rôle ; le cliquet du module lui interdit de les écrire en clair, ce qui en ferait une troisième copie que rien ne tiendrait. **Il a un second hôte depuis COL-4** : `static/bac-a-sable.js` le monte dans le dialogue « Inviter… » de la ligne du bac à sable, sur les six surfaces, RÉDUIT par l'option `bacASable` à ce qu'un bac à sable permet — des comptes par leur login, au premier rôle, ni rôle à choisir, ni groupe, ni annuaire (aucune lecture de `…/membres/choix`), ni la note des administrateurs. Un MODE et non un troisième frère : la même liste, les mêmes routes, les mêmes refus. Le cliquet déclare les hôtes avec leurs gabarits, et ceux qui passent le mode (`HOTES_BAC_A_SABLE`) ; « Remettre à neuf… » nomme les invités par `BDMembresProjet.invites`, parce qu'un hôte n'appelle pas les routes des membres.

### Découpage de la couche API (ARCH-1)

`main.py` avait franchi les 4 400 lignes pour 125 routes, contre un seuil de 3 200
déclaré dans `pilotage/journal.config.mjs`. Le découpage s'est fait **par domaine et par
étapes**, chacune vérifiée par la suite entière avant la suivante ; il est terminé, et
`main.py` fait **1 811 lignes**. Sept modules : `recherche`, `analyse`, `figures`,
`personnages`, `annulation`, `collections`, `lexique`. Deux s'y sont ajoutés depuis, nés
dans `routes/` sans avoir été des blocs de `main.py` : `depot` (EXP-1), puis `projets`
(COL-3, 2026-10-10) — neuf le 2026-10-10 —, puis `fonds` (COL-3, tranche 2, 2026-10-16 : le
fonds et les demandes) — dix le 2026-10-16 —, puis `bac_a_sable` (COL-4, 2026-10-24) — onze
le 2026-10-24 —, puis `grilles` et `releves` (ANN-7) ; `lexique` est parti avec le
basculement d'ANN-7. **Un module de `routes/` n'est pas toujours tout
son domaine** : `GET /api/projets/{id}/membres/choix` vit dans `collections` et non dans
`projets`, parce qu'elle lit l'annuaire et que `tests/test_annuaire.py` exige PAR ÉGALITÉ
que les lecteurs de l'annuaire tiennent dans ce module-là. La ranger avec les siennes
aurait demandé de desserrer une garde pour un rangement.

Ce qui RESTE dans `main.py` n'y reste pas par paresse : le montage, les middlewares,
l'export, et les blocs ÉPINGLÉS par les tests (cf. le second critère ci-dessous).

- **`socle.py`** porte ce dont tous les domaines dépendent : `db`, `portee_courante`,
  `_row`/`_rows`, les helpers métier, la sortie CSV et les **accesseurs gardés**
  (`_get_album`, `_get_planche`, `_get_region`). Ces derniers y gagnent plus qu'un
  rangement : « la seule façon d'atteindre un objet » était une convention, un module
  qu'il faut IMPORTER en fait une contrainte visible.
- **`routes/<domaine>.py`** expose un `router = APIRouter()` que `main.py` inclut. Le
  sens des dépendances est unique : `routes/*` → `socle` → le reste ; **`socle.py`
  n'importe jamais `main`**, sans quoi le cycle marcherait en test et tomberait ailleurs.
- **`main.py` RÉ-EXPORTE** tout ce qui a déménagé. Ce n'est pas de la compatibilité par
  paresse : `test_autorisation.py` compare l'IDENTITÉ de `main.portee_courante` aux
  dépendances de chaque route, et `test_sorties_identite.py` balaie les routes depuis
  `main`. Le ré-export garde ces cliquets exacts sans réécrire une ligne de test — la
  condition que pose ARCH-1.

**Deux critères décident de l'ordre d'extraction, et le second ne se voit pas.** Le
COUPLAGE, mesuré (5 à 20 noms de `main.py` par bloc, presque toujours les mêmes). Et les
noms que les tests remplacent PAR `main` — `monkeypatch.setattr(main, "…")` : un bloc qui
en contient ne peut pas déménager sans réécrire ces tests, car la route chercherait le nom
dans SON module et le remplacement cesserait d'agir **en silence**. Segmentation,
ShareDocs, Sauvegarde, Jobs et Santé sont épinglés par là, et c'est pourquoi ils sont
restés ; Recherche, Personnages, Lexique et Analyse ne l'étaient pas, et sont sortis.

**Un troisième critère est apparu en route, et il ne se mesure pas : le DOMAINE réel du
bloc.** Le fichier unique tolérait l'accrétion — l'affectation d'attributs était posée
après le lexique, la bannière du lexique loin de ses routes, et les deux routes de
l'annulation (Ctrl+Z, D1) dormaient au milieu du bloc Personnages. Une fois la coupe
faite, un module nommé d'après le registre des entités servait `/api/undo`. Aucun test ne
demande dans QUEL module vit une route, et l'application répond juste : cela ne se voit
qu'en relisant. Ces blocs ont donc été remis en face de leur domaine AVANT d'être extraits.

`tests/test_decoupage_api.py` garde **sept** invariants, et il existe parce que la
première extraction a produit **49 tests rouges** d'un coup — trois noms utilisés et non
importés. Un module aux noms libres s'importe sans broncher : le `NameError` n'arrive
qu'à l'APPEL, et ressemble alors à un bug métier. Le test calcule ces noms des DEUX côtés
de la coupe ; interdit au socle et aux routes de remonter vers `main` ; vérifie qu'un
routeur inclus reste visible dans `app.routes` (l'inventaire des DEUX cliquets qui
énumèrent — l'autorisation et les sorties d'identité ; la CSP n'y était pour rien, cf.
ARCH-2) ;
surveille l'ORDRE, le découpage réordonnant la table de routage — sans effet tant qu'aucune
route littérale n'est captable par une paramétrée, mesuré, 0 paire sur 127 ; et exige que
**toute route capte l'agent courant**.

Cette dernière n'est pas une précaution : c'est la panne du 2026-09-02. `include_router`
**FIGE** les dépendances de chaque route au moment de l'inclusion, et trois routeurs
étaient inclus quelques lignes AVANT
`app.router.dependencies.append(Depends(_capter_agent))`. Le journal de provenance leur
attribuait `NULL` : les fonctionnalités marchaient, seule l'ATTRIBUTION disparaissait.
Invisible à 646 tests verts, à une table de routage intacte, à un diff ligne à ligne
propre et à quatre gardes ; vue par un audit E2E, et de BIAIS.

**Et cette garde a passé trois jours aveugle à ce qu'elle garde (ARCH-2, 2026-09-05).**
`app.routes` n'est promis par personne : FastAPI 0.137 a cessé d'y aplatir les routeurs
inclus, et y dépose sept objets PARESSEUX qui délèguent à l'exécution. Les routes
répondent ; elles ne sont plus énumérables. Les deux cliquets qui en tirent leur
inventaire — l'autorisation et les sorties d'identité — n'ont pas échoué : ils ont
**continué de PASSER** en ne regardant plus que 53 routes sur 122, et 23 GET sur 51. Une
garde qui tombe est un incident ; une garde qui approuve en n'ayant rien vu est un
mensonge. `test_decoupage_api` est le seul à avoir bronché, et pas par chance : il compare
une SOURCE à un inventaire au lieu de parcourir l'inventaire seul.

Trois réparations, et la deuxième est la seule qui protège d'une cause qu'on n'a pas prévue.

1. **L'aplatissement vit dans `tests/inventaire_routes.py`**, à UN endroit — le recopier
   serait la faute qu'il répare. Il reconnaît la forme paresseuse par son COMPORTEMENT
   (`effective_candidates`) et non par le nom privé `_IncludedRouter`, et sait lire les
   DEUX formes : `test_inventaire_routes.py` l'éprouve sur des doublures, parce qu'un
   environnement donné n'installe jamais qu'une des deux.
2. **`exiger_plancher()` fait ÉCHOUER un inventaire qui rétrécit**, quelle qu'en soit la
   cause. Le plancher se DÉRIVE du source (décorateurs de route comptés par AST sur
   `main.py` + `routes/*.py`), parce qu'un chiffre recopié vieillit dans le sens
   PERMISSIF. Les **quatre** tests qui énumèrent l'appellent chacun : un plancher unique
   ailleurs rendrait bien la suite rouge, mais le cliquet concerné resterait vert — et
   c'est cette lecture-là qui a laissé passer la panne. `test_toute_route_capte_l_agent_courant`
   en a le plus besoin : cherchant des routes NON conformes, il devient plus vert à
   mesure qu'il voit moins.
3. **`requirements.txt` plafonne `fastapi` sous 0.137** ; `requirements-dev.lock` posait
   déjà `0.133.0`, et c'est ce verrou qui a protégé la production. L'écart entre
   l'environnement qui MESURE et l'image qui SERT est ce que QA-5 dénonçait dans l'autre
   sens — ici c'est le local qui voyait juste, et ce qu'il voyait, c'est que la garde ne
   gardait plus rien. `tests/test_verrou_dependances.py` interdit désormais à une spec et
   à son verrou de se contredire.

`test_csp` n'a jamais été concerné, contrairement à ce qu'affirmaient cette page et la
docstring de `test_decoupage_api` : ses surfaces sont des listes ÉCRITES À LA MAIN, donc
rien ne pouvait les rétrécir. C'est une immunité par ACCIDENT, et son mode d'échec est
l'autre — une liste manuelle **oublie ce qu'on ajoute** au lieu de perdre ce qu'elle
voyait. Elle a désormais son propre contrôle : toute route servant du HTML doit y figurer.

Les deux dernières gardent la COUTURE plutôt que la coupe. `main.py` ré-exporte **tout ce
que `socle.py` définit** — et non ce qu'il utilise encore, ce qui faisait rétrécir la liste
à chaque bloc extrait jusqu'à ce qu'un nom cesse d'être joignable sur `main` sans que rien
ne le dise. Et **aucun import mort** des deux côtés : sortir un bloc laisse derrière lui
les imports qui ne servaient qu'à lui — treize dans `main.py`, et cinq puis deux de plus
aux extractions suivantes. Le dépôt n'installe pas de linter ; l'exception du ré-export se
DÉCLARE par `# noqa: F401`, que le test lit au lieu de connaître le cas par cœur.

### Données : tout en pixels MASTER

`albums → planches → regions` (arbre hiérarchique via `regions.parent_id`) `→ annotations` (la note seule : la v39 d'ANN-7 a retiré les tags ; ce qu'on pose sur une région est un relevé de grille, plus bas). Les coordonnées `x,y,w,h` des régions sont **toujours en pixels master** (le scan haute résolution, dont `planches.largeur_px`/`hauteur_px` gardent les dimensions), indépendantes du dérivé web et de la copie de travail. La conversion master↔web se fait **côté frontend** : `web_scale = web_width / master_width`. Ne jamais stocker de coordonnées web. **Tout code qui ouvre une image d'une planche et la croise avec des coordonnées applique l'échelle `largeur de l'image ouverte / largeur_px`** — le navigateur pour le dérivé, `ocr._open_image` pour la copie de travail (OCR, crop de la Transcription, figures), la segmentation par la taille que Kumiko rend : depuis IMG-1, le fichier que désigne `chemin_tiff` n'est plus à la taille du scan.

Deux paliers de métadonnées descriptives (FAIR/dépôt, cf. `docs/dictionnaire-metadonnees.md`) : la **collection** (`collection` ↔ `collection_album` N-N, unité de dépôt, v14) regroupe des albums pour une étude ; la **paternité** N0 des albums vit dans `contribution` ↔ `contribution_role` (Zotero-like, rôle contrôlé-ouvert, v15), plus des colonnes d'édition (`date_edition`, `isbn`…). `albums.auteur`/`annee` restent *legacy*.

**La ligne `albums` est une COPIE DE TRAVAIL d'un DOCUMENT** (COL-3, tranche 2, v30, 2026-10-16). `document` porte ce qui appartient à l'instance et survit à ses copies : une identité, et une ORIGINE — qui a importé (`importe_par`, un login ; NULL pour tout album d'avant la v30, dont l'import n'a été écrit nulle part, et en mono-poste), quand, dans quel projet d'abord (`projet_origine_id`, un fait sans clé étrangère). La copie porte deux attaches, `albums.document_id` et `albums.projet_id`, nullables et à clé sans action ; le projet est ÉCRIT sur elle parce qu'une copie retirée de toute collection n'en aurait plus aucun à lire, et NULL se lit « le projet de ses collections » à un seul endroit, `database.sql_projet_d_album` — NULL sans collection veut dire que la copie n'a JAMAIS eu de projet (importée au fonds), pas qu'elle est du repli. La notice, les planches et le travail restent sur la copie. Le FONDS n'est pas une table : c'est l'ensemble des documents, dont certains ne sont appelés par aucune collection. **La provenance de chaque copie vit dans `copie`** (v31, COL-3, tranche 3), une ligne par album, hors d'`albums` que trois routes rendent par `a.*` : qui l'a créée (`creee_par`, un login — l'importateur pour la copie d'origine, NULL pour l'avant-fonds et le mono-poste), quand, d'où (`depuis_album_id`, sans clé) et jusqu'à quel cran (`cran` : `origine`, `images`). `document.projet_origine_nom` garde le nom du projet d'origine, écrit à l'import — photographié le jour de la migration pour l'existant —, et c'est par lui que le fonds dit l'origine. **Un document peut avoir plusieurs copies SŒURS** depuis la tranche 3a (`database.creer_copie`, cran `images` : une copie VIERGE, sa notice et ses contributions recopiées — D7 —, ses planches désignant les MÊMES fichiers — D6 —, née dans le projet de la collection qui la prend, jamais celui de sa source, et sa naissance écrite sous le document) ; les images ne quittent le disque que lorsque plus aucune planche ne les désigne, effacées SOUS LE VERROU d'écriture repris après le commit (`socle._sous_le_verrou`), et le document part avec sa dernière copie (D5) — la destruction d'une sœur s'écrit sous le document, `avant` seul. Les sites qui ne l'auraient pas supportée sont déjà écrits pour deux : une demande se cherche par COPIE (`demande_document.album_id`), accepter ne détruit que la copie demandée, « l'avoir importé » se lit sur la copie, et les images s'effacent par référence (§ Chemins). Deux tables de demande (`demande`, `demande_document`) portent les demandes de suppression (cf. § Autorisation). Rien de cela ne sort au dépôt : les deux colonnes d'`albums` sont RETENUES de l'export (`main._EXPORT_ALBUM_RETENUES`, les premières retenues de cette table ; `lieu_masters` les y a rejointes en v34), aucun outil de sortie ne lit `document` ni `demande`, et les actes du journal qui les concernent sont dans `tools/_commun.CIBLES_RETENUES`.

**Le serveur ne garde plus le master** (IMG-1, v34 ; décidé par Hugo le 2026-10-21 — le VPS n'avait que 26 Go libres, ~500 planches en TIFF brut). L'import décode le fichier reçu (TIFF, JPEG 2000…) UNE fois, hors de toute transaction d'écriture, et n'écrit que deux fichiers : dans `corpus/`, la **copie de travail** de l'image — un JPEG qualité 80 (`TRAVAIL_JPEG_QUALITY`) à **300 dpi effectifs** (`TRAVAIL_DPI`) : un scan plus fin est réduit jusque-là (un 400 dpi → 75 %), un scan à 300 dpi ou moins est gardé à sa taille, un scan **sans résolution écrite** (les JPEG 2000 de l'équipe) aussi, car on ne réduit pas ce qu'on ne sait pas mesurer (`ingest.facteur_de_travail` : un facteur pour les deux axes, tiré de la plus basse résolution) — ; dans `derivatives/`, le dérivé web, à 25 % des dimensions du SCAN (`WEB_SCALE`), mais jamais moins de 1 600 px de large (`WEB_LARGEUR_PLANCHER`, décision de Hugo du 2026-10-24 : une planche de 975 px recevait un dérivé de 244 px, flou dans l'Atelier) ni plus large que l'image reçue — on n'agrandit pas —, le rapport d'aspect gardé ; la règle est écrite une fois, `ingest.taille_du_derive`, et le manifeste IIIF déclare la taille LUE du fichier. `tools/regenerer_derives.py` refait les dérivés plus petits que la règle (à blanc par défaut, `--appliquer`). Les deux dossiers sont gitignore. À côté du dérivé, sa **miniature** (UX-20), 320 px de large, JPEG qualité 75 : `planche_0001.miniature.jpg`, un nom qui se déduit du dérivé (`ingest.chemin_de_miniature`), sans colonne ni migration ; deux copies sœurs partagent donc la même, et elle suit son dérivé — elle quitte le disque avec lui, reste avec lui (`remove_album_files` : ce que `garder` ne nomme pas partirait), et se refait avec lui ; `tools/faire_miniatures.py` rattrape l'existant, à blanc par défaut. Le fichier reçu n'est écrit nulle part. **Même géométrie** : `largeur_px`/`hauteur_px`, `dpi_x`/`dpi_y` et `mode` restent ceux du scan (A6 : les centimètres ne changent pas). `chemin_tiff` désigne la copie de travail ; la colonne garde son nom d'avant. **Le master d'archive vit où le projet le met** — ShareDocs, un disque, des disques durs : l'outil n'en impose aucun et NOTE ce qu'il sait, `planches.master_origine` (`sharedocs:<chemin distant>` pour un import ShareDocs, sinon le nom du fichier reçu), et l'album porte un champ libre facultatif, `albums.lieu_masters`, édité dans la modale d'album de la Bibliothèque. Les deux colonnes sont RETENUES de toute sortie (des lieux internes). `master_origine` NULL dit qu'une planche date d'avant la v34 et que son fichier EST encore le scan : `tools/reindex_materiel.py` ne relit que celles-là, et `tools/convertir_en_copies_de_travail.py` les rattrape — à blanc par défaut, il dit ce qu'il libérerait ; avec `--appliquer`, sous un verrou à lui, il écrit la copie, bascule TOUTES les planches qui désignent le fichier (une copie sœur suit, un fichier partagé ne se convertit qu'une fois), note le nom du fichier d'origine, puis EFFACE le master ; à blanc il ouvre la base en lecture seule, sans `init_db`. **L'import réserve ses chemins sur le disque avant de décoder** (`ingest._reserver`, création exclusive) : deux imports simultanés du même album ne reçoivent plus le même numéro, et ce qu'un import efface sur un échec est le sien. `master_origine` ne sort d'aucune route, seulement de la réponse de l'import : elle est tue À LA SOURCE (`socle._get_planche` → `_planche_rendue`, `_PLANCHE_TUE`), et `tests/test_master_origine_tue.py` balaie l'inventaire des routes. **Son NOM seul sort d'une route** (UX-11, Hugo, 2026-10-22) : `GET /api/albums/{id}/planches` rend `nom_fichier_origine` (`ingest.nom_du_fichier_d_origine` : sans dossier ni préfixe `sharedocs:`, `null` avant la v34), que la fiche d'un album montre au survol d'une planche et qui sert à « Ranger par nom de fichier » ; le test le déclare (`NOM_SEUL`) et vérifie que le dossier ne sort de nulle part ni le nom d'aucune autre route, exports compris. Un import tué après sa réservation laisse deux fichiers VIDES : le numéro est sauté, un 409 le dit à qui l'impose, l'outil de rattrapage les liste (`corpus/` et `derivatives/`), rien ne les efface. Il ne se lance en production que sur le mot de Hugo. *Deux « copies de travail » à ne pas confondre* : celle d'un DOCUMENT est l'album (COL-3, ci-dessus) ; celle de l'IMAGE est ce fichier.

**Les GRILLES et les RELEVÉS** (ANN-7, tranche 1, v37, 2026-10-25 ; le modèle :
`docs/grilles-et-releves.md`, le tableur : `docs/import-grille.md`, le cadrage :
`docs/ann7-tranche1-cadrage.md`). Seize tables (`database.TABLES_DES_GRILLES`) et
`regions.nom` ; l'écran est la page Annotation (tranche 2), et, pour importer, publier et
activer une grille, le bloc « Grilles » de la fiche d'un projet de l'Administration
(`static/lib/grilles-projet.js`), et pour la construire, son formulaire
(`static/lib/grille-formulaire.js`). **Le type de région `detail`**
(ANN-7, tranche 2, commit 9 ; G17) : un détail d'image, tracé dans une case depuis la page
Annotation, qui porte un NOM (`regions.nom`, écrit par `POST`/`PUT` des régions, gardé par
`vu` comme le texte) et jamais de texte ; il se range dans une case ou nulle part, rien ne se
range sous lui, il ne change jamais de type et rien ne le devient, et la case qui en porte
un ne change pas de type (422 nommés, `socle._valider_detail`, `_garder_case_d_un_detail` ;
commit 10) ; Ctrl+Z tient les mêmes règles (`undo._parent_valide`, l'inversion d'un type et
celle d'une suppression : l'acte est passé). Seul un détail porte un nom. L'Atelier le MONTRE
(son type, sa couleur, l'arbre) et le LAISSE ; la re-segmentation le garde. Il se range comme
les autres, à sa place de lecture parmi ses frères (`regions.ordre`, Hugo, 2026-10-30 : une
grille qui vise bulles et détails les passe mêlés) ; c'est l'EXPORT qui renumérote 1..N sans
lui (`database.rangs_de_sortie`, lu par chaque sortie qui publie `ordre` : export JSON et CSV
d'un album, arbre et table `regions` de `tools/metadonnees_collection.py`, donc la voie du
dépôt), sans quoi le trou se lirait. Son NOM est du cran `annotations` : une copie en dessous
reçoit le détail sans nom, et repartir de zéro le retire en gardant la région ; il compte
dans `niveau_de_travail`, dans l'aperçu d'« en partir » et dans « Part » (`noms`). **Il est
RETENU DE TOUTE SORTIE jusqu'à la tranche 4** (`config.TYPES_REGION_RETENUS`, lus par UN fragment,
`database.sql_region_sortante`) : exports d'album (JSON, CSV, TEI), recherche — l'écran
comme son export —, figures (422 nommé), voie du dépôt, outils de `tools/` (le périmètre de
`_commun.portee_albums` et, au corpus entier, `REGIONS_SORTANTES`), IIIF, et le journal
publié (`_commun.sql_evenement_detail`, une quatrième coupure de `evenements_publiables` :
ni ses actes ni ceux de sa note, vivant ou supprimé ; depuis le commit 10, tout acte sur une
région retenue porte son type dans sa charge, `journal.CLE_REGION_RETENUE`, écrit quand la
région existe : un détail né sans acte — une région recopiée, E3 — se reconnaît encore après
la cascade de sa case, de sa planche, de son album ou d'une remise à zéro ; l'ensemble des
régions retenues se calcule une fois par requête). Le résumé de provenance des métadonnées
et de la description compte ce qui est publié — ses régions sans détail, ses actes sans
ceux qu'on tait, ceux d'un projet isolé compris (`journal.indicateurs_provenance`, `actes_tus`, `runs_tus`, depuis COL-4 ; `_commun.sql_evenement_tu`, la coupure de la table publiée, écrite une fois). `tests/test_detail_sorties.py` le JOUE
sur chaque sortie, avec une bulle témoin. Une GRILLE appartient à UN projet, se
VERSIONNE (`grille_version`, brouillon puis publiée ; une version publiée ne change plus, hors
d'une coquille — définition, exemple, piège —, `PATCH …/coquille`), porte rubriques, entrées,
variantes, listes de qualificatifs et exemples, et s'ACTIVE dans son projet à UNE version
(`projet_grille`) ; une collection peut la MASQUER (`collection_grille_masquee`), un filtre
d'écran et non une garde. **Rien d'une grille n'est dans le code** : elle entre par un
tableur — un classeur `.xlsx` en mots (le gabarit du 2026-11-03, que rend
`GET /api/grilles/{id}/versions/{n}/tableur`, lu borné et par `defusedxml`, sans évaluer de
formule) ou deux CSV point-virgule (`grille_import.py`, `grille_tableur.py`,
`tools/importer_grille.py`, `POST /api/projets/{id}/grilles/import`) —, refusé ENTIER à la
première anomalie de structure, avec un bilan en DONNÉES (un verdict, chaque faute où et
quoi faire, « À savoir », « Ce qui va naître ») ; l'identifiant d'une entrée y est facultatif,
et une grille ouverte s'y réimporte, une entrée employée qui disparaît attendant « retirer » ou
« fusionner dans… » ; le modèle de `tools/` est FICTIF, et aucune vraie grille ne vit dans le dépôt.
**Une grille DÉRIVÉE dit d'où elle vient** (v40 ; Hugo, 2026-11-15) : toute grille naît avec
un identifiant neuf qui survit à l'instance (`grilles.identifiant_neuf`) ; son classeur le
porte, avec son nom et la version tirée, en bas de « 1. La grille »
(`grille_tableur.CHAMPS_ORIGINE`) ; réimporté comme grille NEUVE, il écrit son origine
(`grille_import.origine_du_classeur`), que le plan, la fiche du projet et le bilan rendent
(`derivee_de`) et que l'écran dit « dérivée de « … », vN ». Une version suivante n'écrit
rien, l'identifiant d'un classeur n'est jamais celui de la neuve, et deux CSV ne portent rien.
**Elle s'écrit aussi SANS IMPORT** (l'option hybride, tranchée sur maquette le 2026-11-03 ;
`grille_ecriture.py`, routes dans `routes/grilles.py`) : grille, rubrique, entrée, variante,
liste et case se créent, se modifient et se retirent — dans le BROUILLON d'une grille fermée,
né au besoin de sa dernière version publiée, en place dans une ouverte —, la version entière
relue sous les refus de l'import et, ouverte, sous les règles de son réimport, avec `vu`
(CONC-3) et le journal `grille`.
**Chaque bac à sable reçoit ce modèle à sa naissance** (H4, Hugo, 2026-10-27 ;
`config.GRILLE_DU_BAC`, `socle._poser_la_grille_du_bac`, `grille_import.installer`) : une
grille à lui, publiée et active, qui n'est à personne (aucun `par`), part avec lui et revient
neuve à la remise à neuf ; le fichier absent ou refusé ne coûte pas le bac à sable, qui naît
sans grille, le journal du serveur le disant en erreur et la page « Aucune grille ». C'est
une donnée lue, pas du code, et `tools/` entre dans l'image (`tests/test_grille_du_bac.py`).
Les bacs à sable d'avant la reçoivent à leur remise à neuf ou au lundi suivant, sans migration.
**Le vocabulaire d'hier est RETIRÉ** (ANN-7, le basculement, v39) : tags, domaines,
dimensions, valeurs, attributs de case et de personnage — sept tables
(`database.TABLES_DU_VOCABULAIRE_D_HIER`), détruites sans conversion. Ce qu'ils portaient se
pose en relevés de grille.
**Chaque projet naît aussi avec sa grille de TRAVAIL** (ANN-7, le basculement ; « Les
étiquettes de travail », Hugo, 2026-11-05), « Mode libre » à l'écran, quel que soit son nom :
« Travail en cours » (`config.GRILLE_DE_TRAVAIL_NOM`),
OUVERTE, VIDE, sur toute zone, active dans sa version vivante, à personne
(`grille_import.installer_grille_de_travail`) — par la route, en bac à sable, le projet de
repli d'une base neuve ; jamais le jeu ; les projets existants l'ont reçue de la migration v39.
Elle se désigne par un drapeau, `grille.travail` (J2, au plus une par projet), jamais par son
nom. Vide (`grille_import.grille_sans_rien`), elle part avec son projet ; elle ne se désactive,
ne se retire ni ne se supprime, vide ou non (409 nommé,
`routes/grilles._refuser_la_grille_de_travail`) ; une collection peut la masquer. Une entrée
née en la tapant est PROVISOIRE, une entrée écrite (import, formulaire) DÉFINIE
(`grille_entree.etat`, v39, J4) ; réimporter garde l'état d'une entrée déjà là. **Qui
remanie une entrée** (`Portee.peut_remanier_entree`, J5 (c), la clé `remaniable` du plan) :
qui gère le projet, tout ; un annotateur du projet (il écrit dans l'un de ses albums) renomme
une entrée PROVISOIRE d'une grille ouverte, écrit sa définition et lui ajoute une valeur, et RANGE les entrées de la
grille de travail, définies comprises (`PUT /api/grilles/{id}/ordre`) ; fusionner, retirer,
changer l'état restent à qui gère. Dans toute grille ouverte,
poser « nom : valeur » fait naître ou retrouve l'entrée « nom » à variantes, née `plusieurs`
(J3), et sa variante (`routes/releves._entree_neuve`) ; sur une cible entière, une entrée
`plusieurs` ne reçoit pas deux fois la même valeur (409 qui rend `releve_doublon`), et ne
repasse `une` que si aucune cible n'en porte deux (`cardinalite_contredite`). Dans la grille
de TRAVAIL seule, une entrée NEUVE posée sur des mots naît sur eux, cible `mots` et
`plusieurs` écrites (tranché par Hugo le 2026-11-15, `_entree_par_nom`) ; sans mots, elle
suit le défaut, toute zone ; une entrée qui existe garde sa cible.
Un RELEVÉ applique une entrée à une cible — des MOTS d'une zone de texte (`releve_mot`, par
rang dans le découpage de `mots.py`, que rend `GET /api/regions/{id}/mots` ; pas de jumeau
navigateur), une RÉGION entière (case, bulle, cartouche, texte, personnage, détail), ou la
PLANCHE (la surface) ; l'ENTITÉ du registre s'importe mais ne se pose pas avant l'étage de
projet des personnages. Il porte sa variante, ses qualificatifs (UN ensemble), une précision,
un lien vers une région du MÊME album ; la cardinalité `une` d'une entrée est tenue par un
index unique partiel. **Son état n'est pas une colonne** : `releves_effectifs` (vue, recréée
au démarrage) le DÉRIVE — à revoir (mot perdu, texte changé depuis l'ancrage, région liée
disparue, type qui ne convient plus, sorte de pose changée, entrée absente, une variante ou
une case qui n'existe plus ou n'a plus de place), à compléter (variante, précision ou lien
attendus), normal — et dit ses causes ; celles qui dépendent de la VERSION sont aussi écrites
en Python, `grilles.causes_dans_la_version`, que `tests/test_regle_du_releve.py` accorde à la
vue cas par cas. Un texte retouché RÉ-ANCRE les relevés de sa région
(`releves.reancrer_releves`, appelé par `database.reindex_region`) : un mot déplacé suit, un
mot perdu laisse le relevé ancré sur l'ancien texte (`texte_ancre`), donc à revoir, sans
rien écrire. Le DOUTE (`doute`, `doute_message`, un seul ouvert par relevé) et la PASSE
« terminée » (`passe`, commune et signée, par zone, grille et rubrique) complètent. **Aucun
relevé ne porte de `collection_id`** : il vit sur une région ou une planche, donc dans un
album, et se garde comme elle — par les accesseurs gardés en écriture. **Jamais de CASCADE
depuis la planche** (Q5) : supprimer une planche ou un album retire d'abord ses relevés de
surface (`socle.retirer_la_surface`). Les valeurs uniques (variante, qualificatifs, précision,
lien, passage, levée d'un doute, passe) s'écrivent avec `vu`, la valeur vue, et une valeur
périmée reçoit le 409 de CONC-3 (`conflit.verifier(…, objet=)`). **Rien d'une grille ni d'un
relevé ne sort** d'un export, de la voie du dépôt ni d'un outil de sortie
(`tests/test_releves_sorties.py` le joue) : la tranche 4 décidera de ce qui sort. Les
relevés suivent une copie amorcée au cran `annotations` si leur grille est active dans le
projet d'arrivée, et sont COMPTÉS sinon (`database.compter_le_travail`) ; repartir de zéro
les retire ; ils comptent au « travail d'autrui » de la suppression directe.
**La MONTÉE DE VERSION d'une grille fermée** (Hugo, 2026-11-15, les sept questions du
cadrage `docs/ann7-montee-de-version-cadrage.md` comme proposé ; `montee.py`, appelé par
`grille_import.activer`) fait passer les relevés d'un PROJET d'une version publiée à une
version publiée PLUS RÉCENTE — jamais l'inverse (M5) : on revient en publiant une version qui
reprend l'ancienne. Le périmètre est le projet, écrit dès maintenant pour le jour du
catalogue (`montee.releves_du_projet`, `sql_projet_d_album`) ; un relevé garde ses valeurs,
seuls changent sa version, son drapeau `une` et, fusionné, son entrée ; ce qui ne convient
plus se DIT par l'état dérivé. Le BILAN se lit avant (`GET
/api/projets/{id}/grilles/{gid}/montee?version=M`, à qui gère le projet, ses zones bornées à
ce qu'on lit) ; monter, c'est `PUT …/activation` avec `vu`, le condensé du bilan lu — un relevé
posé entre-temps le change, 409 qui le rend —, et une réponse par entrée employée RETIRÉE :
« laisser » ou « fusionner dans… » (M2, les règles de la fusion d'une ouverte) ; une cible qui
porterait deux relevés d'une entrée passée à « une seule fois » la refuse (M1). Une passe se
ROUVRE quand la version ajoute quelque chose à regarder sur sa zone (M4 c), écrite
`passe_rouverte` marquée `montee`, que « qui perd quoi » et les traces d'un compte écartent
comme la fusion (`grilles.sql_acte_qui_range`). L'empreinte des plans porte le numéro de
version d'une grille fermée active : une montée fait paraître « ⟳ Actualiser », qui relit les
grilles du projet. L'écran : « Monter à la version M… », une confirmation sous la ligne du
bloc « Grilles » (M6 (a), `static/lib/grilles-projet.js`) ; l'outil :
`tools/importer_grille.py --grille G --activer [--a-blanc] [--laisser CLE]`. Le formulaire
d'une grille l'offre aussi, dans son en-tête : il se ferme et ouvre la même confirmation sous
la ligne. « ⟳ Actualiser » dit alors que la grille « … » est passée à une autre version, et le
refus de « Fusionner » dans le brouillon d'une fermée renvoie à la montée.
**« PASSER DANS UNE GRILLE… »** (J8, tranché le 2026-11-06, complété par le §8 du cadrage de la
montée ; `structurer.py`, routes dans `routes/grilles.py`) fait passer une étiquette du MODE
LIBRE, avec ceux de ses relevés qui conviennent, dans une entrée d'une AUTRE grille active du
projet — dans sa version ACTIVE, jamais le brouillon, sans qu'aucune version naisse : une
entrée qui manque, le bilan dit de l'écrire, publier, monter, puis revenir. La règle est celle
de la montée (`grilles.causes_dans_la_version`, `convient`) ; un relevé qui ne convient pas
RESTE dans le Mode libre, et le bilan dit pourquoi, avec les causes du passage en plus — une
valeur sans équivalent, déjà posée, deux relevés sur une zone où l'entrée ne se pose qu'une
fois, la même valeur deux fois. Les valeurs passent par une table de correspondance proposée
par le libellé (`cle_tag`) et corrigée à la main ; une étiquette sans valeur peut en recevoir
une. Le BILAN : `GET /api/grilles/{gid}/entrees/{cle}/passage?vers=&dans=&variantes=` ; le
geste : `POST` du même chemin, avec `vu`, le condensé du bilan lu, sous le verrou (CONC-3) — un
bilan changé, 409 qui le rend. Qui gère le projet le fait (le geste `fusionner` de
`peut_remanier_entree`). Un acte `fusion` par relevé déplacé, qui nomme la grille d'arrivée
(`grille_import.journaliser_fusion`, `vers`), et un acte sous la grille de travail qui résume ;
« qui perd quoi » ne les compte pas, Ctrl+Z ne défait pas le geste ; les étiquettes des régions
touchées se réindexent ; aucune passe ne se rouvre ; l'étiquette vidée se propose au retrait.

### Autorisation par collection (AUTH-2, v23)

**Un seul endroit du code tranche « qui voit quoi » : `autorisation.py`.** Il répond
`Portee` — quelles collections en lecture, lesquelles en écriture — et tout le reste
consomme la réponse sans la recalculer. `socle.py` expose la dépendance `portee_courante` (ré-exportée par `main.py`)
et n'y gagne que des lignes d'appel ; le découpage du fichier (ARCH-1) reste entier.

- **La collection est l'unité** (`collection_acces` : collection × principal × niveau).
  `principal` = un login OU un nom de groupe lu dans `Remote-Groups` — on stocke une
  RÉFÉRENCE au groupe, jamais une appartenance (invariant AUTH-1).
- **Lire l'annuaire ne change rien à cette règle** (AUTH-6, 2026-09-17). Trois actes, trois
  lieux : AUTHENTIFIER est à Authelia (qui frappe) ; AUTORISER est à `autorisation.py`, sur
  les groupes que le portail transmet, à la requête ; LIRE l'annuaire est à `annuaire.py`,
  qui montre à l'administrateur quels comptes et groupes EXISTENT et qui en est membre —
  pour qu'un accès se donne sans deviner un nom, et qu'un accès mort se signale. Le troisième
  n'alimente jamais les deux autres : `autorisation.py` n'en importe rien, un annuaire qui
  contredit le portail ne change aucune portée (tous deux verrouillés par
  `tests/test_annuaire.py`), et une panne de lecture dit « non vérifié » sans rien fermer.
  Sans cette distinction écrite, on conclurait que l'invariant d'AUTH-1 a sauté ; il tient.
  Ce qui est neuf, et c'est un coût : le compte de service (`lldap_strict_readonly` seul)
  est un secret d'une classe que l'application n'avait pas — qui la compromet lit logins,
  noms, courriels et appartenances de toute l'instance. Lecteur GraphQL de LLDAP derrière
  une interface étroite, aucun cache, délai de 3 s ; composition et signaux dans
  `comptes.py` ; doublure `tests/doublures/annuaire.json` (`BD_ANNUAIRE_ADRESSE=doublure:`,
  refusée au déploiement).
- **Trois niveaux qui s'empilent** (AUTH-3) : `lecture` · `ecriture` · `proprietaire`. Le
  cumul se fait dans `Portee.__init__`, une seule fois — un `in portee.ecriture` qui
  oublierait les propriétaires serait un refus silencieux et parfaitement crédible. La
  propriété est un NIVEAU et non une colonne : une seule source de vérité, et un GROUPE
  peut posséder (un espace de travail survit rarement au départ d'une personne).
  **`peut_administrer()` est distinct de `peut_ecrire()`** : écrire c'est annoter,
  posséder c'est décider qui d'autre entrera — un membre en écriture n'hérite pas du droit
  d'élargir le cercle. `bd-admins` passe outre, et c'est écrit : sans ce recours, le départ
  d'un propriétaire fabriquerait une collection définitivement bloquée. Deux retraits
  étaient refusés par un **409 qui les nomme** : retirer ou rétrograder le DERNIER
  propriétaire d'une collection, et sortir un album de sa dernière collection. **Le second
  est renversé le 2026-10-16** (COL-3, tranche 2, décision de Hugo du 2026-10-09 confirmée
  le 2026-10-11) : supprimé de sa dernière collection, l'album est GARDÉ AU FONDS avec son
  travail (cf. plus bas). Reste refusé par un 409 qui le nomme, en revanche : supprimer une
  COLLECTION qui est la dernière d'un album — l'envoyer au fonds par ricochet, sans que
  personne l'ait décidé album par album, n'est pas un geste de cette route ; sa phrase disait
  ces albums « sans aucune règle d'accès », elle dit maintenant de les ranger ailleurs ou de
  les supprimer d'abord de la collection. **Une collection peut en
  revanche NAÎTRE sans propriétaire** — créée par un administrateur, en mono-poste, ou par
  `gerer_collections.py` sans `--proprietaire` — et seule une portée TOTALE l'administre
  alors, `bd-admins` ou le mono-poste (option B d'AUTH-12, 2026-09-16 ; « zéro
  propriétaire interdit en base », écrit ici jusque-là, était faux). Un album, lui,
  n'existait jamais hors collection — vrai jusqu'au fonds (2026-10-16), où une copie gardée
  n'en a plus aucune. **Créer une collection exigeait une IDENTITÉ, pas
  un droit** (403 nommant la panne derrière le proxy) — **RENVERSÉ le 2026-10-21** (COL-3,
  tranche 3b, v36, décision de Hugo) : créer une collection dans un projet revient à ses
  RESPONSABLES et aux administrateurs, à ses MEMBRES seulement si le projet le leur ouvre
  (`projet.membres_creent_collections`, NON par défaut, à « non » pour tout l'existant,
  réglé par qui gère le projet : `PUT /api/projets/{id}/creation-de-collections`), à
  personne d'autre — le projet de REPLI compris, où une identité suffisait : sans
  responsable, seul un administrateur y crée. Un bac à sable n'est pas touché (ses invités
  y créent). La règle est `Portee.peut_creer_collection`, 403 nommé sinon ; l'identité reste
  exigée ; le nom `Collection par défaut` est
  **réservé** (se l'attribuer capturerait les albums créés sans collection explicite) ; et
  les changements d'accès sont **tracés au journal A3** (`lien`/`delien`, non annulables).
- **Exporter est une case À CÔTÉ du niveau, pas un palier** (DROIT-2, v27) :
  `collection_acces.exporter`, faux par défaut, d'office pour les propriétaires. Écrire n'y
  suffit pas — les stagiaires annotent sans sortir le texte — et lire avec la case y suffit.
  `Portee.export` en porte le cumul, `peut_exporter()` la question, et `pour_export()` rend
  la même personne réduite à ce qu'elle peut SORTIR : c'est ce que reçoivent les exports qui
  traversent plusieurs collections (Recherche, Exploration), sans qu'aucun cœur l'ait
  appris. Un album sort **au titre d'une collection nommée** (`socle._collection_d_export`)
  et le dit — et **ce titre gouvernait son VOCABULAIRE** (AUTH-11, 2026-10-07) : le fichier
  ne portait que les termes de cette collection et le global, QUEL QUE SOIT qui exporte (la
  règle du dépôt), là où les transversaux suivent `pour_export()`. Le basculement d'ANN-7 a
  retiré tout vocabulaire des sorties ; la règle du titre reste, en attendant que la
  tranche 4 dise ce que les relevés emportent. D'où **aucun export sans titre** : plusieurs
  collections exportables, 422 qui les nomme, **portée totale comprise** — renversement
  daté du « en mono-poste, rien à nommer » de DROIT-2, qui laissait sortir un fichier dont
  rien ne bornait le vocabulaire ; une seule, elle est prise sans qu'on la nomme ; aucune
  collection du tout (base retouchée à la main), 409. Le refus est un **403 nommé**,
  jamais un 404 — l'objet est lisible. **L'oubli
  d'une garde échoue ici OUVERT** : une porte oubliée continuerait de laisser sortir sans
  faire tomber un test. D'où le cliquet de `tests/test_droit_export.py` — toute route qui
  produit un fichier, repérée par son source ET par son chemin (l'export JSON d'un album
  ne pose aucun en-tête de pièce jointe), est une porte déclarée ou déclarée hors du droit,
  et chaque porte est JOUÉE : refus sans la case, succès avec. La migration a FERMÉ
  l'export à qui lisait : c'est le but du chantier, pas un effet de bord.
- **Détruire n'est pas écrire** (AUTH-10, 2026-10-08). Annoter un album ne demande
  d'écrire que dans UNE de ses collections — c'est l'union de `clause_album`, et elle est
  voulue : le travail fait dans une étude se voit dans l'autre. Le DÉTRUIRE, lui ou l'une de
  ses planches, demandait d'écrire dans TOUTES (`Portee.clause_destruction`, retirée par la
  tranche 3c, cf. la fin du point ; `socle._exiger_destruction`). Le même accesseur servait aux deux, si bien qu'un compte de
  l'incubateur effaçait du corpus principal un album qu'il ne savait même pas partagé
  (reproduit). Qui n'écrit que d'un côté garde un geste, qui ne détruit rien : SORTIR
  l'album de sa collection — un aller simple pour lui si c'était la seule où il y ÉCRIVAIT
  (ranger demande d'écrire dans l'album : il n'y écrit plus, qu'il continue de le lire par
  une autre collection ou non), que défait le propriétaire de chacune des collections où
  l'album vit encore, ou un administrateur — ranger est REJOINDRE depuis la tranche 3a, et
  écrire des deux côtés ne suffit plus (cf. « Prendre un document », plus bas) ;
  l'écran le fait confirmer, et dit lequel des deux il perd. Le refus est un **403 nommé** — il ne vient qu'APRÈS l'accesseur gardé
  en écriture, donc sur un album qu'on lit et annote — et il révèle qu'une AUTRE collection
  porte l'album, jamais laquelle : accepté par écrit, l'éviter demandait une corbeille (la
  phrase a changé le 2026-10-16, cf. le point suivant ; ce qu'elle révèle, non). **« Qui
  perd quoi »** (tranche 3b, plus bas) garde la même borne d'un autre côté : il NOMME la
  personne et compte ses gestes — y compris qui travaille dans l'album par une collection
  que le lecteur ne lit pas —, jamais la collection. C'est voulu (relecture croisée de la
  3b, tranché par le pilotage le 2026-10-25) : la protection du travail des membres passe
  par la VISIBILITÉ (Hugo, 2026-10-21), et taire le nom de qui perd son travail la viderait.
  `GET /api/albums` publie `destructible` album par album et l'écran n'offrait la corbeille
  que là ; il ne peut pas le déduire, la liste des collections d'un album qu'il reçoit
  étant PARTIELLE. `ecrivable` l'accompagne, parce que « non destructible » a deux causes
  et que l'écran n'a un geste à offrir que dans une : à qui écrit sans écrire partout, un ✕
  qui mène à « sortir » ; à qui ne fait que lire, RIEN — la relecture croisée a trouvé le ✕
  offert à toute lectrice, sur tous les albums, pour un geste qui lui répondait
  « introuvable ». (Corbeille et ✕ ont laissé la place le 2026-10-16 à UN bouton,
  « Supprimer… », offert sur la même borne : `ecrivable`.) Une planche n'ayant pas d'appartenance propre, elle n'a pas de
  « sortir » : sans la même garde, elle restait le chemin par lequel on vide un album
  partagé. **Un album d'une seule collection se détruisait toujours par quiconque y
  écrit** : la question d'origine d'AUTH-10 n'était pas rouverte ici. COL-3 l'a rouverte, et
  la phrase est RENVERSÉE le 2026-10-16 : la règle du 2026-10-08 n'est plus que la première
  des quatre conditions du point suivant — nécessaire, plus suffisante. **Puis retirée le
  2026-10-26** (COL-3, tranche 3c, F3) : écrire dans toutes les collections d'un album ne
  suffit plus à rien, `clause_destruction` n'existe plus, et qui TIENT l'espace efface (cf.
  « Qui EFFACE sans demander », plus bas). Le constat d'AUTH-10 reste vrai — écrire d'un
  côté ne détruit pas l'album de l'autre —, et le refus vient désormais après l'accesseur en
  LECTURE.
- **« Supprimer » a deux réponses, et la seconde se DEMANDE** (COL-3, tranche 2 ; décisions
  de Hugo du 2026-10-09 et du 2026-10-11, sur `dev` le 2026-10-16). Supprimer DE LA
  COLLECTION ne détruit rien (`DELETE /api/albums/{id}/collections/{cid}`) : le travail reste
  là où l'album vit encore, et si c'était sa dernière collection la copie est GARDÉE AU FONDS
  — elle emporte son projet, écrit sur elle avant de sortir (`database.poser_projet_de_copie`),
  et ne se range ensuite que dans une collection de ce projet (`rangement_traverse` gagne
  cette seconde moitié). C'est le geste de quiconque écrit dans la collection, importateur
  ou non ; il ne s'annule pas, et seul un administrateur rend la copie. Supprimer
  DÉFINITIVEMENT (`DELETE /api/albums/{id}`) efface images et travail, et sans rien demander
  par qui TIENT l'espace (`Portee.clause_suppression_directe`, cf. le point suivant — elle
  exigeait jusqu'au 2026-10-26 quatre conditions, dont avoir CRÉÉ la copie et que personne
  d'autre n'y ait travaillé : RENVERSÉ par la tranche 3c, F3). Hors de là, il se DEMANDE (`POST /api/demandes`, `routes/fonds.py`) : motif obligatoire, et une
  CERTIFICATION exigée par le serveur (`certifie`, 422 nommé sans elle ; sa date est écrite,
  `demande.certifie_le`) — « Pouvez-vous certifier que ces données ne sont pas
  importantes ? » (décision de Hugo du 2026-10-15). La même suppression ne se demande pas
  deux fois tant qu'elle attend, et ne se demande pas quand on peut la faire soi-même (deux
  409 nommés). Un administrateur l'accepte — la COPIE demandée est détruite, et elle seule
  (D5) ; le document part avec sa dernière copie, une image avec la dernière planche qui la
  désigne (D6) — ou la
  refuse : la demande reste, close, et peut être redéposée ; « garder » ne lie pas qui tient
  l'espace, la règle ne lisant pas les demandes. Toute destruction faite par un autre
  chemin clôt les demandes qui la visaient. **Une planche suit la règle de la suppression
  de l'album** (Q5, Hugo, 2026-10-26, complétée le 2026-10-27 sur le constat 3 de la
  relecture croisée de la 3c) — qui tient l'espace la supprime, SAUF sur la dernière copie
  d'un document, qui va à l'administrateur comme l'album : sans quoi le responsable vidait
  la dernière copie planche à planche, images comprises ; le 403 dit qui le peut. Repartir
  de zéro sur une planche garde la règle de repartir. Le refus de l'album est un 403 nommé qui dit qui le peut — le responsable du
  projet, qui tient toutes ses collections, un administrateur pour la dernière copie — sans
  dire laquelle des conditions manque à l'appelant. La portée totale passe outre : c'est
  le recours d'une demande. **La garde se lit sous le verrou d'écriture**
  (`conflit.verrouiller`, dans `socle._detruire_album`, seul chemin de la destruction d'un
  album — la route et la réponse « accepter » y passent toutes deux) : lue hors transaction,
  elle laissait partir un travail validé entre elle et le `DELETE`. Deux conséquences qui
  déplacent des doctrines écrites ailleurs. **La nature d'un compte borde désormais un
  GESTE** : elle ne bordait aucun droit, et elle ne borde toujours aucun ACCÈS — mais un
  compte partagé n'efface jamais hors de son bac à sable, quel que soit son rôle (F7) ;
  c'est le seul endroit où `autorisation.py` lit `utilisateur.nature`. **Le journal A3
  devenait une ENTRÉE d'autorisation** — la première décision d'accès qui dépendait du
  CONTENU du journal ; RENVERSÉ par la tranche 3c (F3) : il ne décide plus rien et ne sert
  qu'à montrer « qui perd quoi » (cf. § Journal de provenance). `GET /api/albums` publie
  `destructible` sous son nom et dans ce sens neuf, plus `partage` (l'album vit aussi dans
  une collection qu'on ne lit pas — vrai seulement pour qui ÉCRIT dans l'album, la borne
  d'AUTH-10 ; `soeur`, depuis la tranche 3a, suit la même borne — élargie par la tranche 3c
  à qui peut effacer la copie sans y écrire (`effacable`) : le document a une autre
  copie vivante, sans dire où ni laquelle), `au_fonds` et `demande` (la demande qui attend ; QUI l'a déposée ne s'y lit que
  par une portée totale et par la personne elle-même, `Portee.peut_nommer_le_demandeur`,
  décision de Hugo du 2026-10-15 : une personne qui n'écrit que dans l'Incubateur aurait
  sinon été nommée aux lectrices du corpus principal). Le fonds et les demandes sont à la
  seule portée totale (`peut_tenir_le_fonds`) : leurs routes refusent sur le DROIT, avant de
  chercher l'objet, le même 403 que l'objet existe ou non. Cf. `docs/modele-et-droits.md`.
  **Depuis la tranche 3c (F4, F5, 2026-10-26), une demande d'EFFACEMENT** — supprimer un
  album ou une PLANCHE (`suppression_planche`, `demande.planche_id`, v38), repartir de zéro
  (`database.GENRES_EFFACEMENT`) — **va au RESPONSABLE du projet de la copie** : le
  destinataire se DÉRIVE de `demande.projet_id` au moment de répondre, jamais stocké (Q10) —
  ses responsables non partagés (Q14) ; l'administrateur seul pour la DERNIÈRE copie d'un
  document (suppression d'album ou de planche, Q5 complétée le 2026-10-27), une copie
  gardée au fonds (Q12), un projet sans
  responsable ; l'administrateur répond toujours, en recours, et `GET /api/demandes` lui dit
  qui la demande attend (`attend`, vide : « à vous »). `Portee.peut_repondre_a` et
  `peut_nommer_le_demandeur` connaissent ces genres (le responsable du projet `projet`) ;
  `repondable` = elle s'adresse à lui ET la clause d'effacement de qui répond ; le
  propriétaire de toutes les collections n'est pas destinataire (Q8). Le responsable les lit
  par `GET /api/projets/{id}/demandes-d-effacement` (à qui gère le projet, jamais à un
  compte partagé, qui ne lit pas non plus le nom du demandeur — relecture croisée de la 3c ;
  celles dont il
  lit la copie : le demandeur, le motif, la certification, la planche, `derniere_copie`,
  `repondable`, « qui perd quoi ») et y répond par la route commune. Les DÉPOSE qui écrit
  dans l'album ou gère son projet (Q7) ; une lectrice reçoit un 403 nommé, comme au
  `DELETE`. Une planche se demande comme l'album — motif et
  certification, une par planche et par genre, refusée sous une suppression d'album qui
  attend —, relue sur SON album à l'acceptation (`socle._supprimer_planche`, le seul chemin
  de sa suppression) ; sa suppression clôt ses demandes, la destruction de l'album aussi.
  `GET /api/albums/{id}/planches` dit la demande qui attend sur chaque planche.
- **Qui EFFACE sans demander : qui TIENT l'espace** (COL-3, tranche 3c ; F3, Hugo,
  2026-10-26 — RENVERSEMENT daté des « trois chemins » de la tranche 3b, du 2026-10-21).
  Effacer — supprimer une copie, la ramener à un cran, ou en supprimer une planche — se
  fait sans demande par (1) le PROPRIÉTAIRE de TOUTES les collections où vit l'album, même si
  d'autres y ont travaillé ; (2) le RESPONSABLE du projet de l'album, sur un album RANGÉ de
  son projet et dans les SEULES collections des projets qu'il gère (une copie gardée au
  fonds reste à l'administrateur, Q12 ; un album rangé aussi ailleurs, sur une base
  retouchée, n'est pas à lui) ; (3)
  l'administrateur. Les autres DEMANDENT, son créateur comme tout annotateur : le chemin du
  créateur (« la copie qu'il a créée, que personne d'autre n'a touchée ») est RETIRÉ, avec
  lui l'exception de la copie d'origine, et la règle ne lit plus le journal. Jamais un
  compte PARTAGÉ hors de son bac à sable (F7). La DERNIÈRE copie d'un document — aucune
  autre copie vivante hors d'un projet isolé — ne se SUPPRIME que par un administrateur,
  ni elle ni l'une de ses PLANCHES (Q5, complétée le 2026-10-27) ; repartir de zéro ne
  connaît pas cette règle
  (`Portee.clause_repartir_directe`) : les images restent, rien ne sort du fonds commun. Dans
  un BAC À SABLE, son propriétaire efface tout, et QUICONQUE Y ÉCRIT efface (Q4, Hugo,
  2026-10-26, contre la proposition : « le bac à sable n'a pas d'importance ») ; rien ne s'y
  demande. Les chemins (1) et (2) ne valent pas dans un bac à sable (une collection de bac à
  sable ne compte pas dans ce qu'on possède) ; le refus d'effacer, dans un bac à sable, ne
  renvoie ni à un administrateur ni au fonds (`socle._MOTIF_DESTRUCTION_BAC`). La règle est
  une disjonction sans `CASE` — aucune branche ne lit le journal, ce que
  `tests/test_cout_des_clauses.py` vérifie par un témoin —, `destructible` la publie, et
  `effacable` (dans `GET /api/albums`, `clause_repartir_directe`) dit qu'on peut au moins
  repartir de zéro : le responsable efface un album qu'il ne fait que LIRE. Les six routes
  de l'effacement passent par l'accesseur en LECTURE : qui lit sans pouvoir effacer reçoit
  un 403 nommé, qui ne lit pas un 404. `geste_sur_copie` (v36), que la règle de la dernière
  copie lisait, est retirée par la v38 (Q11).
  **La
  protection du travail des membres passe de la PERMISSION à la VISIBILITÉ** :
  `GET /api/albums/{id}/travail-des-autres` rend, avant d'effacer, ce que d'autres y ont
  fait — qui, combien de gestes de chaque sorte, la date du dernier —, par la même source
  que ce que lit l'administrateur sous une demande (`autorisation.sql_actes_sur_album`),
  bornée à qui peut effacer l'album (404 à qui ne le lit pas, 403 nommé sinon ; la borne
  est celle de repartir, la plus large des deux) ; hors portée totale, le travail RECOPIÉ d'une autre copie s'y compte
  sans nom et l'importateur du document n'y est pas — leurs auteurs peuvent être d'un
  autre projet. Recopié : la sixième source, et dans la troisième une correction
  grammaticale reçue telle quelle (relecture croisée de la 3b, constat 3 : elle nommait
  l'importeur d'un autre projet). Le responsable atteint l'album par les accesseurs
  gardés comme tout le monde — en LECTURE depuis la tranche 3c. **« Retirer du projet »** (`POST /api/albums/{id}/retirer-du-projet`)
  est le geste du responsable — et de l'administrateur — sur la COMPOSITION : l'album quitte
  toutes les collections de son projet, quels qu'en soient les propriétaires, et part au
  fonds avec son travail, comme sorti de sa dernière collection (son projet écrit sur lui,
  ses `rejoindre` et ses demandes d'en partir clos) ; un administrateur le rend. Chaque fin
  d'emploi s'écrit au nom de qui retire, puis UN acte sous le document (`retire_du_projet`)
  que `GET /api/fonds` relit (`retire_du_projet`, qui et quand). L'acte photographie les
  PROPRIÉTAIRES de chaque collection quittée (`autorisation.proprietaires_de`) : l'avis ne
  se lit que par eux — un login, ou un groupe dont on est membre —, un propriétaire nommé
  après ne lit pas les anciens (le pilotage, 2026-10-25). Retirer CLÔT les demandes de
  repartir de zéro qui visaient la copie, refusées au nom de qui retire — comme tout envoi
  au fonds, la sortie de sa dernière collection comprise
  (`database.clore_rejoindre_d_une_copie_au_fonds`) ; celles de la supprimer restent,
  l'administrateur en décide au fonds. 403 nommé à qui lit l'album
  sans gérer son projet, 409 nommés dans un bac à sable, sur le jeu, sur une copie déjà
  gardée. Ce paragraphe et le suivant renversent aussi une moitié de « le projet ne borde
  rien des collections, hors sa base » (point du projet, plus bas) : le responsable a la
  main sur la composition et l'effacement de TOUTES les collections de son projet.
- **Prendre un document, REJOINDRE un travail** (COL-3, tranche 3a ; D3, D4 stricte, D9,
  D10, D11, Hugo, 2026-10-17). Une collection PREND des documents
  (`POST /api/collections/{id}/prendre`, une liste, le résultat document par document :
  `fait`, `demande`, `refuse`) ; `POST /api/projets/{id}/prendre` fait la même prise pour la
  collection de BASE du projet, que le client n'a pas à connaître. Trois réponses par
  document. *Partir de zéro* — une copie vierge — se fait sans rien demander à qui LIT déjà
  une copie du document dans le projet, et à la portée totale ; sinon le RESPONSABLE du
  projet le DEMANDE (genre `entree_documents`, motif obligatoire, une demande pour tous les
  documents d'une prise), et un administrateur répond DOCUMENT PAR DOCUMENT ou « tout
  accepter » (`ReponseIn.document_id`) — la demande se clôt à la dernière réponse,
  `acceptee`, `refusee` ou `partielle`, et chaque ligne acceptée dit sa copie (`copie_id`).
  *Rejoindre* une copie qu'on LIT — la ranger ici — est immédiat pour qui ADMINISTRE
  chacune des collections où elle vit (`Portee.clause_rejoindre_directe` ; une collection
  sans propriétaire n'est tenue que par la portée totale ; la base, par ses propriétaires
  dérivés) ; sinon il se DEMANDE (genre `rejoindre`) au propriétaire — à un administrateur
  seul quand aucun propriétaire ne tient toutes les collections de la copie, ce que la
  réponse dit (`repondra`, `database.un_proprietaire_tient_toute_la_copie` ; pas de
  consentements multiples dans la 3a, Hugo, 2026-10-17). Il les lit
  (`GET /api/collections/{id}/demandes`, avec qui demande et pour quelle collection
  d'arrivée, accepté par écrit) et y répond (`Portee.peut_repondre_a` : la première
  demande à laquelle répond qui ne tient pas le fonds) dans l'onglet *Albums* de SA
  collection, dans la Bibliothèque — le bloc ⚑, « Accepter / Refuser », pour les seules
  demandes `repondable` (cf. le tableau des surfaces). Ranger la copie dans la collection
  d'arrivée par un autre chemin — une portée totale qui coche la case — y répond : la
  demande se clôt acceptée (`database.clore_rejoindre_d_un_rangement`, appelé par
  `ranger_copie`). **L'Administration les rend
  TOUS** (écran de la 3a, tranché par Hugo sur maquette le 2026-10-17) : « À faire » montre
  les cinq genres — les deux suppressions, l'entrée, le rejoindre, le retour —, chacun avec
  SES mots et SES boutons (`BDSuppression.genreDemande`) et une couleur de tranche par
  genre ; l'entrée se répond document par document, « Tout accepter (n) », « Refuser le
  reste », le rejoindre « Accepter : ranger aussi dans … » / « Refuser », le retour « Rendre
  à … » / « Garder au fonds ». « Détruire / Garder » n'appartient qu'à la suppression d'un
  document : la relecture croisée du serveur avait trouvé une entrée présentée en
  suppression et ACCEPTÉE par « Détruire », d'où le filtre qui ne laissait passer que les
  suppressions, levé avec cet écran. « À regarder » porte toute demande avec son genre, et
  ne dit « suppression » que d'une suppression. **Cocher une case de « Sur les
  collections » est ce geste** : `PUT /api/albums/{id}/collections/{cid}` demande désormais
  de LIRE la copie (et non d'y écrire) et répond 202 avec la demande quand il ne range pas ;
  la case passe alors indéterminée, « demandé », et `GET /api/albums` le redit album par
  album (`rejoindre_demande` : les collections d'arrivée d'un rejoindre qui attend, parmi
  celles où l'appelant écrit). *Reprendre* une copie
  du projet gardée au fonds se demande, même par le responsable : un RETOUR, un genre à lui
  (`database.DEMANDE_RENDRE`, `rendre_copie` — l'écran de la 3a ; le serveur de la prise
  en faisait une ligne d'entrée), déposé par la réponse `reprendre` de la prise, que la
  fiche du projet joue par « Demander à la rendre… ». Une demande par COPIE, et une seule en
  attente par copie, quelle que soit la collection nommée (`socle._retour_en_attente`) ; un
  administrateur répond « Rendre à … » (la copie revient, avec son travail) ou « Garder au
  fonds ». Il se clôt refusé quand la copie est détruite, accepté quand elle quitte le
  fonds par n'importe quel autre chemin : la clôture vit dans `database.ranger_copie`
  (`clore_retours_d_une_copie_rangee`), la porte de TOUT rangement — « Rendre » de la fiche
  du document, la reprise directe, l'acceptation d'un `rejoindre` ou d'une entrée, l'outil
  en ligne de commande (relecture croisée : elle vivait chez deux appelants sur cinq). La
  demande close dit alors la collection où la copie est RÉELLEMENT revenue (ses colonnes
  `collection_id` / `collection_nom` réécrites — un retour n'a qu'une ligne, et la demandée
  reste dans l'`avant` de l'événement qui la clôt). L'administrateur lit sous un retour de
  quelle collection la copie était sortie (`sortie_de`, la fin de son dernier emploi au
  journal, dans `GET /api/demandes`) : il ne rend pas dans une base ouverte, sans le savoir,
  un travail fait dans une collection fermée. Et une copie qui PART au fonds clôt les
  `rejoindre` qui la visaient (`database.clore_rejoindre_d_une_copie_au_fonds`, refusés au
  nom de qui l'a retirée, par la route comme par l'outil) : accepter l'un d'eux l'aurait
  rendue sans son responsable — la reprendre relève du retour. La fiche du projet lit ses
  copies gardées par `GET /api/projets/{id}/copies-gardees` — à qui GÈRE le projet : la
  notice de la copie, depuis quand elle est gardée (le journal), le retour qui l'attend ; ni
  qui l'a retirée, ni d'où. L'administrateur reprend directement. Qui NOMME quoi : la
  portée totale et le responsable du projet d'arrivée nomment tout document du fonds — ils
  en lisent les NOTICES (`GET /api/fonds/notices`, `Portee.peut_lire_les_notices` : titre,
  série, auteur, et aucune autre clé ; cherchées sans égard aux accents, par pages ; pour
  un projet qu'on gère, `dans_le_projet` et `garde_au_fonds`, jamais dans quelle
  collection) ; tout autre écrivain ne nomme qu'un document dont il lit une copie dans le
  projet, et un autre lui est INTROUVABLE (404, le même qu'un identifiant qui n'existe pas,
  et la prise entière s'arrête). La source nommée d'une copie vierge est une copie du
  projet d'ARRIVÉE, sauf portée totale : sinon refus nommé, qui renvoie à la demande du
  responsable. Reprendre se refuse de la même phrase, qu'une copie soit gardée ou non, à
  qui n'est ni responsable ni administrateur. La ROUTE des entrées d'un projet existe pour
  son responsable (`GET /api/projets/{id}/demandes`, le demandeur nommé à lui-même et à la
  portée totale seulement), retours compris (`genre`) ; la fiche du projet les montre — « Au
  fonds · n demandes », leur état (en attente, acceptée, refusée, acceptée en partie) et
  leur détail document par document. `copie.creee_par`
  d'une copie née d'une ENTRÉE acceptée est le DEMANDEUR, pas l'administrateur qui
  accepte, et la naissance de cette copie, journalisée par l'administrateur, n'est pas un
  travail d'autrui (`autorisation._SQL_NAISSANCE_D_UNE_COPIE`, borné à cet acte) : le
  demandeur la supprime seul (Hugo, 2026-10-17). Une prise directe reste créée par qui la
  fait. Supprimer une collection refuse les demandes qui la nomment comme arrivée (son
  identifiant se réattribue) ; détruire une copie clôt les `rejoindre`, les retours et les
  lignes de reprise qui la visaient — la ligne seule, l'état de l'entrée recalculé. Un ménage
  d'images qui n'obtient pas le verrou laisse les fichiers et le dit au journal du serveur :
  la destruction validée répond son succès. Trois genres naissent d'un geste — l'entrée,
  le rejoindre, le retour — et ne se déposent pas par `POST /api/demandes` (422 nommé).
- **En PARTIR d'un travail, REPARTIR DE ZÉRO** (COL-3, tranche 3b ; E1 à E9, Hugo,
  2026-10-20 ; l'écran attend sa maquette, E10). *En partir* est une quatrième réponse de
  la prise, `amorcer` : une copie à soi, amorcée avec le travail d'une copie jusqu'à un cran
  (`database.CRANS` : `images` · `decoupage` · `transcription` · `grammaire` ·
  `annotations` ; la validation ne suit jamais), par `database.creer_copie` →
  `copier_le_travail`. AUCUN événement n'est recopié (E3) : chaque région copiée dit sa
  source dans `region_origine` (v32), et la règle de suppression remonte la chaîne — la
  sixième source de `autorisation._sources_du_travail`, bornée dans le temps et par le
  cran. Seuls les termes visibles depuis la collection d'arrivée suivent, le reste est
  COMPTÉ (E5, l'aperçu `GET /api/albums/{id}/amorcer/apercu` : des nombres, jamais un
  libellé) ; les personnages suivent (E6). Dans le projet, la règle de `rejoindre` (E4) :
  immédiat pour qui administre chaque collection de la source, sinon une demande
  `amorcer` au propriétaire. ENTRE DEUX PROJETS (E7), la demande ne nomme PAS la source : le
  responsable du projet d'arrivée prend en `amorcer` sans `album_id` — un document et un
  cran —, et la ligne est TOUJOURS une demande, d'un genre à elle
  (`amorcer_entre_projets`), sans `repondra` : le JSON brut de la prise et de
  `GET /api/projets/{id}/demandes` est le même, qu'un autre projet tienne ce travail ou non
  (`tests/test_amorcer_entre_projets.py`, deux instances). L'adressage se lit au moment où
  l'on en a besoin (`database.projets_qui_tiennent` : une copie RANGÉE, hors projet isolé,
  travaillée jusqu'au cran — `niveau_de_travail`) ; le responsable d'un tel projet la lit
  dans `GET /api/projets/{id}/demandes-recues` (qui demande, le projet d'arrivée, celles
  de ses copies qu'il LIT) et y répond par la route commune — accepter nomme SA copie
  (`ReponseIn.album_id`), une copie qu'il LIT (relecture croisée de la 3b, constat 2 :
  gérer un projet n'en ouvre pas les collections, et le travail d'une collection fermée
  passait sinon dans un autre projet) ; la copie neuve est au demandeur. Tout responsable
  d'un projet qui tient ce travail en devient destinataire — c'est la forme (c) d'E7, qui
  ne nomme pas la source — et le premier REFUS ferme la demande pour tous (Hugo,
  2026-10-25, inchangé) ; l'administrateur en recours, qui lit à qui elle s'adresse
  (`sources`). Une correction grammaticale recopiée ENTRE deux projets arrive SANS auteur
  (Hugo, 2026-10-25) et se lit « recopiée » (`corr_recopiee` de
  `GET /api/regions/{id}/tokens`) ; dans un même projet, l'auteur reste. « Recopiée » est
  une marque EXPLICITE, `recopiee` (v36), posée par `copier_le_travail` sur chaque couche
  reprise — correction, annotation, locuteur, présence (`COUCHES_RECOPIEES` ; l'attribut de
  case jusqu'au basculement d'ANN-7) — et
  non une date (décision du pilotage, 2026-10-25 : la date confondait un geste fait dans la
  même seconde, et la validation la réécrivait). Elle vit avec la ligne : la corriger la
  remet à 0, la VALIDER non — valider une correction recopiée n'en fait pas l'auteur (ni
  l'auteur de la source, ni le validateur entre deux projets), elle passe `valide`, et qui
  l'a validée se lit au journal. La sixième source ne compte une couche d'annotation que
  tant que la couche RECOPIÉE vit : une couche posée ensuite ne ranime pas celle de la
  source. Une PASSE de grille recopiée porte la même marque (`passe.recopiee`, v37, ANN-7 ;
  relecture croisée, constat 2), que la règle de suppression lit pour la surface d'une
  planche au lieu de l'absence d'un acte `passe` — qui l'oubliait dès qu'une autre passe y
  était marquée —, et sur une région pour dire si la passe recopiée VIT encore (une passe
  posée ensuite ne ranime pas celle de la source) ; la marquer de nouveau la garde, la
  rouvrir puis la marquer pose une ligne neuve à 0. Et un relevé de SURFACE recopié
  compte, outre son auteur et son dernier modificateur à la source (`modifie_par`), les
  actes faits sur son relevé SOURCE avant la copie, par la chaîne d'`origine_id` et les
  planches de l'album source — un relevé source retiré depuis compte encore —, doutes
  exceptés : ils ne suivent pas la copie (constat 3 et contre-relecture, le patron de la
  sixième source). Sur une région, l'acte dit sa couche : une passe vit par la passe
  recopiée, un relevé par SA copie (`origine_id`) au premier maillon et par tout relevé
  recopié au-delà (la forme fermée), et un doute jamais. *Repartir de zéro*
  (E8) ramène une copie — ou UNE planche, Hugo, 2026-10-21 — à un cran plus bas que ce
  qu'elle porte (`POST /api/albums/{id}/repartir`, `POST /api/planches/{id}/repartir`) :
  l'inverse de l'échelle, `validee` part, `verrouillee` reste, l'index suit
  (`database.repartir_de_zero`) ; sous la règle de l'effacement (point précédent), sinon
  une demande `repartir`, motif et certification obligatoires — au responsable du projet
  depuis la tranche 3c (F4), une planche comprise (F5, `planche_id` ; elle n'en avait pas,
  B4). UN acte sous le document
  (`repartir`), non annulable, que Ctrl+Z lit pour ne pas remonter au-delà (§ Annulation),
  et qui n'est pas un travail sur l'album (§ Journal de provenance).
  **Ce que l'écran de la 3b (tranché par Hugo sur maquette le 2026-10-25) lit du
  serveur** : dans `GET /api/albums`, deux DONNÉES de plus, à qui écrit dans la copie (ou
  peut l'effacer, depuis la tranche 3c) —
  `derniere_copie` (aucune autre copie vivante hors projet isolé : la règle de
  l'effacement dite album par album) — et pour tous `repartie` (le dernier acte `repartir`
  sur l'album entier : cran, d'où, date ; QUI, à qui écrit et à la portée totale seulement) ;
  les aperçus des deux panneaux, `GET /api/albums/{id}/repartir/apercu` (ce qui part,
  `database.compter_repartir`, égal aux comptes de l'acte ; le plus haut travail ; direct ou
  demandé) et `GET /api/albums/{id}/retirer-du-projet/apercu` (collections quittées, leurs
  propriétaires, qui y a travaillé) ; l'avis d'un retrait à chaque propriétaire d'une
  collection quittée, `GET /api/collections/{id}/retraits`, jusqu'à « Vu »
  (`POST …/retraits/{acte}/vu`, mémorisé par LOGIN dans `retrait_vu`, v36 — le journal
  est append-only, un « vu » n'est pas un acte) ; entre deux projets, toutes les copies
  rangées du projet source (`tient`, `apercu`) et, pour l'administrateur, qui attend
  (`sources[].responsables`).
- **L'accès que le PROJET tient sur sa base se LIT là où l'on regarde qui entre** (COL-3,
  écran de la 3a ; forme tranchée par Hugo sur maquette le 2026-10-17 — l'esprit d'AUTH-4,
  « inévitable, mais pas invisible »). La relecture croisée de la v31 l'avait relevé : un
  propriétaire de la base croyait son cercle restreint alors que tous les membres y
  écrivaient, rien n'étant écrit dans `collection_acces`. `autorisation.acces_derives`
  dit ces accès ligne par ligne — les responsables propriétaires, les membres au niveau
  `acces_membres` —, la règle de `Portee.__init__` écrite à côté d'elle, une LECTURE et non
  une question ; `GET /api/collections/{id}/acces-du-projet` les rend aux mêmes bornes que
  `…/acces` (à qui ADMINISTRE la collection : 404 à qui ne la lit pas, 403 nommé sinon),
  séparée de `…/acces` parce que celle-ci est aussi la réponse du `PUT` et du `DELETE`
  d'un accès, avec `gerable` (`peut_gerer_projet`). « Qui entre » d'une base se lit en DEUX
  GROUPES, « Par le projet · n » puis « Entrés ici · n », sans teinte, dans ses deux
  montages ; les lignes dérivées n'ont ni case, ni ✕, mais « Régler dans le projet ↗ ».
  Toute AUTRE collection aussi, dès qu'un responsable du projet la lit sans y être entré
  (UX-20, Hugo, sur maquette, 2026-11-03) : sa lecture dérivée (F1) se lit « Par le
  projet », une note dit que les responsables lisent toutes les collections du projet, et un
  responsable entré ici n'y figure pas une seconde fois (`parGroupes`). Le
  409 « dernier propriétaire » compte les responsables du projet (`_compte_proprietaires`) :
  la dernière ligne explicite d'une base dont le projet a un responsable se retire. Et « 👥
  Comptes et groupes » montre ces accès, marqués `par_projet` (`par: "projet"` dans la fiche
  d'un compte, propriétaires dérivés d'une collection compris) ; le verdict de départ d'un
  compte compte ses entrées de projet (`entrees_projet`, `comptes.traces`) et les bases dont
  il est le SEUL propriétaire par le projet, « Départ » dit de le retirer du projet, et
  « compte absent » vaut aussi pour un compte qui n'a qu'une entrée de projet. La fiche d'un projet règle
  sa position (« Ce que la base ouvre aux membres », trois radios, une phrase dite AVANT
  d'appliquer : resserrer n'efface rien, ouvrir dit à combien d'entrées), et « + Nouveau
  projet » pose la question, « ouverte » présélectionnée (`POST /api/projets` reçoit
  toujours `acces_membres`) ; `GET /api/projets` rend à qui gère la base (`base`, sa
  position) et le nombre de membres non responsables (`nb_membres`) ; les trois positions et
  leurs phrases vivent dans `lib/projet.js` (`POSITIONS`), mesurées contre
  `autorisation.ACCES_MEMBRES` par `tests/test_projet_ecran.py`.
- **Aucun album hors collection** (`database.collection_par_defaut`) : un orphelin ne
  correspondrait à aucune règle, et il faudrait inventer une politique dans le code. La
  création d'album accepte `collection_id` et retombe sinon sur la collection de repli.
  **Renversé le 2026-10-16** (COL-3, tranche 2) : un album hors de toute collection est une
  copie GARDÉE AU FONDS — supprimée de sa dernière collection, ou importée au fonds par un
  administrateur (`POST /api/albums` avec `au_fonds`, réservé à la portée totale, la seule
  création sans collection). Aucune politique n'est à inventer pour elle : c'est celle d'un
  album qu'aucune collection n'ouvre — invisible de toute portée non totale, refusé à
  l'export (409 nommé). La création ordinaire retombe toujours sur la collection de repli.
- **404, jamais 403** : « existe mais pas pour vous » révèle la composition du corpus.
  Corollaire d'ergonomie : une portée vide rend l'app indistinguable d'un corpus vide, d'où
  le bloc `acces` de `GET /api/moi` et le bandeau `.portee-vide` injecté par `theme.js`.
  Il distingue **quatre** situations et non deux : aucun en-tête d'identité ne parvient
  (forward_auth muet) ; une identité mais l'en-tête des groupes NON REÇU ; une identité et
  cet en-tête REÇU VIDE ; une identité AVEC ses groupes, dont aucun n'a d'accès. La liste
  des groupes EST le diagnostic, et c'est le seul endroit où elle sert : `GET /api/moi` les
  renvoyait depuis INFRA-2 sans qu'aucune surface les lise. **Le bandeau RAPPORTE ces
  observations et n'explique aucune cause** (réécrit le 2026-09-06). Il disait autrefois
  « le proxy pose `Remote-User` sans `Remote-Groups` » alors que `autorisation.groupes()`
  fait `headers.get("Remote-Groups") or ""` — un en-tête ABSENT et un en-tête VIDE y
  arrivaient identiques —, et un test verrouillait cette formule fautive.
  **L'ambiguïté était celle du CODE, jamais celle du protocole** (AUTH-8, 2026-09-07) :
  `autorisation.entete_groupes_recu()` distingue `None` de `""` et publie la différence
  dans `acces.entete_groupes` (True reçu, False manquant, `null` hors proxy) ; le contrat
  de `groupes()` ne change pas — elle rend une liste, et la différence voyage à part.
  **La MESURE a été faite le 2026-09-09, et elle RÉFUTE la lecture des sources.** On tenait
  de `handleAuthzAuthorizedStandard` — qui pose l'en-tête inconditionnellement dès qu'il y
  a un login — qu'un compte sans groupe le recevrait PRÉSENT ET VIDE, et donc que son
  absence signalait une panne de recopie rendant tous les accès par groupe inopérants. La
  phrase qui l'annonçait s'avertissait elle-même : « lire un dépôt n'est pas mesurer un
  déploiement ». Deux comptes derrière le proxy réel ont tranché — avec un groupe,
  `entete_groupes: true` ; sans aucun groupe, **`false`**. L'en-tête n'arrive pas vide, il
  n'arrive pas ; et comme le premier compte prouve que la recopie FONCTIONNE, l'absence
  n'est pas une panne mais la forme que prend le vide. **Sur ce déploiement, la troisième
  situation ne se produit donc jamais et la deuxième est le cas ORDINAIRE d'un arrivant** —
  le bandeau l'envoyait « vérifier côté proxy », c'est-à-dire chercher une panne
  inexistante, à quelqu'un dont le proxy va bien. Corrigé le 2026-09-10 : la ligne rapporte
  le fait ET sa limite. Les quatre branches restent dans le code — un déploiement configuré
  autrement peut produire le vide —, et le test ne verrouille plus aucune FORMULATION : il
  exige deux propriétés, que la ligne ne CONCLUE pas, et que les deux états du fil restent
  distincts à l'écran. Une garde réécrite d'après le texte qu'elle juge devient un miroir.
  **Ce qui reste ouvert est de savoir QUI, d'Authelia ou de Caddy, laisse tomber l'en-tête
  vide** — sans effet sur ce que le bandeau peut dire : il ne lit que ce que le portail
  transmet pour la personne connectée, et la lecture de l'annuaire (AUTH-6), réservée à la
  vue d'administration, ne l'alimente pas. L'arbitrage à deux degrés, lui, a payé
  autrement qu'attendu : le bandeau NOMME les quatre situations mais ne se déplie d'office
  que pour la seule panne CERTAINE, l'absence d'identité — n'avoir pas déplié sur un
  diagnostic non mesuré est ce qui a rendu ce défaut discret plutôt que criant. **Et il
  s'adresse d'abord à qui est BLOQUÉ, pas à qui répare** : des libellés humains et UNE
  ligne technique, sous un `<details>` replié.
- **Un pouvoir inévitable, mais pas invisible** (AUTH-4, v25) : un administrateur lit et
  écrit toute collection **sans figurer** dans `collection_acces` — sa portée totale
  court-circuite la table. Ce n'est pas un défaut, c'est la vérité de tout auto-hébergement ;
  c'est son INVISIBILITÉ qu'on ferme. Le panneau des accès le DÉCLARE, en nommant les
  groupes lus dans `GET /api/moi` plutôt qu'une constante recopiée, et le bandeau de portée
  vide nomme enfin un destinataire — `BD_REFERENT_NOM` / `BD_REFERENT_CONTACT`, dans
  l'environnement et non en base, parce que c'est le seul référent qu'une portée VIDE
  puisse lire. **Un référent est une ADRESSE et non un droit** : le désigner est un geste
  de PROPRIÉTAIRE (`peut_administrer`, pas `peut_ecrire`), n'accorde rien et ne retire
  rien — `autorisation.py` n'entre pas dans le chantier, faute de quoi on aurait glissé
  vers le cloisonnement entre administrateurs, écarté. `collection.referent_nom` est
  DISTINCT de `responsables`, qui est scientifique, porte un ORCID et part au dépôt : un
  test vérifie que le référent ne sort d'AUCUN artefact (IIIF, crosswalk,
  `metadonnees_collection` JSON **et** CSV — deux chemins distincts du même outil).
  **Rien de tout cela en mono-poste** : sans proxy aucun groupe n'est lu, donc `acces.
  groupes_admin` est vide — nommer `bd-admins` là où l'on est seul distinguerait deux rôles
  qui n'en font qu'un.
- **Le PROJET est un étage AU-DESSUS des collections, et il ne borde rien de ce qui
  précède — hors sa collection de BASE** (COL-3, tranche 1, v29, 2026-10-10 ; la base :
  tranche 3, v31, D10). **RENVERSÉ en partie le 2026-10-21** (tranche 3b, Hugo) : le
  RESPONSABLE a désormais la main sur la composition et l'effacement de TOUTES les
  collections de son projet — il efface sans demande un album du projet hors de sa dernière
  copie, le retire du projet, et décide si ses membres créent des collections (cf. « Qui
  EFFACE sans demander » et « Créer une collection », plus haut) ; il consent, entre deux
  projets, à ce qu'on parte de son travail (E7). **Et RENVERSÉ encore le 2026-10-26**
  (tranche 3c, v38 ; F1, F2, Q1, Q3, Hugo) : le RESPONSABLE LIT toutes les collections de son
  projet — une lecture DÉRIVÉE dans `Portee.__init__` (`collections_des_projets`, hors bacs à
  sable), jamais recopiée, qui n'ouvre ni l'écriture, ni l'export, ni « Qui entre » ;
  `acces_derives` la dit, une ligne `lecture` par responsable sur toute collection qui n'est
  pas la base ; E7 ne part que des collections où il ÉCRIT (F6). Et l'on n'entre dans une
  collection que si l'on est du PROJET de la collection, la base et le repli compris
  (`database.est_du_projet_par_reference`, la référence exacte — un compte qui n'en est que
  par un groupe n'entre pas par son login, Q2) : `PUT …/acces` et
  `gerer_collections.py creer --proprietaire` refusent par un 409 nommé, et créer une
  collection aussi, hors portée totale et hors bac à sable, à qui n'est du projet que par un
  groupe — elle serait à lui par son login (relecture croisée de la 3c, constat 1 : « entrez
  par votre login ») ; qui SORT du projet
  perd ses accès de collection, journalisés (`delien`), 409 nommé s'il est le dernier
  propriétaire de l'une d'elles ; le propriétaire d'une collection lit les NOMS des membres
  du projet, sans les rôles (`membres` de `GET …/acces-du-projet` ; ses `lignes` nomment
  déjà les responsables, propriétaires de la base et lecteurs des autres collections). La v38 fait entrer dans
  son projet, au rôle `membre`, tout principal qui y tenait un accès de collection hors
  projet (ni bac à sable ni jeu) — et donc dans la BASE du projet au niveau `acces_membres` :
  qui ne lisait qu'une collection peut écrire, après elle, dans une base ouverte ; voulu (le
  pilotage, 2026-10-27, sur « les faire entrer » de Hugo ; 0 accès concerné en production). Ce qui reste vrai : être MEMBRE d'un projet n'ouvre aucune
  AUTRE collection que sa base, et les clauses qui filtrent les données ne connaissent pas
  les projets. Une collection appartient à UN projet et
  n'en change pas — aucune route ne la déplace — ; on EST d'un projet, `membre` ou
  `responsable` (`projet_acces`, le patron de `collection_acces` un étage plus haut :
  toujours une RÉFÉRENCE à un login ou à un nom de groupe, jamais une appartenance ; le
  responsable est membre, cumulé dans `Portee.__init__` comme les niveaux). **Il se nomme,
  il se règle, on y crée une collection — et il ouvre UNE collection, sa BASE** (D10,
  tranché par Hugo le 2026-10-17, v31 ; ce paragraphe disait jusque-là « être d'un projet
  n'ouvre ni ne ferme AUCUNE collection »). Tout projet naît avec elle (`collection.base`,
  un DRAPEAU : elle se renomme, ne se supprime pas — 409 nommé, route et outil —, ne change
  pas de projet ; elle naît NEUVE et vide, le projet de repli compris — aucune collection
  existante ne devient une base, ni la « Collection par défaut », décision de Hugo du
  2026-10-17 sur le constat 1 de la relecture croisée). Ses responsables en sont PROPRIÉTAIRES ; ses membres y entrent au niveau
  `collection.acces_membres` (`ecriture`, `lecture`, ou NULL — protégée) — sauf la ligne de
  membre qui règle le SIEN (AUTH-15, v41, Hugo, 2026-12-10 : `projet_acces.acces_base`,
  « par défaut » · `lecture` · `ecriture` · « aucun accès », NULL pour « par défaut », posé
  par `PUT …/membres` et refusé par un 422 nommé dans un bac à sable ; la ligne du COMPTE
  l'emporte sur celles de ses groupes, dans les deux sens, et sans elle le plus généreux des
  groupes gagne — `autorisation.niveau_dans_la_base`) ; « aucun accès » ferme la base et
  rien d'autre : la personne reste du projet, et une ligne « Entrés ici » de la base s'y
  AJOUTE ; les deux sont
  DÉRIVÉS dans `Portee.__init__` à partir de `autorisation.bases_des_projets`, jamais
  recopiés dans `collection_acces` : qui sort du projet sort de la base, un responsable
  rétrogradé n'en est plus propriétaire, un groupe membre y fait entrer les siens, et
  `pour_export` ne redérive rien. La position se pose à la création (`acces_membres` de
  `POST /api/projets`, `ecriture` si omis — la valeur que l'écran présélectionnera ; un
  projet naît sans membre, donc rien ne s'ouvre à ce moment-là) et se règle par qui gère le
  projet (`PUT /api/projets/{id}/acces-membres`), écrite au journal comme un accès (`lien`
  sous `collection_acces`, la base pour cible). La migration donne à chaque projet
  existant une base NEUVE, vide et PROTÉGÉE : rien ne s'ouvre au déploiement — ses
  responsables ne reçoivent qu'une collection vide. **Ce que la dérivation emporte**
  (constaté par la relecture croisée du 2026-10-17, sans être jugé faux) : ce sont des
  niveaux de collection ORDINAIRES, et tout ce qui se lit sur eux suit. Un membre d'une base
  OUVERTE « écrit quelque part » (`peut_ecrire_quelque_part`) : il gagnait l'édition du
  vocabulaire GLOBAL (`peut_ecrire_terme(None)`, retirée par le basculement d'ANN-7) et gagne
  l'accès à `GET /api/analyse/accord-inter`
  sur les albums de la base — des conséquences d'AUTH-2 et d'AUTH-1, neuves pour un simple
  membre de projet, qui n'ouvrait rien jusque-là. Et la propriété DÉRIVÉE du responsable
  donne tout ce que donne une propriété : décrire la collection, régler sa diffusion, son
  référent, ses accès dans « Qui entre », l'exporter d'office (DROIT-2), la déposer sur
  ShareDocs, lire les groupes de l'annuaire proposés pour elle. Ce qu'il NE fait PAS reste la
  moitié qui compte : aucune AUTRE collection du projet ne s'ouvre à qui en est simple
  membre (ni `clause_album`, ni `clause_terme` jusqu'au basculement d'ANN-7, ne connaissent
  les projets — elles lisent les
  ensembles que la dérivation a remplis ; le responsable les LIT depuis la tranche 3c) ; un
  accès de collection se passait d'être du projet jusqu'à la tranche 3c (F2 : plus
  maintenant) ; et `GET /api/moi` n'en dit rien. Lire une
  collection permet seulement de NOMMER son projet (nom, description) — la visibilité
  DÉRIVÉE de `clause_projet`, sans laquelle l'écran montrerait une collection d'aucun
  projet ; ni ses membres, ni ses autres collections. **Deux pouvoirs, et le second ne
  découle pas du premier** — la séparation d'AUTH-3, un étage plus haut. RÉGLER qui est d'un projet
  (`peut_gerer_projet`) : son responsable, et l'administrateur qui passe outre — faire
  entrer, faire sortir, nommer un autre responsable. DÉCIDER quels projets existent
  (`peut_decider_des_projets`) — créer, renommer, supprimer : une portée TOTALE,
  l'administrateur et le mono-poste ; la question ne prend pas d'identifiant, et c'est son
  sens. Un responsable ne renomme donc pas le sien : ce nom se lit sur l'écran de tous.
  Trois **409 qui se nomment** : supprimer le projet de repli, supprimer un projet qui
  porte encore une collection — sa base ne compte pas tant qu'elle est vide : elle part avec
  lui ; portant un album, elle le retient par un refus qui la nomme —, retirer ou
  rétrograder son DERNIER responsable — mais un
  projet peut NAÎTRE sans responsable, comme une collection sans propriétaire. **Un
  quatrième depuis le 2026-10-16** (COL-3, tranche 2) : supprimer un projet qu'un album
  désigne encore (`albums.projet_id`) — une copie gardée au fonds, à détruire d'abord depuis
  le fonds, ou, sur une base retouchée, un album rangé dans la collection d'un autre projet ;
  le refus compte les deux cas à part. Les refus de la suppression vivent dans
  `socle._supprimer_projet`, que traverse aussi la réponse à la demande d'un responsable :
  **le responsable, qui ne supprime pas son projet, en DEMANDE la suppression** (décision
  B5, motif obligatoire, sans certification — un projet ne se supprime que vide), et un
  administrateur y répond dans le fonds.
  `socle._get_projet` est le jumeau de `_get_collection` : 404 sur un projet qu'on ne
  voit pas, 403 NOMMÉ sur un projet qu'on voit sans le gérer. **Le projet de repli se
  désigne par un DRAPEAU (`projet.repli`), jamais par son nom** : il est fait pour être
  renommé, là où la collection de repli des albums créés sans collection se désigne par un
  nom réservé (`collection_par_defaut`) — elle n'est PAS la base du projet de repli, qui a
  la sienne, neuve, créée par `projet_par_defaut` sur une base neuve et par la migration
  v31 sur l'existant ;
  `database.NOM_PROJET_DEFAUT` n'est que le nom sous lequel il naît. `collection.projet_id`
  est NULLABLE — SQLite n'ajoute pas par `ALTER` une colonne `NOT NULL` qui porte une clé
  étrangère, et des tests posent une collection par `INSERT` brut — et NULL se lit « le
  projet de repli » à UN endroit, `database.sql_projet_de`, qu'`autorisation.py` importe :
  deux écritures de la règle finiraient par ne plus répondre pareil à une collection sans
  projet nommé. Créer une collection dans le repli ne demande toujours qu'une identité ;
  dans un AUTRE projet il faut en être (`est_du_projet`). **Le rangement ne TRAVERSE pas
  les projets** (`database.rangement_traverse`, un 409 nommé, par la route comme par
  `gerer_collections.py`) : c'est ce qui garde à chaque album UN projet. La
  `justification` — pourquoi ce projet existe — ne se rend qu'à qui le GÈRE, comme la
  liste de ses membres : les autres ne reçoivent pas la clé du tout, une clé à `null` ne
  se distinguant pas d'une justification jamais écrite. **Rien du projet ne sort au
  dépôt** : il n'est ni une unité de dépôt ni le titre d'un export — la collection l'est —,
  `projet` et `projet_acces` sont dans `tools/_commun.CIBLES_RETENUES` (leurs actes sont
  tracés au journal A3, `projet_acces` en `lien`/`delien` non annulables), et
  `test_le_projet_ne_sort_d_aucun_artefact` le JOUE sur les exports d'album, la voie du
  dépôt et les outils de sortie. La
  migration fait de l'instance d'hier le premier projet : toutes les collections y
  entrent, quiconque tenait un accès de collection en devient membre — une photographie
  du jour, sans aucun responsable désigné. Ce qui vient ensuite (le fonds, les demandes,
  prendre un document, la Recherche et l'Exploration bornées au projet) n'existait pas le
  2026-10-10 ; le fonds et les demandes sont arrivés le 2026-10-16 (tranche 2, points
  ci-dessus) — prendre un document et rejoindre un travail sont arrivés avec la tranche 3a ;
  la Recherche comme l'Exploration bornées au projet n'existent pas : cf.
  `pilotage/COL-3.md`. D'ici la tranche 4, l'administrateur et le
  mono-poste lisent encore dans la Recherche et l'Exploration le texte d'une copie gardée
  au fonds : leur portée totale la lit.
- **Une garde d'interface se pose sur l'ACTE, jamais sur l'écran qui le contient.** Le
  serveur distingue vingt-deux questions depuis le mode libre d'ANN-7, qui ajoute
  `peut_remanier_entree` (J5 (c)) — comptées sur `Portee` le 2026-11-06 (les `peut_…`, les
  `clause_…`, `est_du_projet`) : le compte tenu de proche en proche disait vingt, faute de
  `clause_repartir_directe` (tranche 3c), jamais comptée, et d'un pas du 2026-10-25 qui en
  sautait une ; vingt et une depuis le basculement, qui retire
  `clause_terme`, `peut_ecrire_terme` et `peut_remanier_tag`, vingt-deux depuis la tranche
  3c, qui retire `clause_destruction` (2026-10-26), vingt-trois jusque-là, dix jusqu'au
  2026-10-10 (`peut_lire` /
  `peut_ecrire` / `peut_administrer` / `peut_exporter`, `clause_album` /
  `clause_destruction` / `clause_terme` / `peut_ecrire_terme` / `peut_ecrire_quelque_part`
  / `peut_exporter_quelque_part`), quatorze jusqu'au 2026-10-16 avec les quatre du projet
  (`est_du_projet` / `peut_gerer_projet` / `peut_decider_des_projets` / `clause_projet`,
  COL-3), dix-sept jusqu'au 2026-10-17 avec les trois du fonds
  (`clause_suppression_directe` / `peut_tenir_le_fonds` / `peut_nommer_le_demandeur`,
  COL-3, tranche 2), et les trois de la prise (`peut_lire_les_notices` /
  `clause_rejoindre_directe` / `peut_repondre_a`, COL-3, tranche 3a), vingt jusqu'au
  2026-10-22, où s'ajoute `peut_remanier_tag` (ANN-8), vingt et une jusqu'au 2026-10-25
  avec `peut_ouvrir_un_bac_a_sable` (COL-4), vingt-deux avec `peut_creer_collection`
  (COL-3, tranche 3b, v36), vingt-trois avec `clause_grille` (ANN-7, tranche 1, v37 : lire le
  plan d'une grille — membre de son projet, lecteur d'un album d'un projet où elle est
  active, ou d'un album qui porte un de ses relevés ; le brouillon — et jusqu'au nom d'une
  grille qui n'a que lui — reste à qui gère le projet) ; la 3a donne aussi à
  `peut_nommer_le_demandeur` un second usage, nommer qui demande à qui doit CONSENTIR à un
  `rejoindre` (`consentement`), et la 3b à `peut_repondre_a` et `peut_nommer_le_demandeur`
  un genre de plus, la demande d'en partir entre deux projets (`projets`, ceux qui tiennent
  le travail). Le client en reçoit dix par une clé — six jusqu'au
  2026-10-16, sept jusqu'au 2026-10-17, huit jusqu'au 2026-10-22, neuf jusqu'au 2026-10-25,
  dix jusqu'au basculement d'ANN-7, qui retire `remaniable`, neuf jusqu'au mode libre —, et trois par la FORME d'une réponse (ci-dessous). La dixième (COL-3, tranche 3b) :
  `collection_creable`, projet par projet dans `GET /api/projets` — `peut_creer_collection`,
  posée sur le réglage du projet, que l'écran ne déduit pas du rôle ; et, pour qui gère,
  le réglage lui-même (`membres_creent_collections`). Une projet
  par projet, dans `GET /api/projets` : `gerable`
  (`mon_role` l'accompagne comme `mon_niveau` accompagne une collection : il dit sous quel
  rôle on y figure, et vaut `null` pour une portée totale, qui règle tout sans figurer
  nulle part). « Décider des projets » ne traverse par AUCUNE clé à lui : l'écran le lit
  dans `acces.total` de `GET /api/moi`, qui dit aujourd'hui la même chose sans que rien ne
  l'impose — d'où `tests/test_projet_ecran.py`, qui JOUE l'accord sous quatre identités.
  Trois collection par collection : `administrable` et
  `exportable` (DROIT-2), dans `GET /api/collections` et la liste des collections d'un
  album, et `ecrivable` dans `GET /api/collections` seule (AUTH-12, 2026-09-16 — la modale
  d'album et « ranger dans une collection » proposaient toutes les collections LUES, et
  choisir l'une d'elles répondait « introuvable »). Deux album par album, dans `GET /api/albums` (AUTH-10) :
  `destructible` et `ecrivable` — trois depuis le 2026-10-16, avec `partage` (COL-3) ; et
  `destructible` y a changé de sens ce jour-là : il répond `clause_suppression_directe`,
  « supprimer définitivement sans rien demander », et non plus `clause_destruction` ; et
  `effacable` depuis la tranche 3c (`clause_repartir_directe`, repartir de zéro sans rien
  demander : le responsable efface ce qu'il ne fait que lire). Le
  même jour, une DONNÉE de plus par album, qui n'est pas une question : `collections`, les
  collections où il est rangé (`id`, `nom`), pour que la Bibliothèque en calque filtre le
  corpus sans un appel par album (UX-18). Elle est bornée par `peut_lire` — la règle de
  `GET /api/albums/{id}/collections`, écrite UNE fois dans
  `socle._collections_lues_d_albums` et lue par les deux routes, en une requête quel que
  soit le nombre d'albums. Une collection qu'on ne lit pas n'y laisse ni nom, ni
  identifiant, ni place dans le nombre : la liste est PARTIELLE, comme celle d'un album, et
  ce qu'on peut faire dans chacune se croise avec `GET /api/collections`
  (`tests/test_appartenance_albums.py`, joué sous six identités et sur le JSON brut).
  Depuis la tranche 3a, deux DONNÉES de plus par album, qui ne sont pas des questions :
  `soeur` (le document a une autre copie vivante — un booléen, sans dire où ni laquelle,
  vrai seulement pour qui écrit dans la copie, la borne de `partage`) et
  `rejoindre_demande` (les collections d'arrivée d'un rejoindre qui attend, parmi celles où
  l'appelant écrit). Depuis UX-20, d'autres DONNÉES par album, que le catalogue lit :
  `couverture`, `copie_de` (l'album dont celle-ci est tirée S'IL EST DANS LA LISTE rendue,
  `null` sinon, comme pour une source détruite : un original qu'on ne lit pas ne se situe
  pas), `a_moi` (l'appelant a fait cette copie ou importé cet album) et, à qui écrit dans la
  copie et à la portée totale seulement, `copie_par` et `copie_par_nom` — absentes ailleurs,
  elles ne valent pas `null`. Et, collection par collection, `niveau_par_le_projet` : le
  niveau lu n'est que la lecture du responsable (F1), ce que le rail dit en toutes lettres.
  Les
  trois réponses qui passent par la forme : « tenir le fonds » se lit au statut de
  `GET /api/fonds` (200 ou 403), comme la version servie ; « nommer le demandeur », à la
  PRÉSENCE de `demandeur` et `demandeur_nom` dans la demande d'un album — absentes, elles
  ne valent pas `null` ; « lire les notices », au statut de `GET /api/fonds/notices`. La
  huitième clé (COL-3, tranche 3a) : `repondable`, demande par demande dans
  `GET /api/collections/{id}/demandes` — `peut_repondre_a`, posée sur la copie visée. Et
  `gerable` revient, collection par collection, dans `GET /api/collections/{id}/acces-du-projet`
  (écran de la 3a) : la même question que dans `GET /api/projets`, `peut_gerer_projet`,
  posée sur le projet de la collection — pour qu'une ligne dérivée ne mène à « Régler dans
  le projet » que qui le règle.
  La neuvième clé (ANN-8, 2026-10-22), `remaniable`, tag par tag dans `GET /api/lexique`, est
  partie avec sa route au basculement d'ANN-7 ; une `remaniable` revient avec le mode libre,
  entrée par entrée dans le plan d'une grille (`GET /api/grilles/{id}/versions/{n}`) —
  `peut_remanier_entree`, geste par geste, dans la version vivante d'une grille ouverte.
  Partout ailleurs, `peut_ecrire` ne traverse pas : l'UI découvre un refus
  d'écriture en recevant son 403. Tant que cette asymétrie tient, tout ce
  qu'on ajoute dans un panneau gardé hérite de sa garde **par défaut et non par décision** :
  c'est ainsi que le référent d'AUTH-4, une simple ADRESSE, s'est retrouvé derrière la
  garde du PARTAGE, donc lisible du seul propriétaire — celui qui venait de l'écrire.
  L'erreur échoue en se FERMANT : elle ne casse aucun test, et une revue de sécurité
  l'approuve. C'est la même forme que la portée vide d'AUTH-2, « la bonne réponse de
  sécurité et la pire réponse d'usage ». Le cliquet de `test_autorisation.py` ne couvre pas
  ce cas : il exige qu'une ROUTE ait été tranchée, rien n'exige qu'un bloc d'écran dise
  quelle question il pose.
- **Le BAC À SABLE : un projet à soi, isolé par sa NATURE, jamais par la portée** (COL-4,
  v35, 2026-10-24 ; décisions de Hugo des 2026-10-21 et 2026-10-22, cadrage
  `docs/col4-bac-a-sable-cadrage.md`). `projet.bac_a_sable_de` (le login de qui l'a
  ouvert) en fait un : un par compte, créé par `POST /api/bac-a-sable` sous une question
  NEUVE, `peut_ouvrir_un_bac_a_sable` (un login, derrière le proxy ; le compte PARTAGÉ
  compris, avec tous les gestes — remettre à neuf, être invité, détruire dans le sien —,
  Hugo, 2026-10-24, qui renverse S1 : « le travail produit n'y a aucune valeur, d'autant
  qu'on ne peut pas exporter » ; aucune garde du bac à sable ne lit plus la nature d'un
  compte) — `peut_decider_des_projets` garde son sens. Son propriétaire en est
  le seul responsable (`projet_acces`, inamovible) ; il y invite des COMPTES, au rôle de
  membre (`PUT …/membres`, 409 nommés pour un groupe, un responsable, sa propre ligne) ;
  un invité le QUITTE de lui-même (`POST /api/bac-a-sable/{id}/quitter`), et qui en sort
  — ou qu'on retire — y perd tout ce qu'il tenait, la propriété de ses collections
  comprise (`socle._sortir_du_bac`). Il naît avec une copie de chaque document du JEU
  (`projet.jeu`, caché, `jeu_document`, préparé par `tools/preparer_jeu.py`) et une grille fictive
  active (H4, cf. § Données, les GRILLES), et `efface_le` porte le lundi à 4 h de Paris, sans exception — l'effacement passe par
  `socle._effacer_bac_a_sable`, que traversent la remise à neuf et
  `tools/effacer_bacs_a_sable.py`. Un par login : l'index unique partiel
  `idx_projet_bac_a_sable_de` ET la relecture sous le verrou (la remise à neuf relit
  après l'effacement). L'effacement est d'un seul tenant : les albums se relisent sous le
  verrou tour après tour, et un tour sans album garde le verrou jusqu'à la suppression du
  projet ; l'outil isole chaque bac à sable (un échec défait, dit, compté ; code 1).
  **L'administrateur n'a RIEN dans le bac à sable d'un autre** (Hugo, 2026-10-24) : sa
  portée totale est BORNÉE (`Portee.bornee`, dès qu'un bac à sable existe) — dans le
  périmètre des bacs à sable (`cols_bacs`, `projets_bacs`), ce sont ses ensembles
  ORDINAIRES qui répondent (`couvre`, `couvre_projet`, `_ordinaire()` dans chaque clause) :
  404 sur le bac d'un autre, et dans le sien, ou là où il est invité, un arrivant comme les
  autres. Il voit seulement qu'ils existent : `GET /api/projets?bacs_a_sable=1`, pour qui
  décide des projets — propriétaire, date d'effacement, rien de ce qu'ils portent ; le
  paramètre n'existe plus ailleurs. Seule exception, décidée par le pilotage :
  `GET /api/sauvegarde` reste ENTIÈRE, bacs à sable des autres compris — la doctrine de
  DROIT-1, une sauvegarde partielle ne restaure pas une instance. Le mono-poste (`TOTALE`)
  n'est pas borné. Trois
  ensembles de plus dans `Portee` (`bacs_a_sable`, `bacs_a_soi`, `collections_bac`), qui
  ne changent AUCUNE question ponctuelle — dans son bac à sable on travaille comme
  ailleurs — et retirent des questions TRANSVERSES ce qu'il donnerait hors de lui (S2) :
  `peut_ecrire_quelque_part`, `peut_exporter_quelque_part`,
  `peut_lire_les_notices` ne le comptent pas (ni `peut_ecrire_terme(None)`, jusqu'au
  basculement d'ANN-7), ni le bandeau de portée vide (Ctrl+Z, lui, y
  a son plancher : écrire quelque part, bac à sable compris). Un disjoint dans
  `clause_suppression_directe` : son propriétaire y détruit tout album sans rien demander.
  Rien n'en sort, rien n'y entre, rien ne s'y demande — pour TOUTE portée : la prise,
  l'aperçu d'« en partir », les notices et le dépôt le refusent ou l'ignorent ; le
  rangement n'y fait entrer qu'une copie qui en est déjà (`rangement_traverse`, troisième
  moitié : pas une copie du fonds) ; AUCUNE demande, d'aucun genre, n'y naît
  (`socle._deposer`, dernier mot) — ce qui demanderait un consentement, son propriétaire le
  fait ; rien n'en part au fonds (sortir une copie de sa dernière collection y est refusé :
  elle se supprime définitivement ou part avec le bac à sable). Le JEU ne s'écrit par
  aucune route, quelle que soit la portée : `clause_album(…, ecriture=True)` écarte ses
  copies de référence, et les accesseurs disent pourquoi (409, `_refuser_la_reference`).
  L'export d'un projet isolé (bac à sable ET jeu) n'en sort qu'une copie d'un document du
  jeu de la part du dépôt (`jeu_document.exportable`) qui ne porte aucune planche
  IMPORTÉE — une figure, si sa planche est une image du jeu (`_SQL_IMAGES_EXPORTABLES`) ;
  le plafond d'import compte toute image d'un bac à sable qui n'est pas une image du jeu,
  quel que soit l'album. Le vocabulaire d'hier avait une RIVE et un ESPACE de libellés ;
  la v39 d'ANN-7 a détruit ses tables. La frontière des gestes reste celle des personnages
  (409 de la frontière,
  `_exiger_une_rive`). Un PERSONNAGE naît dans un bac à
  sable (`personnages.bac_a_sable_id`) ou au registre : le premier n'existe que pour ses
  membres, ne s'attribue que là et part avec lui ; pour le second, les apparitions dans un
  projet isolé ne comptent pas. `Portee.pour_le_corpus` (S8) est ce que reçoivent la
  Recherche, l'Exploration et l'accord : ni bac à sable ni jeu, pour personne. Cf. `docs/modele-et-droits.md`. **L'écran** (2026-10-24, cf. « Mon bac
  à sable et sa ligne » plus haut) demande trois choses au serveur, chacune au plus étroit :
  `bac_a_sable_ouvrable` dans `GET /api/moi` (la question de la route,
  `routes/bac_a_sable.peut_ouvrir`) ; `GET /api/corpus?bac_a_sable=<id>`, les chiffres d'UN
  bac à sable pour la Bibliothèque dont il est le projet courant — 404 sur le bac d'un autre,
  administrateur compris, ou sur un projet ordinaire ; sans le paramètre, aveugles aux bacs ;
  et le nom affiché à un invité, « Bac · <login> » (`routes/projets._vue_du_bac`), qu'un login
  de quinze caractères tient entier.
- **Sans `BD_AUTH_PROXY`, portée TOTALE** (mono-poste inchangé) ; **avec le drapeau mais
  sans identité, portée VIDE** — fermeture par défaut, panne bruyante plutôt que fuite.
- Trois accesseurs GARDÉS sont la seule façon d'atteindre un objet : `_get_album`,
  `_get_planche`, `_get_region`. La `Portee` y est un paramètre **obligatoire** : une
  valeur par défaut qui sauterait le contrôle rendrait l'oubli invisible.
- Les requêtes de LISTE filtrent par `portee.clause_album(alias)`. Deux cœurs partagés
  portent le filtre pour tout un pan de l'app : `_recherche_rows` (recherche + export CSV)
  et `_analyse_filtres` (distribution, concordance, croisement, comparaison).
- **Un terme n'était jamais plus GLOBAL que celui dont il dépendait** (v24, jusqu'à la v39
  qui a retiré ces termes ; ce qui suit est l'histoire) : une dimension
  hérite de la portée de son domaine, une valeur de celle de sa dimension. Les routes de
  création ne posaient aucun `collection_id`, si bien qu'une valeur créée sous un axe privé
  naissait globale — et ce qui fuyait n'était pas le mot mais le NOM de l'axe, c'est-à-dire
  une grille d'analyse. Les lectures à plat filtrent le terme PARENT en plus du terme
  (bases antérieures) et la migration v24 recolle l'existant, sans quoi le « % défini »
  compterait un terme que les listes masquent.
- **Le VOCABULAIRE suivait une autre règle**, et c'était voulu : `portee.clause_terme(alias)` —
  un tag / domaine / dimension / valeur est visible s'il est GLOBAL (`collection_id` NULL)
  ou local à une collection qu'on lit. C'est la portée d'appartenance du lexique situé
  (A4), pas celle des données. En revanche leurs COMPTEURS (fréquence, usages) sont
  filtrés comme des données : un nuage de tags devait refléter son sous-corpus. Depuis le
  basculement d'ANN-7, aucun écran ni aucune route ne montre plus ce vocabulaire, et
  `clause_terme`, `peut_ecrire_terme` et `peut_remanier_tag` sont retirées ; aucun export
  ni outil de dépôt n'en porte plus rien (`database.clause_appartenance`, qui les bornait à
  la règle d'une collection, est retirée avec eux).
- **VOIR n'était pas CHANGER, et les deux fonctions étaient distinctes** : `clause_terme` dit ce
  qu'on voit, `peut_ecrire_terme(collection_id)` ce qu'on peut modifier (terme local →
  écrire dans SA collection ; terme global → écrire quelque part). Les accesseurs du
  vocabulaire prenaient donc `ecriture=True` sur les routes d'écriture — 19 ne l'avaient pas
  au premier jet, avec une suite entièrement verte ; ces routes sont parties avec le
  basculement d'ANN-7, et `_get_personnage` garde la règle. Le refus d'écriture est un **403** sur un terme (il vient d'être
  listé, un 404 mentirait) et un **404** sur une donnée (l'absence ne fuit rien).
  **Et MODIFIER un tag n'est pas le REMANIER** (ANN-8, Hugo, 2026-10-22) : le fusionner, le
  renommer ou le supprimer quand des régions le portent, c'est `peut_remanier_tag` — tag
  local, le propriétaire de sa collection et l'administrateur ; tag global, la portée
  totale seule. Renommer ou supprimer un tag que plus aucune région ne porte, sur TOUT le
  corpus, reste `peut_ecrire_terme`. Ces gestes, la pose d'un tag et leurs routes sont
  partis avec le basculement d'ANN-7 (les tags ne se posent plus).
- **Deux portées dérivées** — un personnage se voit par ses APPARITIONS (`_clause_personnage` ;
  celui qui n'apparaît nulle part reste visible, sans quoi on ne pourrait plus en créer) ;
  l'annulation (Ctrl+Z) se filtre par AGENT et non par collection, parce que la cible d'une
  suppression n'existe plus — un filtre par album la rendrait inannulable. Sous un compte
  COLLECTIF, l'agent ne désigne plus une personne : elle se borne alors en plus dans le
  TEMPS, cinq minutes (AUTH-6, `undo.DELAI_COLLECTIF_MINUTES`). **Filtrer par agent ne
  suffit pas** (AUTH-14, 2026-10-15) : les identifiants se RÉATTRIBUENT, et Ctrl+Z, sur un
  acte dont la région avait été supprimée puis son identifiant repris dans une collection
  qu'on ne lit pas, y écrivait — ou rendait dans son refus le texte de cette région et le
  login de son auteur. Présent en production, trouvé par la relecture d'un autre chantier.
  L'annulation n'écrit donc plus que là où l'agent écrit MAINTENANT, reconnaît une cible qui
  n'est plus celle de l'acte, et ne rend jamais rien d'un objet qu'on ne lit pas (§ Annulation).

**Le second cliquet, celui des SORTIES** (AUTH-5) : `tests/test_sorties_identite.py` sème
trois sentinelles — un login, un nom lisible, un courriel — balaie 61 surfaces (49 routes
GET sur 51, 12 invocations d'outils) et exige que chacune où l'une apparaît soit DÉCLARÉE
avec la sorte émise et sa raison. Il existe parce que l'énumération à la main a échoué
QUATRE fois de suite sur AUTH-1, la dernière malgré une recherche méthodique : ce qui a
trouvé le chemin manquant — l'onglet XLSX de `metadonnees_collection.py` — n'est aucune des
quatre relectures, c'est un `KeyError`. Une entrée par SORTIE et non par outil (le même en
a trois). Ses propres limites sont écrites : il n'appelle que des GET, et sa sentinelle est
administratrice, donc il mesure l'exposition MAXIMALE. **Son mode d'échec est le SEMIS** —
une sentinelle absente d'une colonne rend muette toute surface qui ne lit que celle-là, et
le vert devient un mensonge ; d'où `test_le_semis_est_visible`. Un troisième cliquet exige
que toute colonne de `albums`/`planches` soit publiée ou RETENUE avec sa raison.

**Le cliquet, et c'est la vraie protection** : `tests/test_autorisation.py` énumère les
routes de l'app — ET les MONTAGES, qui n'ont aucune dépendance — et exige que chacun ait
été tranché : soit il consulte la portée, soit il figure sur `HORS_PERIMETRE` /
`MONTAGES_AUTORISES` avec sa raison écrite. Absent des deux, la suite échoue. Il ferme la
porte de l'OUBLI, pas celle de l'erreur : il vérifie qu'une route consulte la portée,
jamais qu'elle en tire la bonne conclusion — d'où les tests de comportement, dont la
couverture est une liste et non une garantie.

Cf. `docs/hebergement-securite.md` (§6). **Les deux routes de sauvegarde sont réservées aux
administrateurs** (DROIT-1, cf. § Droits de diffusion ci-dessous), et elles sont SORTIES de
`HORS_PERIMETRE` à cette occasion. C'est un renversement daté : la décision du 2026-08-27
les avait laissées ouvertes à tout compte authentifié, et sa propre condition de réouverture
l'a rejouée dès le lendemain. La sauvegarde reste ENTIÈRE — elle a changé de public, pas de
portée.

### Droits de diffusion (DROIT-1) — citer n'est pas publier

`collection.statut_diffusion` (`public` | `embargo` | `restreint` | `prive`, v14) ne bordait
rien : il était déclaré, jamais respecté. Il devient opposable **à la sortie seulement**.

- **À l'intérieur de l'instance, il ne borde RIEN** (arbitrage 2026-08-28) : qui est admis
  sur une collection en reçoit tout, scans compris — l'annotation repose sur les images, et
  le travail interne relève de l'usage savant. Le cloisonnement entre équipes est l'affaire
  d'AUTH-2/AUTH-3.
- **PUBLIER** (manifeste IIIF) n'emporte d'images que d'une collection déclarée `public`, et
  **nommée** (`--collection`) : fail-closed, sans arbitrage à inventer pour un album vivant
  dans plusieurs collections. Le manifeste amputé le DÉCLARE (`requiredStatement`,
  `iiif_manifest.DECLARATION_SANS_IMAGES`) et `valider_iiif.py` n'exempte QUE sur cette
  déclaration — sinon « retenir » et « oublier » ses images deviendraient indistinguables.
  Les Canvas survivent sans image : la géométrie et l'enrichissement restent publiables,
  c'est le scénario de la piste A.
- **CITER** (`POST /api/figures`, cœur `figure.py`) n'est jamais bloqué par le régime : il
  l'ACCOMPAGNE. Le zip lie le crop à sa légende (référence `pl·c·b` dérivée, responsabilité,
  édition, licence, base légale — « non établie » quand c'est le cas) et à sa notice JSON.
  Les mentions sont CHOISIES par l'appelant (`champs`), dans l'ordre bibliographique de
  `figure.CHAMPS` et non celui de la demande. Le cloisonnement d'AUTH-2 s'applique
  entièrement : on ne cite que ce qu'on voit — et, depuis DROIT-2, que ce qu'on a le droit
  d'EXPORTER : le régime ne bloque toujours pas la citation, c'est ce droit qui la borne.
- **`GET /api/sauvegarde` est réservée aux administrateurs** : la condition de réouverture
  écrite le 2026-08-27 (« dès qu'un tiering de droits est effectif ») s'est déclenchée. Elle
  reste ENTIÈRE — une sauvegarde partielle ne restaure pas une instance — et change de
  public.
- **ShareDocs et Nakala ne sont pas du même côté**, malgré l'opérateur commun — l'axe est
  VIVANT / FIGÉ. **ShareDocs est le stockage vivant** : modifiable, appelable à tout moment,
  un espace de travail où les ressources vivent sans question de droits. Y déposer n'est pas
  publier, et le régime n'y borde rien ; ce qui réserve
  `POST /api/sharedocs/deposer-sauvegarde` aux administrateurs, c'est que sauvegarder est un
  geste d'exploitation et que l'app ne contrôle pas le partage du dossier d'arrivée — pas
  `statut_diffusion`. **Nakala est l'entrepôt du figé** : traité, nettoyé, déposé, il ne
  bouge plus. C'est là que la déclaration mord ; on y dépose d'abord le **manifeste et ses
  Canvas**, bien plus que les planches. Le manifeste sans images n'est donc pas un mode
  dégradé : c'est la forme NORMALE du dépôt, et la raison pour laquelle le Canvas devait
  survivre sans son image.
- **Ce qui est figé doit être DATÉ.** Deux dépôts du même album à un an d'intervalle seraient
  sinon indistinguables — et l'entrepôt garde les deux. Le manifeste était le seul artefact
  de la chaîne sans date (les notices posent `genere_le`, la figure `date_export`) : il porte
  désormais « Manifeste généré le ». Surtout, la **déclaration de droits** de son
  `requiredStatement` est datée (« Constat du … ») : figée, « régime : restreint »
  l'affirmerait encore une fois la collection passée `public`, et deviendrait fausse sans que
  personne mente.
- **`date_embargo` RETIENT, elle ne PROMEUT jamais** (`database.etat_embargo`, dérivé
  jamais stocké). Une collection `public` dont l'embargo court ne publie pas ses scans — la
  date est plus restrictive que le statut, donc elle gagne ; une échéance passée ne rend
  rien publiable toute seule, parce que l'outil ignore POURQUOI l'embargo existe (un délai
  qu'on s'est donné se lève seul, un délai imposé par un ayant droit non — et `base_legale`,
  qui trancherait, est vide par construction). La bascule appartient à l'entrepôt, à qui la
  date est transmise. Une date ILLISIBLE retient aussi : une faute de frappe ne doit ni
  ouvrir la porte ni passer pour une décision. Ne rien faire n'est pas se taire — l'échéance
  dépassée est signalée (écran Collections, manifeste, `gerer_collections.py` liste et
  fiche), sans
  quoi un corpus resterait fermé par inertie. **L'état est dérivé à UN seul endroit**, lu
  par l'écran et par l'export : deux lectures du même champ finiraient par se contredire.
- La **surcharge par album** annoncée dans le dictionnaire est abandonnée par écrit : depuis
  AUTH-3 un album vit dans plusieurs collections, il n'y a plus de défaut unique à
  surcharger. Cf. `docs/dictionnaire-metadonnees.md`.

### Recherche FTS5 — index maintenu explicitement

La table virtuelle FTS5 `recherche` est **dénormalisée** : par région, le texte, la note, les ÉTIQUETTES (v39 : les libellés de ses relevés dans les grilles OUVERTES — entrée, variante, qualificatifs —, `database.sql_etiquettes` ; une grille fermée n'y entre pas) et les lemmes. Elle est maintenue **à la main** via `database.reindex_region()` / `unindex_region()` appelés depuis l'API, et `reindex_etiquettes()` pour les seules étiquettes — **pas par des triggers** (une étiquette dépend du relevé, de ses qualificatifs et des libellés de sa version : cinq tables). Toute route qui modifie le texte ou la note d'une région, ou qui pose, retire ou renomme une étiquette, doit réindexer ; pour les étiquettes, un cliquet le garde (`tests/test_reindex_etiquettes.py`). Tokenizer `unicode61 remove_diacritics 2` → recherche insensible aux accents.

**Le constat d'AUTH-11 est fermé par la v39** (ANN-7, le basculement). L'index agrégeait tous les tags d'une région (`tags_concat`) : un mot tapé pouvait faire sortir une région pour un tag qu'on ne lisait pas — un canal de confirmation, borné aux régions qu'on lit déjà, écrit comme limite le 2026-09-24 en attendant « la prochaine migration FTS forcée ». La v39 a été celle-là : `etiquettes` remplace `tags_concat`, et qui lit une région lit le plan des grilles de ses relevés (`Portee.clause_grille`), donc tout ce que la colonne porte. La Recherche l'interroge (`routes/recherche.COLONNES_CHERCHEES`), rend les relevés de chaque résultat et les filtre par `porte=` (`routes/recherche._lire_porte`). Cf. `docs/modele-et-droits.md` § Le vocabulaire.

### Schéma & migrations

`database.py` : `SCHEMA_VERSION` (actuellement 41). À tout changement structurel : incrémenter et ajouter une étape dans `_migrate()` (gaté par `user_version` ; refus de rétrograder). Conventions :
- **Chaque migration se vérifie sur une VRAIE base de la version précédente** — règle posée par Hugo le 2026-10-16. Une base « défaite » à la main (une base neuve dont on retire colonnes et tables, puis qu'on ramène en arrière par `user_version`) n'a ni destructions, ni journal, ni dossiers d'images : la v30 passait toute sa suite sur de telles bases, et la relecture croisée l'a prise en défaut deux fois sur une base faite par le code v29 — une planche détruite que seule une activité nommait, un album détruit dont seul le dossier d'images restait, deux identifiants rendus après migration. La vraie base se fabrique par `tools/fabriquer_base_de_version.py <commit> tests/bases/v<N>-<commit>.sql`, qui fait tourner le code du commit lui-même — ses routes, sous trois comptes, avec des destructions en haut de chaque table — et vide la base en SQL ; le test de la migration suivante la charge et migre (`tests/test_identifiants_v30.py` lit `tests/bases/v29-10a3a90.sql`). Le commit est le dernier état de la version précédente — la tête de `main` avant la migration.
- **Des identifiants qui ne reviennent jamais** (v30, décision de Hugo du 2026-10-15) : `albums`, `planches`, `regions`, `personnages` portent `AUTOINCREMENT`, comme les tables neuves `document` et `demande`. Sans lui SQLite rend au suivant l'identifiant du dernier détruit, et le journal, qui désigne ses cibles par identifiant et leur survit, mêlait deux objets. `projet` le porte depuis la v31 (D8), par la même reconstruction, son compteur amorcé au-dessus de ce que le journal, `demande.projet_id` et `document.projet_origine_id` ont nommé (`database._HORS_JOURNAL`). `collection` le porte depuis la v35 (COL-4) : les bacs à sable en font naître et mourir chaque semaine, et ses identifiants se réattribuaient — son compteur est amorcé au-dessus de ce que le journal et `demande.collection_id` ont nommé ; le NOM gardé à côté de l'identifiant dans une demande (`demande.collection_nom`, `demande_document.titre`) et dans la charge d'un emploi (`journal.journaliser_emploi`) reste, pour une collection supprimée qui ne se lit plus ; `demande.projet_nom` et `document.projet_origine_nom` gardent celui d'un projet supprimé, que son identifiant ne nomme plus. La vraie base de la v30 est `tests/bases/v30-5e7f56b.sql` (`tests/test_migration_v31.py`) ; celle de la v34, `tests/bases/v34-35cc4a3.sql` (`tests/test_migration_v35.py`) ; celle de
la v35, `tests/bases/v35-f8dfa5c.sql` (`tests/test_migration_v36.py`), qui porte le jeu des
bacs à sable, deux bacs à sable et une collection créée par un simple membre — la v36 ne
pose qu'une colonne, `projet.membres_creent_collections`, à 0 pour tout l'existant.
Celle de la v37, `tests/bases/v37-f6f53ed.sql` (`tests/test_migration_v38.py`), porte des
accès de collection hors projet (un compte et un groupe, dans un projet ordinaire et dans le
repli), une collection que la responsable de son projet ne lit pas, des copies touchées par
deux comptes et des demandes d'effacement en attente — la v38 pose `demande.planche_id` et
`planche_numero`, fait entrer chaque accès hors projet dans son projet (rôle `membre`, ni
bac à sable ni jeu) et retire `geste_sur_copie`.
Celle de la v38, `tests/bases/v38-22580fc.sql`, est faite depuis un commit qui PRÉCÈDE le
basculement d'`ANN-7` et non depuis le dernier état v38 (Hugo, 2026-11-05, I9 : ce dernier
état n'a plus les routes du vocabulaire) — la production au moment d'intégrer le
basculement, refaite le 2026-11-13 (elle venait de `1a47624`, du 2026-11-05) ; elle porte ce que la v39 retire — des tags de trois
portées (globale, locale, d'un bac à sable), un renommé et un fusionné, des attributs de case
et de personnage, une annotation qui ne porte que des tags — et des actes annulables
(`tests/test_migration_v39.py` ; les tests des versions d'avant défont la v39 par
`tests/migration_v39.py`). Celle de la v39, `tests/bases/v39-2cd0d01.sql`
(`tests/test_migration_v40.py` ; les tests d'avant mettent la v40 de côté par
`tests/migration_v40.py`), porte des grilles de toutes les naissances — importée, avec un
brouillon v2, construite au formulaire, de travail, de bac à sable —, une grille née du
classeur d'une autre AVANT la v40, et une grille supprimée en haut de sa table. La v40 pose
l'IDENTIFIANT d'une grille (un UUID, `grille.identifiant`, unique) et son ORIGINE
(`derivee_de_identifiant`, `derivee_de_nom`, `derivee_de_version`, NULL pour l'existant).
Celle de la v40, `tests/bases/v40-a7685a0.sql` (`tests/test_migration_v41.py` ; les tests
d'avant mettent la v41 de côté par `tests/migration_v41.py`), porte des bases aux trois
positions et des membres par compte et par groupe. La v41 (AUTH-15) pose
`projet_acces.acces_base`, NULL — « par défaut » — pour tout l'existant : la portée de chacun
dans la base est la même avant et après, ce que le test JOUE. La vraie base de la v41
n'existe pas encore : elle se fabrique pour la migration suivante.
- **La v39 détruit le vocabulaire d'hier et recrée l'index plein texte** (ANN-7, le
  basculement ; `database._basculer_le_vocabulaire`) : les annotations sans note, puis les sept
  tables (`TABLES_DU_VOCABULAIRE_D_HIER`, enfants d'abord, clés actives), puis `recherche`
  recréée, `etiquettes` à la place de `tags_concat`, ses lignes RECOPIÉES telles que
  `reindex_region` les écrirait, sans moteur de langue sous la transaction (la réindexation
  par spaCy se lance au déploiement, `docs/exploitation.md`) ; le plancher de Ctrl+Z dans
  `meta` ; la grille de travail de chaque projet hors du jeu, journalisée au nom de la
  migration (`AGENT_MIGRATION_V39`, `agent_type = 'moteur'`). Ses deux colonnes,
  `grille.travail` (avec son index unique partiel) et `grille_entree.etat`, se posent par
  PRÉSENCE et leurs marques par VERSION (`version < 39`) : l'`ALTER` se valide seul, et une
  panne avant l'`UPDATE` ne les perd pas à la relance.
- **La v30 RECONSTRUIT des tables** (`_reconstruire_avec_autoincrement`) : on ne pose pas `AUTOINCREMENT` par `ALTER`. Table neuve, lignes copiées avec leurs identifiants, ancienne détruite, neuve renommée, index et vues recréés, dans une transaction, **clés étrangères SUSPENDUES** pendant qu'elle tourne — actives, détruire `albums` effacerait par cascade toutes les planches ; la moindre référence orpheline NEUVE défait tout (celles qu'une base portait déjà ne ferment pas l'instance). Le compteur de chaque table repart au-dessus du plus grand identifiant que le journal ait jamais nommé — `evenement` ET `activite` (cible, clés des charges, portée d'une passe automatique sans effet) —, et celui des albums en plus au-dessus du plus grand dossier `album_N` présent dans `corpus/` ou `derivatives/` : le journal d'une base v29 ne nomme aucun album. Un identifiant détruit que rien ne nomme plus peut revenir une fois. Gardée par la version et idempotente (une table qui porte déjà `AUTOINCREMENT` n'est pas touchée) ; une table d'une autre forme arrête tout avant la première reconstruction. Elle valide la transaction en cours avant de commencer (`PRAGMA foreign_keys` ne change pas dans une transaction) : une reconstruction qui échoue laisse la base en v29, prête à rejouer.
- **La v35 reconstruit aussi `tags`** (`database._tags_par_espace`, COL-4 ; la v39 l'a détruite) : SQLite ne retire pas par `ALTER` l'unicité d'une colonne, et `label` cesse d'être unique dans toute l'instance pour l'être PAR ESPACE (`tags.espace`, 0 pour l'instance, l'identifiant du bac à sable sinon ; `idx_tags_espace_label`). La forme de la v30 — clés étrangères suspendues (actives, détruire `tags` viderait `annotation_tags`), index et vues recréés —, par PRÉSENCE de la colonne. Les index qui nomment une colonne posée par migration (`idx_tags_espace_label`, `idx_projet_bac_a_sable_de`, unique partiel) se posent dans `_migrate`, jamais dans `SCHEMA_SQL`, qui tournerait avant la colonne.
- La table FTS est **séparée** du schéma (`_FTS_SQL`) pour pouvoir la **recréer en migration** (le tokenizer est figé à la création).
- Les **vues** (`_VIEWS_SQL`) sont **toujours DROP+CREATE** au démarrage : sans données, leur définition évolue gratuitement, sans migration.
- **Le commentaire de la DERNIÈRE colonne d'une table s'écrit SOUS elle, jamais au-dessus** (v29, mesuré sur SQLite 3.49). Pour retirer la dernière colonne, `ALTER TABLE … DROP COLUMN` remonte jusqu'à la première virgule qu'il trouve — celles d'un commentaire `--` comprises — et rend un schéma tronqué : « incomplete input ». `_migrate()` ne retire aucune colonne, mais quatre fichiers de test DÉFONT ainsi une version pour rejouer un upgrade réel (`_ramener_en_v28`, dans `tests/test_projets.py`, en est le dernier) : l'erreur tombe dans le test, loin de la faute. Le commentaire de `collection.projet_id` le dit sur place. Cinq fichiers depuis la v30 (`_ramener_en_v29`, dans `tests/test_document.py`) — et ces bases défaites ne remplacent pas une vraie base de la version précédente (premier point).

### Couche NLP (spaCy) — OPTIONNELLE, deux paliers

`pipeline/nlp.py`. Sans spaCy/modèle, `nlp_available()` est False et tout retombe proprement sur la recherche préfixe + accents.
- **EN VEILLE en production** (NLP-4, 2026-11-26) : `BD_NLP=0` (posé par le compose) rend `nlp_available()` faux sans rien désinstaller — dans l'image, charger spaCy fait importer torch par thinc, et l'application passe de 70 à ~500 Mo qu'aucun déchargement ne rend. Le repli d'un moteur absent s'applique ; les trois gestes de la grammaire refusent par un 503 nommé (`routes/analyse._exiger_grammaire_allumee` : acceptés, leur réindexation sans moteur effacerait les mots qu'on vient de corriger) ; 🩺 Moteurs dit « en veille » (`en_veille` de `GET /api/sante`) et « Éprouver » ne charge rien. Un processus À PART rattrape chaque nuit (`deploy/reindex-nlp.sh`, timer `bd-reindex-nlp`, `docker exec -e BD_NLP=1 … tools/reindex_nlp.py --a-rattraper`, `database.regions_a_rattraper`) et rend sa mémoire en se terminant ; l'outil refuse en veille. Sans l'ancienne tokenisation, que l'écriture en veille a effacée, le ré-ancrage aligne une correction sur sa FORME (`_reancrer_corrections`) : un mot déplacé dont la forme revient reste « à revérifier ». Cf. `docs/exploitation.md` § spaCy en veille.
- **Palier A (lemmes)** : indexés dans FTS pour que « otage » trouve « otages ». Le lettrage BD étant en capitales, on **minuscule avant** analyse (sinon tout est pris pour des noms propres).
- **Ce minusculage-là est INTERNE à spaCy et ne sort jamais** — à ne pas confondre avec la casse de la TRANSCRIPTION, tranchée par **NLP-3** (2026-09-09). Cœur `casse.py`, jumeau navigateur `static/lib/casse.js`. **`regions.ocr_texte` reste VERBATIM** : la normalisation est un **geste humain outillé** — un bouton du mode Transcription qui remplit la zone de saisie d'une proposition à relire, et `tools/normaliser_casse.py` (`--album`/`--planche`/`--dry-run`) pour rattraper l'existant. Jamais automatique, aucun réglage ni par album ni global. Ce qui a tranché : **normaliser la casse n'est pas une DÉRIVATION mais une INTERPRÉTATION** — le numéro éditorial et les cm se dérivent parce qu'ils se CALCULENT, « TINTIN » → « Tintin » se DEVINE —, et la doctrine pour ce qui se devine est celle de l'OCR : pré-remplir et laisser corriger. Écarté explicitement, l'option « minusculer à l'affichage » : la zone de saisie EST l'affichage, et `trNext()` `PUT` dès que sa valeur diffère du stocké — le corpus serait réécrit en minuscules **par simple navigation bulle-à-bulle**. Garde `only_upper` (transposée d'`only_empty`) DANS la fonction, pas chez l'appelant : une ligne non intégralement capitale n'est jamais touchée, donc le geste est idempotent et un second clic ne démolit pas « Tintin ». Les noms propres et les sigles non pointés (`FBI`) ne sont **pas** relevés, et c'est verrouillé comme une LIMITE assumée : les relever suppose le gazetteer d'ANN-3, et une erreur qui SE VOIT vaut mieux qu'un nom deviné. La règle vit **en double** (le bouton est en JS, le lot en Python) et leur accord est **mesuré** : `tests/cas-casse.json` est lue par `tests/test_casse.py` ET `tests/js/casse.test.js` — générée depuis Python, c'est côté JS qu'elle mord. La passe de lot ne pose **pas** `touche` et se journalise en `agent_type='moteur'` (donc hors Ctrl+Z) : elle n'est pas un humain qui corrige. Cf. `docs/normalisation-casse.md`.
- **Palier B (grammaire)** : table `tokens` (un mot du dialogue : lemme, POS/UPOS, morph), **régénérée à chaque reindex**. La correction humaine vit dans `token_correction`, une couche **overlay JAMAIS touchée par le reindex**. La vue `tokens_effectifs` est le **read model canonique** (correction vivante ⊕ auto + provenance + `a_revoir`) : toutes les surfaces d'analyse lisent CECI, jamais `tokens` brut.
- Le modèle est configurable (`BD_SPACY_MODEL`, défaut `fr_core_news_sm`), chargé paresseusement sous verrou (non thread-safe). `tools/reindex_nlp.py` réindexe tout le corpus en lot après un changement de paramètre.
- **Rapport d'accord modèle↔humain (NLP-1)** : cœur `accord.py` (part des tokens RELUS où le modèle avait déjà la valeur finale — correction NULL = auto accepté, ou correction = auto — par champ lemme/POS/morpho + confusion POS ; miroir de `tokens_effectifs`, ignore les corrections obsolètes). Exposé par la route `GET /api/analyse/accord`, l'outil `tools/rapport_accord.py` (`--json`/`--csv`) et le panneau **🎯 Accord** de l'Exploration. Étalon de la transition Phase 1→2 (comparer `sm` vs `lg` sur le même corpus relu). **Ce que l'annotateur a VU est gardé** (NLP-2, v28) : chaque correction porte le modèle chargé (`modele_auto`, l'identifiant de `meta.nlp_model`) et sa proposition telle qu'elle s'affichait (`auto_lemme`/`auto_pos`/`auto_morph`). Un champ laissé vide accepte CETTE proposition et non celle du prochain modèle — sans quoi, relu contre `tokens` que chaque réindexation régénère, un mot validé sous `sm` comptait comme un accord avec `lg`. Le ré-ancrage recopie ses lignes colonne par colonne : la liste est UNE, `database.COLONNES_VU`, et une colonne oubliée repartirait à NULL à chaque réindexation. `accord.rapport(modele=…)` (route `?modele=`, CLI `--modele`) restreint aux relectures faites sous un modèle et le mesure au moment de la relecture (`a_la_relecture`), à côté de l'index actuel ; `par_modele` dit de quoi l'échantillon est mêlé. Les corrections antérieures restent à NULL, sans rattrapage : relire `tokens` aujourd'hui serait deviner ce qui s'affichait hier. Cf. `docs/rapport-accord.md`.
- **L'identité est NOMMÉE en base, PSEUDONYMISÉE à la sortie** (AUTH-1, 2026-08-31) : tout
  artefact qui quitte l'instance remplace l'agent humain par `annotateur-N`
  (`tools/_commun.pseudonymes()`, partagé par `provenance_export.py` — PROV-JSON **et**
  TEI — et par les trois chemins de `metadonnees_collection.py`). **Les moteurs gardent
  leur nom** : ce sont des logiciels, et les nommer EST l'auditabilité du pré-remplissage.
  Un login n'est pas nécessaire à l'audit — `agent_type` y suffit — et ne crédite personne ;
  aucun chemin de crédit n'existe aujourd'hui pour qui annote (`contribution` porte les
  auteurs de l'album, sans ORCID : AUTH-9). Mais confondre tous les
  humains perdrait les CHAÎNES DE RÉVISION. Le mapping est partagé et corpus-entier
  (deux artefacts qui nommeraient autrement la même personne se contrediraient), et
  ordonné par PREMIÈRE TRACE, sinon un arrivant renumérote tout le monde. Ce n'est pas de
  l'anonymisation et c'est écrit. `GET /api/export/json` NOMME de son côté les colonnes
  qu'il publie : il faisait `SELECT *`, donc `verrou_par` et les chemins serveur partaient
  au dépôt — et une colonne neuve se publiait **par défaut et non par décision**. Cf.
  `docs/provenance-audit.md`.
- **Le seul rapport d'analyse RÉSERVÉ** (AUTH-1) : `GET /api/analyse/accord-inter` répond
  **403** à qui n'écrit nulle part, et son périmètre suit les albums où l'on ÉCRIT. Les
  autres surfaces d'analyse portent sur le corpus ; celle-ci porte sur des PERSONNES —
  elle nomme, apparie et cite à la ligne près. Règle : *ceux qui voient la mesure sont ceux
  qu'elle mesure* (les propriétaires cumulent l'écriture). Au DÉPÔT, la fiche ne porte plus
  que `nb_auteurs` et des paires sans identités : la valeur FAIR (« relu à plusieurs,
  accord 0,87 ») ne demande aucun nom, et un entrepôt garde ses versions. L'outil CLI, lui,
  nomme toujours — sans les noms on ne peut pas réunir deux personnes pour arbitrer.
  **À côté de cette règle, une décision qui ne la suit pas** (Hugo, 2026-10-15, COL-3) :
  sous une demande de suppression d'un document, l'ADMINISTRATEUR voit ce que d'autres que
  le demandeur y ont fait — qui, combien de gestes de chaque sorte, la date du dernier, et
  qui l'a importé — pour savoir qui perdrait son travail. Ceux qu'il compte ne voient pas
  cette mesure ; elle ne sort que par `GET /api/demandes`, réservée à la portée totale, et
  jamais dans la réponse rendue à qui dépose. Elle est lue au journal au moment de la
  lecture, par la SOURCE même de la règle de suppression (`autorisation._sources_du_travail`
  → `sql_actes_sur_album`) : ce que l'administrateur lit est ce que la règle a lu. Ce sont
  des GESTES, défaits compris, pas ce qui reste sur les planches — l'écran le dit —, et
  derrière un compte partagé la ligne dit que plusieurs personnes ont pu travailler sous ce
  login (`collectif`, `demandeur_collectif`).
- **Accord INTER-annotateurs (ANN-5)** : cœur `accord_inter.py` — le modèle ne gardant qu'une correction/token, la donnée multi-auteurs vit dans le **journal A3** (`cible_id` stable = chaîne de révisions). Mesure l'**accord de révision** (un auteur re-touche le token d'un autre → garde/change), par champ + par paire + points de divergence cités. Route `GET /api/analyse/accord-inter`, outil `tools/rapport_accord_inter.py`, panneau **👥 Inter**. Rare avant le multi-utilisateur (piste C). Cf. `docs/accord-inter.md`.

### Pipeline de reconnaissance — 3 passes, moteurs OPTIONNELS

`pipeline/` : `ingest.py` (image → dérivé + métadonnées), puis 3 passes ML : `segmentation.py` (passe 1, cases, **Kumiko** en sous-processus), `bulles.py` (passe 2, **ogkalu YOLOv8**), `ocr.py` (passe 3, **EasyOCR** fr). `ordering.py` recalcule l'ordre de lecture (rangées haut→bas, gauche→droite ; bulles groupées par case) après chaque passe.

Invariants :
- Chaque moteur est **optionnel** : si non installé, sa route renvoie **503** ; `GET /api/sante` indique la disponibilité de chacun.
- **L'OCR ne fait que pré-remplir** (`only_empty=True`) : il **n'écrase jamais** une correction humaine.
- `pipeline/jobs.py` : traitement **par lot en arrière-plan** (`threading`, worker sérialisé, multi-albums) avec progression et annulation. Sérialisé par un `ML_LOCK`. L'**annulation est PRÉEMPTIVE** (CONC-1) : elle n'était consultée qu'entre deux planches et entre deux passes, si bien qu'une passe longue ne la voyait jamais — jusqu'à 300 s d'écran affichant « en cours » avec le bouton Annuler sur lequel on venait de cliquer. Un interrupteur **par FIL** (`pipeline/interruption.py`) que les passes consultent sans rien savoir du lot : Kumiko entre deux tranches d'attente, l'OCR entre deux régions. Par le fil et non par les signatures, parce que neuf doublures de test remplacent `segment_planche` par un `lambda c, pid` — et c'est l'idiome déjà employé pour `agent_courant`. Le registre `_jobs` est **borné en NOMBRE** (`JOBS_CONSERVES`, lots terminés seulement) et non en âge, seul des deux à tenir « ne croît plus indéfiniment » face à une rafale. **`_lock` couvre le registre ET l'état mutable de chaque lot** (`current`, `done`, `errors`, `status`, `cancel`) : le GIL rend chaque champ atomique pris séparément — c'est pourquoi « ça marchait » —, mais `snapshot` en lit sept à la suite et le worker pouvait écrire entre deux. `snapshot` est donc DÉDOUBLÉ : `_snapshot_nu` suppose le verrou tenu, parce qu'`all_jobs` le tient pendant qu'il énumère et qu'un `Lock` n'est pas ré-entrant — le nom dit qui tient quoi, là où un `RLock` aurait rendu légal l'ordre qu'on n'a pas réfléchi. Il COPIE aussi `errors`, qu'il rendait vivante : un défaut d'aliasing avant d'être un défaut de concurrence. **Ce que le verrou ne ferme pas est écrit** : annuler à l'instant où un lot finit donne un lot `annule` avec `done == total`, et aucun verrou ne l'empêcherait.

### Journal de provenance / audit (A3, v16)

`journal.py` : couche **append-only** qui qualifie *qui a produit quoi* sans inverser la base. `activite` = un **run** (passe ML, ou session) ; `evenement` = un **acte** atomique immuable (avant/après JSON). Les passes ML sont enveloppées par `journal.passe_ml` (diff des régions → `regions.activite_id` = wasGeneratedBy + événements, **sans coupler** le code pipeline) ; les routes humaines journalisent leurs actes (l'**agent** vient de l'auth via le contextvar `agent_courant`, alimenté par une dépendance FastAPI globale — pas de `request` à threader). `evenement.cible_id` **n'est pas une FK** : le journal **survit à la suppression** de sa cible (substrat de l'undo **D1**) ; les actes d'annotation ciblent le `region_id` (stable), pas l'id d'annotation. **Un run qui ÉCHOUE ou qu'on INTERROMPT laisse une trace lui aussi** : `passe_ml` défait la transaction LUI-MÊME puis réinscrit une activité close (`{echec}` / `{interrompu}`) et la valide seule — sinon le `rollback` de l'appelant emportait la ligne qu'on venait d'écrire, et le journal ne gardait que ce qui avait marché (mesuré le 2026-09-08 : zéro activité après une passe ratée, en lot COMME en route directe). Le bilan reste **minimal** par contrainte et non par économie : `comptes` SORT de l'instance, y verser le message de l'exception enverrait des chemins serveur au dépôt. Et la tenue du journal ne doit jamais changer l'erreur que l'appelant voit — un `commit()` qui lève « database is locked » transformerait un 500 moteur en 409 « réessayer ». **`database.reindex_all` a la même maladie et un autre remède** (2026-09-09) : ses lots étant validés au fur et à mesure, une panne tardive laisse une activité déjà persistée, et réinscrire en produirait une SECONDE — elle commite donc sa trace d'ouverture tout de suite, puis la CLÔTURE sur échec. Elle rattrape `BaseException` là où `passe_ml` s'en tient à `Exception`, et l'asymétrie est justifiée : `tools/reindex_nlp.py` est une CLI qui tourne des minutes sur le fil principal, donc Ctrl+C y est l'interruption réaliste — `passe_ml` vit dans un fil de travail, où il n'arrive jamais. Indicateurs dérivés (`indicateurs_provenance`) dans les exports ; sérialisation **PROV-O / TEI** par `tools/provenance_export.py`. Cf. `docs/provenance-audit.md`.

**De la v30 (2026-10-16) à la tranche 3c, le journal a été une ENTRÉE d'autorisation** (COL-3, tranche 2) — **RENVERSÉ le 2026-10-26** (tranche 3c, F3) : qui tient l'espace efface, et le journal ne décide plus rien ; ce qui suit décrit ce qu'il MONTRE, « qui perd quoi » avant d'effacer et sous une demande (`autorisation.sql_actes_sur_album`), et ce que la règle lisait jusque-là. Couche de provenance jusqu'à la v30, il décidait alors d'un geste : « supprimer définitivement sans rien demander » exige que PERSONNE D'AUTRE n'ait travaillé sur l'album, et cela se lisait dans le journal (`autorisation._sql_travail_d_autrui`, retirée par la tranche 3c), par jointure sur ce qui VIT encore (le travail RECOPIÉ d'une copie amorcée compris, tranche 3b : une couche d'annotation recopiée ne compte que tant qu'elle vit sur la copie, une remise à zéro au-dessous l'efface) — les actes humains sur ses régions (région, annotation, locuteur, présence, attribut de case), les attributs de case dont aucun `lien` humain n'est écrit (auteur inconnu, donc un autre), les corrections grammaticales vivantes (`token_correction.auteur`), les validations de ses planches, les gestes sur son document dont la charge nomme CET album (une copie sœur partage le document : la notice retouchée sur l'une n'est pas un travail sur l'autre). Un travail supprimé depuis ne compte plus ; une passe automatique n'est attribuée qu'à son moteur ; un acte sans agent compte comme celui d'un autre. Ce qui n'était écrit nulle part l'est donc depuis : sous la cible **`document`** (cible_id = le document, jamais l'album) la naissance d'un album, chaque scan ajouté ou retiré, la notice modifiée, une contribution ajoutée ou retirée, la relecture d'une planche forcée, la destruction, et l'ORDRE des planches changé (UX-11) — ce dernier, marqué `acte: ordre_des_planches` dans sa charge, n'est PAS un travail sur l'album (Hugo, 2026-10-22 : `autorisation._SQL_ORDRE_DES_PLANCHES` l'écarte de la règle comme de ce que l'administrateur lit sous une demande), une remise à zéro (`repartir`, COL-3, tranche 3b) et un retrait du projet (`retire_du_projet`) — ces deux-là ne sont PAS non plus un travail sur l'album (relecture croisée de la 3b, constat 5, tranché par le pilotage le 2026-10-25 : `autorisation._SQL_EFFACER_OU_RETIRER`) ; sous **`collection_album`** ses EMPLOIS — rangé (`lien`), retiré (`delien`), par `journal.journaliser_emploi`, routes et outil ; sous **`region_attribut`** un attribut de case posé ou retiré (jusqu'à la v39, qui a retiré les attributs) ; sous **`demande`** une demande déposée et sa réponse. Les quatre sont RETENUES de toute sortie (`tools/_commun.CIBLES_RETENUES`), ne donnent aucun rang dans les pseudonymes (`CIBLES_SANS_RANG` : les compter aurait renuméroté tous ceux qui annotent après un import), et ne s'annulent pas. Dans ce qu'un compte laisse en partant (`comptes.traces`), `document`, `collection_album` et `demande` ne comptent pas ; `region_attribut` compte — qualifier une case est du travail. Depuis COL-4 (décision du pilotage), aucun acte sur un objet d'un projet isolé ne compte, création et invitations d'un bac à sable comprises, qu'il vive encore ou soit parti avec un effacement (`database.sql_acte_isole` ; l'effacement écrit dans sa charge les planches et régions qu'il emporte) : ce qui disparaît avec le lundi ne retient personne. Le même fragment coupe le journal publié (`_commun.sql_evenement_tu`) et les rangs des pseudonymes (`_commun.pseudonymes`) : ouvrir un bac à sable ou y travailler ne donne aucun rang, et un acte publié a toujours le sien, sans quoi il sortirait sous un login.

**Depuis la v37 (2026-10-25), trois cibles de plus** (ANN-7, tranche 1) : **`grille`**
(`cible_id` = la grille) — l'import d'une version, sa publication, une coquille corrigée, une
activation, un masque, un retrait ; **`releve`** (`cible_id` = la RÉGION, jamais le relevé :
la source 1 du « travail d'autrui » et Ctrl+Z le lisent par l'index du journal) — un relevé
posé, modifié, retiré, un doute et son fil, une passe ; **`releve_planche`** (`cible_id` = la
planche), les mêmes actes sur la surface. Elles sont écrites par des appels LITTÉRAUX
(`routes/releves.journaliser_releve`), retenues de toute sortie
(`tools/_commun.CIBLES_RETENUES`) ; `grille` ne donne aucun rang dans les pseudonymes
(`CIBLES_SANS_RANG`), `releve` et `releve_planche` en donnent — poser un relevé est annoter.
Doutes et passes ont leurs types à eux, hors de ceux que Ctrl+Z remonte.

### Annulation (undo, D1)

`undo.py` : **remonte le journal A3** pour rejouer l'INVERSE de la dernière action d'annotation. Le journal EST l'historique (pas de pile ; append-only préservé) : annuler = exécuter l'inverse + ajouter un événement `annulation` (`cible_table='evenement'`, `cible_id`=l'acte annulé) ; la « dernière action annulable » = l'événement **humain** le plus récent, d'un type annulable, non déjà référencé par une annulation → `Ctrl+Z` répété remonte la pile. Inversions en mutations **brutes** (+ réindex FTS), **hors routes** (sinon rejournalisation) ; un seul `annulation` par undo ; atomique (rollback si échec). Périmètre : région (créer/modifier/supprimer+**cascade** recréée depuis l'instantané profond, mêmes `id`), annotation (la note ; ses tags jusqu'au basculement d'ANN-7, qui ne se rendent plus), locuteur, présence — gardés comme les autres champs de CONC-3 : le Ctrl+Z d'un locuteur ou d'un personnage montré qu'un autre a changé depuis est refusé par le 409 nommé, qui offre « Passer ce geste » (ANN-8), et le Ctrl+Z d'une CRÉATION de région l'est aussi quand un autre lui a donné un locuteur ou un personnage montré (CONC-4, `undo._garder_liens_de_creation` ; la situation d'une case aussi jusqu'au basculement d'ANN-7) ; actes **machine non annulables**. Depuis le basculement d'ANN-7, un acte d'avant qui n'a changé QUE des tags est passé (« l'état d'avant ne peut plus être rétabli ») ; ni tag ni situation ne se rendent, et `tags_non_rendus` n'existe plus. **Et Ctrl+Z ne remonte pas au-dessous du PLANCHER de la v39** (I5) : le plus grand identifiant du journal à la migration, dans `meta` (`database.CLE_PLANCHER_ANNULATION`, lu par `undo.plancher`) — aucun acte d'avant, de toute sorte, n'est plus offert. **Le déplacement d'une entrée de la grille de travail** (« ↕ Ranger », `PUT /api/grilles/{id}/ordre`) s'annule, lui seul des actes sous `grille` (`undo._SQL_ORDRE_DU_MODE_LIBRE`) : l'inverse rend à ces entrées, entre elles, l'ordre d'avant, aux places qu'elles tiennent (`undo._inverser_ordre`) ; si elles ont été rangées depuis, le 409 de CONC-3 le dit, et l'acte est passé si la grille n'est plus la grille de travail ou si l'agent ne peut plus ranger. `GET /api/undo/prochain` + `POST /api/undo` (404 si rien, 409 si l'acte ne s'annule pas) ; **UI Ctrl+Z** dans l'Atelier et la page Annotation, la partie commune dans `static/lib/annulation.js`. Dormant : grammaire/validation, **redo**. Cf. `docs/undo.md`.

**Les relevés s'annulent** (ANN-7, tranche 1) : poser, modifier, retirer — un relevé de
région comme de surface —, avec les deux questions ci-dessous (écrire maintenant là où
l'inverse touche ; la planche ou la région est-elle encore celle de l'acte) et deux de plus :
la grille est-elle encore ACTIVE à la version du relevé, et son entrée existe-t-elle encore,
sans quoi l'acte est passé. Une modification que quelqu'un a recouverte depuis reçoit le 409
de CONC-3. La suppression d'une région rétablie rend ses relevés, leurs doutes et ses
passes, depuis l'instantané profond ; ceux qui ne se rétablissent plus sont comptés
(`releves_non_rendus`). Retirer un relevé par la levée d'un doute s'annule comme un retrait.
Le Ctrl+Z d'une CRÉATION de région est refusé par le 409 nommé, qui offre « Passer ce
geste », dès qu'un relevé vit sur elle ou sur l'un de ses descendants, quel qu'en soit
l'auteur et même d'une grille désactivée (le patron de l'annotation), qu'une passe d'un
AUTRE y vit — la sienne part avec la région, la doctrine de CONC-4 pour la situation
(pilotage, 2026-10-26) —, ou qu'un relevé d'un autre la désigne par son LIEN
(`undo._garder_releves_de_creation`) : la suppression brute emportait relevés et passes par
CASCADE, sans instantané. Un relevé est « d'un autre » par son AUTEUR ou par un acte d'un
autre à son journal — hors l'acte `fusion` qu'une fusion d'entrées écrit sur chaque relevé
qu'elle déplace (`grilles.ACTE_FUSION`, qui n'est pas non plus un travail sur l'album) —,
jamais par son seul dernier retoucheur ; le refus nomme un auteur
autre que soi lu sur l'objet (`auteur`, puis `modifie_par`), sinon « ailleurs ». Ctrl+Z
d'une retouche de relevé rend aussi `modifie_par` et `modifie_le`. **Après une MONTÉE DE
VERSION** (qui, elle, ne s'annule pas : un acte sous `grille`) : défaire une pose ou une
retouche lit le relevé actuel, passé dans la nouvelle version — une retouche dont la valeur
rendue n'y existe plus est passée ; rendre un relevé retiré, ou ceux d'une région supprimée,
le rend dans la version ACTIVE s'il y convient (`grilles.convient`, `undo._version_pour_rendre`),
et l'acte est passé sinon — une passe, si la montée ne l'aurait pas rouverte ; et
`entree_cle` est parmi les valeurs que Ctrl+Z compare à la création, si bien que défaire la
pose d'un relevé fusionné reçoit le 409 nommé, qui offre « Passer ce geste ». **Après « Passer
dans une grille… »** (J8, qui ne s'annule pas non plus) : `grille_id` est lui aussi comparé à
la création, et une RETOUCHE d'avant le passage n'est pas défaite dans une autre grille que la
sienne — le 409 nomme qui l'y a passé (`grille_id`, « la grille a été modifiée »), même quand
l'entrée d'arrivée porte la même clé et la même valeur.

**Avant d'écrire, deux questions, et un acte qui échoue à l'une est PASSÉ** (AUTH-14, 2026-10-15). `regions`, `planches`, `albums` et `personnages` n'avaient pas d'`AUTOINCREMENT` : l'identifiant d'un objet détruit revenait au suivant, et tout identifiant que le journal garde — `cible_id`, instantanés — pouvait désigner un AUTRE objet, dans une autre collection. **Depuis la v30 (2026-10-16) ils ne reviennent plus** (§ Schéma & migrations) ; les témoins ci-dessous RESTENT, pour les actes d'avant la v30 — leurs identifiants ont pu être repris avant elle — et comme défense en profondeur : un identifiant rendu par une transaction défaite, une ligne posée à la main. Les tests du cloisonnement de Ctrl+Z ramènent leur base à la numérotation d'avant pour les mesurer encore. **Un cinquième témoin depuis la tranche 3b** (E8) : une REMISE À ZÉRO de l'album — ou de la planche — journalisée depuis l'acte (`undo.planches_remises_a_zero`, l'acte `repartir` sous le document) ; l'acte est passé, « l'état d'avant ne peut plus être rétabli » — Ctrl+Z ne remonte pas au-delà, et un geste d'un autre album ou d'une autre planche s'annule encore. Il se lit AVANT l'objet et ses lieux, par la planche où vivait la région au moment de l'acte (le journal) : la création d'une région que la remise à zéro a effacée tombait sinon dans la première phrase (relecture croisée de la 3b, constat 4). Sa phrase ne se dit qu'à qui écrit encore la planche remise à zéro ; à tout autre, la première. (1) **Peut-on écrire maintenant à chaque endroit que l'inverse touche** — la région, la planche de CHAQUE nœud d'une suppression rétablie, le parent rendu, le personnage reposé ? `undo.annuler` prend `ecrivable` en argument OBLIGATOIRE, que la route tire des accesseurs gardés sous la portée de la requête (`undo.lieux`). Le résiduel du 2026-08-28, « un droit d'écriture ailleurs suffit », est fermé. (2) **L'objet est-il encore celui de l'acte ?** Quatre témoins, sans changement de schéma : aucune création journalisée sous cet identifiant depuis l'acte ; la planche au moment de l'acte ; l'album importé après l'acte ; une suppression journalisée depuis l'acte et non annulée. Un personnage doit être vu de l'agent et né avant l'acte ; un parent rendu se valide comme la route (`_validate_parent`). Si l'une répond non, ou si une contrainte de la base refuse l'inverse, l'acte est **passé** : une trace append-only (`type='abandon'`, `cible_table='annulation'`) le sort de la pile — retenue de toute sortie (`tools/_commun.CIBLES_RETENUES`), hors du compte des actes d'un compte —, et le Ctrl+Z suivant défait le geste d'avant. **Définitivement** : l'acte ne revient pas si l'objet est rétabli plus tard, c'est voulu. Le refus dit deux phrases et rien de l'objet — « Ne s'annule plus : *geste* — la région n'est plus à votre portée », ou « … — l'état d'avant ne peut plus être rétabli » ; une seule pour tout ce qui est hors de portée, sans quoi la différence entre « supprimée » et « reprise ailleurs » fuirait. Là où l'agent lit et écrit, le conflit de version (CONC-3) est inchangé. Les trous qui restent (une planche reprise dans un album importé avant l'acte, une région disparue et reprise sans événement, une reprise dans la même seconde) sont écrits dans `docs/undo.md` et dans la fiche ; la garde d'écriture les tient tous, c'est l'identité qui manque. Le remède de fond, des identifiants qui ne reviennent plus, attendait la migration v30 (`COL-3`) ; il est arrivé avec elle le 2026-10-16, et ne vaut que pour les identifiants nés après elle.

### Lexique situé (A4, v17)

**Retiré par la v39** (ANN-7, le basculement) : ses tables, son panneau, ses routes et les gestes d'un tag n'existent plus ; définir une entrée, la dire provisoire ou définie se fait dans une grille (`grille_entree.etat`, § Données, les GRILLES). Ce qui suit est son histoire.

Couche définitionnelle **SKOS** sur le vocabulaire ÉMERGENT (dimensions, valeurs **et** tags — le même patron « contrôlé-mais-ouvert »). Chaque terme porte `definition` (pour un tag, sa `description` legacy EST la définition), `note_portee` (SKOS `scopeNote` = le « situé »), `etat` (`provisoire`→`defini`, miroir `auto→validé`) et `collection_id` (**portée d'appartenance** : NULL = global, sinon local ; promotion → NULL via `ON DELETE SET NULL`, patron *mentions→entités*). Édition : `PATCH /api/attributs/{dimensions,valeurs}/{id}/lexique` + `PATCH /api/tags/{id}/lexique` (partielle) ; `GET /api/lexique` (read model + **% défini** via `database.lexique_resume`). UI : bouton **📖 Lexique** sur Exploration → modale accessible (`dialog.js`). Un tag s'y **renomme**, se **fusionne** dans un autre et se **supprime** (ANN-8 : `PUT /api/tags/{id}`, `POST /api/tags/{id}/fusion`, `DELETE /api/tags/{id}` — les deux derniers jouables `a_blanc`, pour dire le nombre de régions avant la confirmation ; seuls les TAGS des régions touchées sont réécrits dans l'index, sans analyse de langue (`database.reindex_tags_regions`) ; journal sous la cible `tags`, retenue de toute sortie, hors Ctrl+Z ; logique d'écran dans `static/lib/gestes-tag.js`). Exporté en SKOS (records + paradonnée) jusqu'au basculement d'ANN-7, qui l'a retiré des sorties. Cf. `docs/lexique-situe.md`.

### Alignement d'autorité (A5, v18)

Relie une **entité personnage** à des référentiels externes (`personnage_alignement` : personnage → 0..N URI Wikidata/VIAF/IdRef…, chacune un `skos:exactMatch`). `source` **auto-détectée** depuis l'hôte de l'URI (contrôlé-ouvert ; NULL si inconnu). `CASCADE` à la suppression ; la **fusion** de personnages recolle les alignements (dédup par URI). Édition : `GET/POST/DELETE /api/personnages/{id}/alignements` + UI dans la **fiche d'un personnage** de la page Annotation (« Fiche », depuis le locuteur ET la boîte personnage ; `static/lib/alignements.js`) — le panneau Personnage de l'Atelier est parti avec son mode Annotation. Export : `personnages.alignements[]` + table CSV + indicateur `% aligné`. Les **contributeurs** restent hors périmètre (chaînes non-entités → promotion requise d'abord, dormant). Cf. `docs/alignement-autorite.md`.

### Domaines analytiques (piste B, v20)

**Retiré par la v39** (ANN-7, le basculement) : domaines, dimensions et valeurs, leurs routes, leur panneau, `lexique_import.py`, l'outil et son modèle n'existent plus ; le vocabulaire d'un projet est une grille, ses rubriques rangent ses entrées (§ Données, les GRILLES). Ce qui suit est son histoire.

Palier `domaine` qui **regroupe les dimensions facettées** par champ analytique (émotions, représentation…) — les émotions ne sont **qu'un domaine**, pas un module figé. Table `domaine` (émergent, **même couche lexique SKOS** que dimensions/valeurs/tags) + `attribut_dimension.domaine_id` (**NULL = hors domaine**). **ORTHOGONAL à `cible`** : un domaine peut grouper des dimensions personnage ET case. Suppression d'un domaine → `domaine_id` NULL (`ON DELETE SET NULL`, promotion). API : `GET/POST/PATCH/DELETE /api/domaines` + `PATCH /api/domaines/{id}/lexique` + `PATCH /api/attributs/dimensions/{id}/domaine`. `GET /api/lexique` renvoie `domaines` + le `domaine_id` des dimensions. UI : dans le panneau **📖 Lexique**, dimensions regroupées sous leur domaine (+ sélecteur). Export : records + CSV + roll-up (% défini inclut les domaines), jusqu'au basculement d'ANN-7, qui l'a retiré des sorties. **Amorçage en lot** du vocabulaire (domaines → dimensions → valeurs + lexique) depuis un tableur CSV point-virgule : cœur partagé `lexique_import.py` (parsing + upsert **pré-remplir sans écraser** comme l'OCR, idempotent, portée = `collection_id`), exposé par **deux minces enveloppes** — CLI `tools/importer_vocabulaire.py` (`--collection`, `--dry-run` ; modèle `tools/vocabulaire-modele.csv`) et route `POST /api/lexique/importer` (bouton **Importer** du panneau 📖 Lexique). Cf. `docs/import-vocabulaire.md`. Différé (dormant) : nouveaux **types d'ancre** (planche/album/scène = nouvelle jointure). Cf. `docs/domaines.md`.

### Matériel de numérisation (A6, v19)

Consigne le matériel de scan des planches. `pipeline/ingest.read_metadata()` lisait déjà la résolution et le mode via Pillow mais les **jetait** ; désormais l'ingest **persiste** `planches.dpi_x`/`dpi_y`/`mode` (auto, lecture seule — un fait matériel du fichier). Les **dimensions physiques (cm)** sont **DÉRIVÉES** (`database.dimensions_cm` : px÷dpi, jamais stockées, même doctrine que le numéro éditorial). `albums.source_numerisation` (appareil/conditions, humain) vit au niveau **album** (campagne de scan = album, à côté de `format_physique`). Backfill des planches pré-v19 : `tools/reindex_materiel.py` (re-lit les masters ; `--force`/`--dry-run`) — seulement là où le fichier est encore le scan (`master_origine` NULL) : une copie de travail n'a ni la résolution ni le mode du scan (IMG-1). UI : champ source dans le formulaire album (Bibliothèque) + résolution/mode/cm affichés par planche. Export : records planche + album, tables CSV, roll-up `couverture.planches.materiel` (`% avec résolution`, modes). Cf. `docs/materiel-numerisation.md`.

### Concurrence SQLite

Fichier unique, mode **WAL**, `foreign_keys=ON` + `ON DELETE CASCADE`, `busy_timeout=5000`. Un job ML de fond peut entrer en contention avec une requête : `main.py` a un `@app.exception_handler(sqlite3.OperationalError)` qui transforme un « database is locked/busy » en **409** explicite (réessayer) plutôt qu'un 500. Le chargement à froid de spaCy (~10 s) doit se faire **hors transaction d'écriture** (`nlp.ensure_loaded()` / `prewarm()`), sinon il bloque les écritures concurrentes.

### Deux écrans sur la même planche (CONC-3, CONC-4)

**Un enregistrement fait sur une valeur PÉRIMÉE est refusé par un 409 qui nomme qui l'a changée et quand** (`conflit.py`, `static/lib/conflit.js`). L'écran envoie la valeur qu'il VOYAIT — `note_vue` (annotation), `vu` (texte, géométrie, type, rattachement d'une région), `personnage_vu` (locuteur, personnage montré : CONC-4, en corps pour `PUT`, en paramètre pour `DELETE`) —, la garde se lit sous le verrou d'écriture (`conflit.verrouiller`), et le bandeau de l'Atelier garde la saisie et offre « Remplacer par la mienne » / « Garder l'autre ». La valeur vue reste FACULTATIVE pour l'API (Q8) : sans elle, le dernier gagne. La grammaire n'a pas de garde (« le dernier gagne par token », retenu par Hugo le 2026-10-21) ; les tags n'en avaient pas (leurs différences commutaient), et ce que portaient les attributs de case se pose depuis la v39 en relevés, gardés par leur valeur vue (§ Données, les GRILLES). **La planche ouverte n'est PAS rechargée en temps réel** (Hugo, 2026-10-21) : l'Atelier compare toutes les trente secondes — rien quand l'onglet est caché — et au retour sur l'onglet une empreinte par région (`GET /api/planches/{id}/empreinte`, `empreinte.py`, bornée comme la planche et filtrée comme ce qu'on en lit) et montre « ⟳ Actualiser » si quelque chose a changé AILLEURS ; ses propres écritures, notées au passage dans `apiSend`, ne se signalent pas (`static/lib/signal-planche.js`, avec sa limite écrite). **La page Annotation fait de même** (ANN-7, tranche 2, commit 6) : la route rend aussi, À PART, l'empreinte des relevés, passes et doutes de chaque zone (`releves`, et « planche » pour la surface), et celle du plan de chaque grille OUVERTE active (`plans`, `empreinte.empreintes_plans` : une étiquette née, renommée ou rangée ailleurs) — l'Atelier, qui n'en montre rien, ne lit que `regions` et ne se voit donc jamais signaler un relevé posé ailleurs. Actualiser passe par les gardes d'un changement de planche : rien de la saisie ne se perd.

### Chemins : code vs données (`config.py`)

Les chemins de **code** (`static/`, `templates/`, `lib/kumiko`) sont relatifs au dépôt (`BASE_DIR`). Les chemins de **données** dérivent de `DATA_DIR`, **configurable** :
- `BD_DATA_DIR` : racine de `corpus/` + `derivatives/` + base (défaut : le dépôt). Un chemin relatif est résolu contre le dépôt, pas contre le CWD.
- `BD_DB_PATH` : chemin explicite de la base SQLite.

Ces variables servent à isoler les tests (`tests/conftest.py` les patche ou lance un serveur isolé) et à déployer les données ailleurs que dans le dépôt.

Les images d'un album vivent dans `corpus/album_<id>/` (copies de travail depuis la v34, IMG-1 ; masters des planches d'avant, jusqu'au rattrapage) et `derivatives/album_<id>/` (dérivés web), nommés d'après l'identifiant de la ligne `albums` (`pipeline/ingest.py`). Détruire l'album les efface **par référence** (COL-3, tranche 3, D6 : les images appartiennent au document, et une copie sœur pointe vers les fichiers de celle dont elle a été tirée) — un fichier ne quitte le disque que lorsque plus aucune planche ne le désigne, un dossier qui ne contient rien d'employé part en entier comme avant, et le dossier vide d'une copie détruite avant sa sœur est élagué avec la dernière (`socle._effacer_les_images_d_une_copie`, qui n'efface ailleurs que dans les dossiers de
la copie que des chemins `corpus|derivatives/album_<N>/<fichier>` résolus sous eux, et rien
du tout sans forme relative de ses dossiers). Symétriquement, **un import n'écrit jamais sur
un chemin qui existe déjà sur le disque, ni sur un chemin qu'une planche désigne**
(`ingest.numero_occupe`, relecture croisée de la v31) : le numéro d'une nouvelle planche
saute au premier dont les fichiers sont libres, un numéro explicite pris ainsi est un 409,
et un fichier qu'un import efface sur un échec est forcément le sien ; ce ménage peut
échouer (`ignore_errors`), et avant la v30 l'identifiant revenait au suivant, qui retrouvait alors les images d'un autre. **Un album neuf ne reprend jamais un dossier qui existe déjà** (COL-3, 2026-10-16) : `ingest.ecarter_dossiers_d_album` le renomme `album_<id>.ecarte-<AAAAMMJJ-HHMMSS>` à côté de lui (suffixe `-2`, `-3`… si le nom est pris), n'efface rien, et le journal du serveur (`bd_annotator`, avertissement) dit quel dossier est parti où. Si le renommage échoue (fichier verrouillé, droits), le numéro est SAUTÉ — la ligne est retirée, l'avance du compteur validée tout de suite — et l'album naît au suivant, dans un dossier vide ; après vingt numéros d'affilée refusés, la création répond 503. Ces dossiers mis de côté ne s'affichent nulle part dans l'application (décision de Hugo du 2026-10-16) : ce sont des scans d'albums détruits, et `docs/exploitation.md` dit comment les lister sur le serveur et quand les effacer.

### Numérotation éditoriale & citation

Une planche a un `role` (`recit` = narrative/numérotée ; sinon paratexte, écarté de la numérotation). `planches.numero` est son RANG dans l'album : posé à l'import, il se change depuis le 2026-10-22 (UX-11) par `PUT /api/albums/{id}/ordre-des-planches` — ↑ ↓, ⇈ ⇊ et « Ranger par nom de fichier » dans la fiche d'un album —, qui redistribue les numéros existants sans toucher aux fichiers (leurs chemins sont écrits sur la planche ; un import ne prend qu'un numéro dont les FICHIERS sont libres, `ingest.numero_occupe`), garde « écrire dans l'album », se journalise sous le document hors de Ctrl+Z et refuse par un 409 nommé un ordre que l'écran n'avait pas vu. Le **numéro éditorial est DÉRIVÉ, jamais stocké** (`database.numeros_editoriaux()` : rang parmi les planches `recit`). Les citations `pl·c` / `pl·c·b` sont aussi dérivées (`citations_regions()`). Voir `docs/numerotation-et-citation.md`.

### Statut de relecture par planche (ANN-4, v21)

Statut de **relecture grammaticale** (`à faire` / `en cours` / `faite`), **orthogonal** à `statut` (pipeline) et `validee` (validation binaire). **DÉRIVÉ jamais stocké** (`database.relecture_planches()` : relus = tokens `corrigé`|`validé` via `tokens_effectifs` ; 0 relu → `à faire`, partiel → `en cours`, tous relus → `faite`) ; seul l'**override** est stocké (`planches.relecture`, NULL = suivre le dérivé). `GET /api/albums/{id}/planches` renvoie `relecture_statut` ; `PATCH /api/planches/{id}/relecture` force/libère. UI Bibliothèque : pastille (couleur renforçante, libellé porteur) + sélecteur d'override + filtre. Cf. `docs/relecture.md`.

### ShareDocs (WebDAV)

`pipeline/sharedocs.py` : client WebDAV (RFC 4918) pour ShareDocs Huma-Num — `PROPFIND` / `GET` / `PUT`, Basic Auth. Les identifiants restent **en mémoire serveur uniquement, jamais sur disque**. Les tests le simulent via httpx `MockTransport` (aucun réseau réel).

**Deux sortes de sessions (SHARE-1)**, et c'est la décision : les deux, pas l'une ou l'autre.

- La session d'**INSTANCE** (`BD_SHAREDOCS_URL/USER/PASS`) est vivante **dès le démarrage**, sans que personne ne clique — sinon elle ne sert de repli à personne. Non validée au chargement (un PROPFIND ferait dépendre le boot d'Huma-Num). La **couper ou la remplacer est réservé aux administrateurs** : sans cette garde, la première personne qui clique « déconnexion » prive tout le monde du repli. Coupée, elle ne repart pas de l'env (sinon la couper n'aurait aucun effet).
- Les sessions **PERSONNELLES**, une par principal. Résolution : **la mienne si j'en ai une, celle de l'instance sinon** ; forcer un compte absent est une **erreur nommée**, jamais un repli silencieux. `GET /api/sharedocs/etat` dit lequel répondrait (`actif`), et le compte se **choisit** à l'écran — le sélecteur gouverne tout le panneau, pas seulement le dépôt.
- **Le module ne sait RIEN du proxy** : il range des identifiants sous la clé qu'on lui donne, et `principal` est un paramètre **obligatoire** (keyword-only sans défaut) — un défaut ferait retomber un appelant distrait sur le compte de l'instance, ce qui marcherait parfaitement et déposerait sous le mauvais compte. Qui est « je » se décide dans `main._principal_sharedocs` : emplacement unique **hors proxy** (mono-poste inchangé), le login derrière le proxy, et **aucune session personnelle sans identité** (fermeture par défaut, comme la portée vide d'AUTH-2).
- **Le dépôt de sauvegarde est journalisé** (A3, `cible_table='sharedocs'`, invisible à l'undo dont la liste de tables est blanche) et l'événement distingue **la personne qui a cliqué** du **compte Huma-Num employé**.

### Sauvegarde

`pipeline/backup.py` : snapshot SQLite cohérent par `VACUUM INTO` → zip horodaté. Téléchargeable (`/api/sauvegarde`) ou déposable sur ShareDocs — les deux **réservées aux administrateurs** (DROIT-1, `_exiger_admin_sauvegarde`), la sauvegarde restant ENTIÈRE : elle a changé de public, pas de portée.

## Conventions de code

- **Routes API** : préfixe `/api/`, verbes/noms en français (`/api/planches/{id}/segmenter`, `/deplacer`, `/reordonner`). Pages HTML sans préfixe.
- Pas de cache sur les assets : un middleware force `Cache-Control: no-cache` sur `/static` et les pages, car le navigateur intégré d'un IDE sert sinon des CSS/JS périmés.
- **CSP** (SEC-2) : un middleware pose `Content-Security-Policy` sur **toute** réponse — `script-src 'self'` sans `'unsafe-inline'`, ce qui ne coûte rien puisque les gabarits n'ont aucun script inline. `/docs` et `/redoc` reçoivent une politique DISTINCTE (le CDN de Swagger et ReDoc autorisé, `object-src`/`base-uri`/`frame-ancestors` toujours fermés) : une politique par surface, jamais une exemption. Seule tolérance, écrite : `style-src 'unsafe-inline'` pour dix largeurs CALCULÉES, avec `style-src-elem 'self'` qui garde le canal élément strict. `tests/test_csp.py` EXÉCUTE la politique dans un vrai Chromium (`securitypolicyviolation`) — c'est lui qui a trouvé le favicon `data:` et le logo distant de ReDoc, invisibles à la lecture ; un blocage assumé se déclare dans `BLOCAGES_ADMIS` avec sa raison.
- Export disponible en **JSON-LD / CSV / TEI P5** (`main.py`, routes `/api/export/*`). Texte libre assaini avant sérialisation : `_xml_safe` (retire les caractères interdits XML 1.0 → TEI re-parsable) et `_csv_safe` (préfixe `'` une cellule débutant par `= + - @` → anti-injection de formule tableur). **Tout CSV qui sort est séparé par des POINTS-VIRGULES, en UTF-8 avec BOM, ses décimaux à VIRGULE** (ANN-7, Hugo, 2026-11-11 : un Excel français ouvrait les virgules en une seule colonne, et lit « 0.8571 » comme du texte) — routes, voie du dépôt, outils de `tools/` : l'écrivain se prend dans `sortie_csv.py`, jamais un `csv.writer` à la main ; il met la virgule à tout `float` et `Decimal` qu'on lui passe et laisse toute chaîne telle quelle (« 1.5 » dans une bulle reste « 1.5 »), et un nombre de décimales fixe passe par `sortie_csv.nombre`, jamais par un `.replace('.', ',')` ; `tests/test_separateur_csv.py` balaie le source et JOUE chaque sortie. R : `read.csv2` ; pandas : `sep=";", decimal=","`.
- `tests/test_regressions.py` : un test de non-régression par bug corrigé.
- **CSRF** (SEC-2) : un middleware refuse toute requête **POST/PUT/PATCH/DELETE** qui ne
  porte ni `X-BD-Requete` (`main.EN_TETE_REQUETE`) ni un `Sec-Fetch-Site: same-origin` posé
  par le navigateur. Il est **déclaré AVANT `_csp`** à dessein — Starlette applique les
  middlewares dans l'ordre INVERSE de leur déclaration, et le déplacer ferait ressortir son
  403 sans politique de sécurité, rendant fausse la promesse « sur TOUTE réponse ». La
  mesure qui a cadré le correctif : sur 72 routes mutantes, **61 étaient déjà hors
  d'atteinte** (méthode ou Content-Type non « simples » → préflight, et l'application ne
  sert aucun en-tête CORS) ; **onze restaient forgeables par un `<form>`**, dont
  `POST /api/undo`, les trois passes ML et les deux imports de fichier. Ce n'est PAS
  `SameSite=Lax` qui manquait : le cookie Authelia le porte, mais sur le domaine PARENT
  `edito-revue.fr`, et `SameSite` raisonne par domaine ENREGISTRABLE — tout
  `*.edito-revue.fr` est *same-site* et reçoit le cookie. **Trois conséquences pour qui
  écrit du code ici**, et les trois se sont manifestées le jour même :
  - `apiSend` pose l'en-tête : une écriture ordinaire n'a rien à faire — un corps
    `FormData` y part en multipart depuis UX-11, et l'import en lot de la Bibliothèque passe
    par là. Un **`fetch` construit à la main** (les deux envois multipart de l'Atelier, le
    zip de figures) doit le poser
    LUI-MÊME — `test_csrf.py` balaie `static/**/*.js` et l'exige de tout `method:`
    littéral mutant.
  - **Un client de test qui parle au serveur LIVE ne passe pas par la fixture `client`** :
    il prend `ECRITURE` et non `ADMIN` (`tests/conftest.py`). Le mode d'échec est
    silencieux et cher — la réponse 403 se lit `{"detail": …}`, donc un
    `.json()["id"]` de fixture lève un **`KeyError`**, douze minutes après le lancement
    du navigateur. **Neuf fichiers de test et un outil** sont tombés là-dessus, dont
    six qu'une première passe de relecture avait manqués.
  - **Un outil hors navigateur doit poser l'en-tête** (`tools/semer_demo.py` importe
    `main.EN_TETE_REQUETE` plutôt que de recopier la graphie : `tools/` est hors
    couverture, une divergence y donnerait un outil cassé et une suite verte).
- **Accessibilité (WCAG 2.1 AA)** : les accents pleins `--accent-*` servent les fills / bordures / marqueurs (seuil graphique 3:1) ; pour du **petit texte** coloré, utiliser les tokens d'encre AA-sûrs (`--ink-red`, `--danger`, ou un accent **assombri** en thème clair) — **jamais l'accent brut**, qui échoue le 4.5:1. L'audit axe (`pytest -m e2e`) verrouille la non-régression.
- **La documentation d'USAGE est distincte des notes de conception**, et elle tient en deux fichiers : `docs/guide-utilisateur.md` (les gestes — le parcours en neuf étapes et les surfaces) et `docs/modele-et-droits.md` (les objets et les règles — hiérarchie, collections, groupes, qui peut quoi, vocabulaire, régimes de diffusion). Tout le reste de `docs/` explique POURQUOI une décision a été prise, jamais comment se servir de l'outil : y envoyer quelqu'un qui cherche « comment faire » est l'erreur que ces deux fichiers ferment. Ils sont la moitié documentaire d'UX-6, écrite avant l'écran d'accueil qu'elle alimentera.
- `docs/` documente les décisions de conception non évidentes (grammaire, numérotation, round-trip, sécurité, Docker) ; `pilotage/` est le **suivi vivant** ticket-par-ticket (une fiche par chantier, cf. § Pilotage ; `docs/backlog.md` n'en est plus que le renvoi), `docs/roadmap.md` la **vue stratégique par pistes** (cap + ordre conseillé), `AUDIT.md` l'audit technique daté. `spike/` et `tools/` sont hors couverture (`.coveragerc`). L'**export de métadonnées** (description du corpus + IIIF ; scripts hors-app `tools/gerer_collections.py` — gestion des collections, seul outil d'écriture —, `description_collection.py`, `metadonnees_collection.py`, `iiif_manifest.py`, `valider_iiif.py`) est documenté dans `docs/export-metadonnees.md`.
