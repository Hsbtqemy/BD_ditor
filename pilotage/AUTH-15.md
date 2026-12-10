---
chantier: AUTH-15
statut: interrompu
---

# AUTH-15 — fermer l'écriture d'un membre sur la base, sans toucher aux autres

**Arrêté sur** — 2026-12-10, `5ba5e27` : **la ligne de membre règle son accès à la base**,
serveur (v41) et écran, tests verts. Restent la passe de Hugo sur la recette et la case
d'une page ouverte avant la fermeture, que rien n'a encore jouée.

**Point de départ** — 2026-12-09 : la demande de Hugo et la règle lue dans le code ; le
2026-12-10, le cas des deux lignes tranché, l'effet sur le travail fait vérifié et la forme
de la ligne choisie sur maquette ; le même jour, `0f8a5a1` puis `2f25052`, `780fc02` et `5ba5e27` — la suite par défaut entière jouée sur `6be3fe0`, son seul rouge réparé par `5ba5e27`.

## Reste

### Décisions de Hugo

- [x] **La règle est choisie** — attendu : l'option retenue écrite dans le Contexte. (a) proposée : un niveau d'accès à la base PAR LIGNE de membre du projet (`projet_acces`), « comme le projet », « lecture » ou « écriture », qui remplace pour ce membre la position du projet ; (b) écartée en proposition : une ligne explicite de la base qui l'emporte sur l'accès dérivé, ce qui donnerait aux lignes de la base un autre sens qu'à celles de toute autre collection. Tranché par Hugo le 2026-12-10 : **(a)**, avec « aucun accès » en plus
- [x] **Le cas d'une personne membre par deux lignes est tranché** — attendu : écrit dans le Contexte, pour un étudiant membre par son login ET par le groupe `etudiants`, quand la ligne du groupe passe en lecture : (1) la ligne la plus généreuse l'emporte (la règle des accès aujourd'hui), donc il écrit encore ; ou (2) la ligne la plus restrictive l'emporte. Tranché par Hugo le 2026-12-10, ni l'un ni l'autre : **la ligne de son COMPTE prime** (cf. Contexte)
- [x] **Le rôle reste cumulé, seul le niveau de la base suit le compte** — attendu : Hugo confirme qu'un compte `membre` par son login et `responsable` par un groupe reste responsable (la règle d'aujourd'hui), la primauté du compte ne valant que pour le niveau de la base. Confirmé par Hugo le 2026-12-10
- [x] **La maquette de la ligne de membre est tranchée** — attendu : une maquette interactive de « Qui y entre » dans la fiche d'un projet de l'Administration, et de « Qui entre » de la base (groupe « Par le projet »), sur laquelle Hugo a choisi la forme du réglage et ses mots. Tranché par Hugo le 2026-12-10 : la forme A, deux listes, retouchée (cf. Contexte, « La forme de la ligne »)

- [x] **Ce que devient « gérer le vocabulaire » est décidé** — attendu : le libellé de l'acte `vocabulaire` d'`autorisation.ACTES` réécrit ou retiré, sur les mots de Hugo. Tranché par Hugo le 2026-12-10 : **retiré** — créer et renommer une étiquette provisoire n'est qu'une part d'« annoter » ; vu le 2026-12-10 : le vocabulaire d'hier est parti avec la v39 (ANN-7), une grille se gère par qui gère le projet, et un écrivain ne fait que créer et renommer des étiquettes provisoires du Mode libre — « Qui entre » promet encore l'ancien geste à tout écrivain

- [x] **La ligne de membre offre aussi « aucun accès »** — attendu : la valeur écrite dans le Contexte avec sa raison. Tranché par Hugo le 2026-12-10 : « comme le projet », « lecture », « écriture » et « aucun accès », pour mettre un compte en pause dans un projet sans le retirer ; la désactivation dans toute l'instance reste une idée gardée, dans `AUTH-7`

### Le serveur

- [x] **Fermer l'écriture d'un membre lui laisse la lecture de la base, et rien d'autre ne change** — attendu : base ouverte, deux membres A et B ; la ligne de A réglée à « lecture » ; A reçoit 404 en écriture sur un album de la base et le lit, B écrit encore ; remise à « comme le projet », A écrit de nouveau. Joué sous les deux identités, sur la route d'écriture d'une région — fait le 2026-12-10, `test_fermer_l_ecriture_laisse_la_lecture_et_rien_d_autre_ne_change` (`tests/test_acces_base.py`), sur la note d'une région
- [x] **« Aucun accès » ferme la base sans sortir du projet** — attendu : la ligne de A à « aucun accès » sur une base ouverte ; A reçoit 404 en lecture sur un album de la base, figure toujours dans `GET /api/projets/{id}/membres` à son rôle, nomme encore le projet dans `GET /api/projets` ; une autre collection du projet où A entre par une ligne à son nom lui reste ouverte ; remise à « comme le projet », A lit et écrit de nouveau — fait le 2026-12-10, `test_aucun_acces_ferme_la_base_sans_sortir_du_projet`
- [x] **Le réglage d'une ligne de GROUPE vaut pour tous ses membres** — attendu : le groupe `etudiants` membre du projet, sa ligne à « lecture » ; un compte qui porte ce groupe dans `Remote-Groups` lit la base sans y écrire ; un compte hors du groupe n'est pas touché — fait le 2026-12-10, `test_la_ligne_d_un_groupe_vaut_pour_ses_membres`
- [x] **La ligne du compte prime sur celle d'un groupe, dans les deux sens** — attendu : un compte membre par son login (« comme le projet ») et par le groupe `etudiants` (« lecture ») écrit dans une base ouverte ; sa ligne à « lecture » et celle du groupe à « écriture », il n'y écrit pas ; sans ligne à son login, la plus généreuse de ses groupes l'emporte — fait le 2026-12-10, `test_la_ligne_du_compte_prime_dans_les_deux_sens` et `test_sans_ligne_a_son_login_la_plus_genereuse_de_ses_groupes` ; quatre mutants de la règle tombent
- [x] **Fermer l'écriture n'efface ni ne change rien de ce qui est posé** — attendu : un compte qui a posé relevés, doute, passe, note et étiquette provisoire du Mode libre sur un album de la base ; sa ligne à « lecture » ; `GET /api/planches/{id}/releves` rend les mêmes relevés, avec le même auteur, le même état et les mêmes causes ; sa ligne rouverte, il retouche son relevé sans 409 — fait le 2026-12-10, `test_fermer_n_efface_ni_ne_change_rien_de_ce_qui_est_pose` : relevé, doute, passe et note ; l'étiquette provisoire est le relevé du Mode libre (« ton : ironie »)
- [x] **Le réglage se lit et se règle là où l'on règle le projet** — attendu : `GET /api/projets/{id}/membres` rend le niveau de chaque ligne à qui gère le projet, `PUT …/membres` le pose, journalisé comme un accès (`lien` sous `projet_acces`), non annulable ; 403 nommé à qui ne gère pas le projet — fait le 2026-12-10, `test_le_reglage_se_lit_et_s_ecrit_au_journal`, `test_qui_ne_gere_pas_le_projet_ne_regle_rien` ; la valeur s'écrit `acces_base` (« defaut », « lecture », « ecriture », « aucun »), omise elle ne change pas
- [x] **La migration v41 pose la colonne sans rien ouvrir ni fermer** — attendu : chargée depuis la vraie base v40 (`tools/fabriquer_base_de_version.py`, le dernier état v40 de `main`), chaque ligne existante vaut « comme le projet », et la portée de chaque compte de la base est la même avant et après — fait le 2026-12-10, `tests/test_migration_v41.py` sur `tests/bases/v40-a7685a0.sql` (bases aux trois positions, membres par compte et par groupe)
- [x] **« Qui entre » de la base dit le niveau propre à un membre** — attendu : `autorisation.acces_derives` rend pour A une ligne `lecture` « par le projet », et `GET /api/collections/{id}/acces-du-projet` la rend telle — fait le 2026-12-10, `test_qui_entre_de_la_base_dit_le_niveau_propre` ; une ligne « aucun accès » n'y est pas, chaque ligne porte aussi `acces_base`

### L'écran

- [ ] **Hugo ferme puis rouvre l'écriture d'un compte de test sur la recette** — attendu : dans l'Administration, fiche du projet, « Qui y entre », la ligne d'un compte membre passée à « lecture » ; ce compte, dans une autre fenêtre, ouvre une planche de la base dans la page Annotation et la voit éteinte comme une grille qu'on ne fait que lire ; la ligne remise à « par défaut (écriture) » et la page actualisée, il pose un relevé — la passe est écrite, `pilotage/qa/acces-a-la-base.md`, avec la page ouverte pendant la fermeture et « aucun accès »

- [x] **La ligne de membre a la forme retenue** — attendu : dans « Qui y entre » de la fiche d'un projet, une ligne de membre porte, après la liste du rôle, une seconde liste sans libellé visible, nommée « Accès de <qui> à la base » pour le lecteur d'écran et « Accès à la base » au survol, aux valeurs « par défaut (écriture) », « lecture », « écriture », « aucun accès » ; « par défaut (…) » suit la position du projet quand on la change et se lit en encre discrète, une valeur choisie en encre normale ; la ligne d'un responsable dit « propriétaire de la base » en texte, sans liste ; l'audit axe ne relève rien sur la fiche, dans les quatre thèmes — fait le 2026-12-10, `test_l_acces_d_une_ligne_a_la_base_se_regle_sur_sa_ligne` et `test_a11y_le_selecteur_et_le_bloc_peuple` (quatre thèmes) dans `tests/test_e2e_projets.py`. En thème sombre, l'encre discrète tombait à 4,43:1 sur le fond que Chromium donne à une liste : les deux listes de la ligne prennent `--bg-input` (4,94:1)

- [x] **La note de « Qui y entre » dit qu'une ligne « Entrés ici » s'ajoute** — attendu : sous la liste des membres de la fiche d'un projet, la note porte une phrase du sens de « Une ligne « Entrés ici » de la base s'ajoute à ce réglage », aux mots de Hugo ; aucune mention sur la ligne d'un membre, même quand une ligne « Entrés ici » en écriture lui garde l'écriture — fait le 2026-12-10, « Une ligne « Entrés ici » de la base s'ajoute à ce réglage. », sous la phrase d'avant, inchangée

- [x] **« Qui entre » de la base dit « par défaut »** — attendu : dans la Bibliothèque, onglet « Qui entre » de la base, groupe « Par le projet », un membre qui suit le projet se lit « membre · par défaut », un membre réglé à part « membre · lecture », avec les gestes de son niveau propre, et « Régler dans le projet ↗ » — fait le 2026-12-10, `tests/test_e2e_ecran_3a.py` : « membre · par défaut » dans la Bibliothèque, « membre · lecture » et ses actes (« lire ») dans l'Administration, le même module

- [x] **« Inviter… » du bac à sable n'offre pas le réglage** — attendu : dans un bac à sable, « Inviter… » de la ligne rayée, la ligne d'un invité porte son login, « depuis le … » et ✕, sans liste d'accès à la base ; `PUT …/membres` d'un bac à sable qui porte un niveau de base est refusé par un 422 nommé — fait le 2026-12-10 : la liste d'un bac à sable a son propre rendu, sans liste ; le 422 dans `test_pas_de_reglage_dans_un_bac_a_sable`

- [x] **Le cran « écriture » ne promet plus « gérer le vocabulaire »** — attendu : l'acte `vocabulaire` est sorti d'`autorisation.ACTES` ; dans « Qui entre » d'une collection (Bibliothèque et Administration) comme dans « Par le projet » de la base, le détail de l'écriture se lit « lire, annoter · organiser les albums · lancer la reconnaissance automatique » ; `tests/js/droits.test.js` ne connaît plus cet acte que dans ses cas d'histoire (AUTH-10), et aucun écran ne dit plus « vocabulaire » dans un niveau — fait le 2026-12-10, `0f8a5a1`

- [ ] **Une page ouverte avant la fermeture ne perd pas la saisie** — attendu : la page Annotation du compte ouverte sur une planche de la base, sa ligne passée à « lecture » dans l'autre fenêtre ; il écrit une note et quitte le champ : rien n'est écrit, un message le dit, la note reste dans le champ ; la page rechargée, la planche se lit éteinte

## Contexte

Le 2026-12-09, Hugo : « c'était l'idée de pouvoir modifier des droits d'accès à posteriori
sur certains comptes. Par ex. des étudiants qui auraient eu accès pour travailler, fermer
l'accès à la modification pour pouvoir corriger, mais laisser en lecture, et rouvrir
éventuellement. Tout en laissant les autres comptes actifs avec leurs propres droits. » Il
cherchait cette gestion fine dans la Bibliothèque et ne la retrouvait plus : la fiche du
projet ne règle que le rôle (membre ou responsable) et la position de la base (ouverte, en
lecture, protégée).

Ce qui marche déjà : dans une collection qui n'est pas la base, « Qui entre » règle chaque
ligne (lecture, écriture, propriétaire, et la case exporter). Fermer puis rouvrir
l'écriture d'un compte ou d'un groupe s'y fait en changeant sa ligne.

Ce qui manque, lu dans `autorisation.Portee.__init__` le 2026-12-09 : sur la BASE (D10,
COL-3, v31), un membre reçoit le niveau `collection.acces_membres`, le même pour tous, et
ce niveau DÉRIVÉ s'additionne aux lignes de `collection_acces` (les niveaux se cumulent, le
plus haut gagne). Sur une base ouverte, une ligne « lecture » posée à la main pour un
étudiant ne lui retire pas l'écriture. Le seul détour est de passer la base en lecture et de
redonner l'écriture à tous les autres, un par un : l'inverse du geste voulu.

**La règle (a) est retenue** (Hugo, 2026-12-10). Elle loge l'exception là d'où vient l'accès : la ligne de membre du projet.
Elle garde à « Qui entre » une seule règle sur toutes les collections, et un groupe membre
(une promotion) se ferme d'un geste. Elle touche `autorisation.py` (`bases_des_projets` doit
lire, pour chaque projet, le niveau des lignes par lesquelles le compte en est : son login
et ses groupes), `projet_acces` (une colonne, migration v41) et le module montable
`static/lib/membres-projet.js`, qui a deux hôtes : la fiche du projet et le dialogue
« Inviter… » du bac à sable (mode `bacASable`), où le réglage n'est PAS offert (Hugo,
2026-12-10).

**La forme de la ligne** — tranchée par Hugo le 2026-12-10 sur une maquette interactive à
quatre formes (deux listes ; les exceptions seulement, une pastille et un réglage replié ;
un tableau ; quatre boutons accolés), avec le même scénario : une promotion passée en lecture,
deux de ses étudiants avec une ligne à leur compte. Le tableau a paru disproportionné à Hugo,
les deux listes « la plus cohérente » : le niveau de la base prend la forme du rôle, une liste
native de plus sur la même ligne. Retouches de Hugo : la valeur par défaut se dit « par défaut
(écriture) » et non « comme le projet » ; le libellé « Base » devant la liste est retiré (ni
« Base » ni « Droits » : le second promettrait plus que l'accès à la base), la liste gardant
un nom accessible et une infobulle ; « par défaut (…) » en encre discrète, pour que les
exceptions ressortent sans pastille ; la ligne du responsable dit « propriétaire de la base »,
en texte. La maquette : https://claude.ai/artifact/2FZdo3DAqVbaa9qpXxYUvX (cadre « A — Deux
listes (retenue) », et « E » pour la Bibliothèque). Pas de réglage dans « Inviter… » du bac
à sable (Hugo, 2026-12-10). Une ligne « Entrés ici » qui s'additionne à la fermeture (cf.
plus bas) se dit par UNE phrase de la note sous « Qui y entre », et non par une mention sur
la ligne du membre (Hugo, 2026-12-10) : le cas ne mord que sur une ligne « Entrés ici » en
ÉCRITURE au nom d'un membre — une base ouverte après qu'on y eut donné l'écriture un par un,
ou un export accordé en écriture au lieu de lecture —, trop rare pour une lecture de plus.

**Deux lignes pour une personne** — Hugo, 2026-12-10 : « Si un membre rentre par le groupe
et par son compte, c'est son compte qui prime. » La ligne la plus PRÉCISE l'emporte, dans
les deux sens : ouvrir son compte rend l'écriture à un étudiant dont le groupe est fermé, et
le fermer la lui retire quand son groupe écrit. Entre plusieurs groupes, sans ligne à son
login, rien n'est dit : on propose la plus généreuse, la règle d'aujourd'hui. C'est une
règle NEUVE dans `autorisation.py`, où tout se cumule ; elle ne vaut que pour le niveau de la
base, le rôle restant cumulé (confirmé par Hugo le 2026-12-10).

**Deux niveaux suffisent** — Hugo, 2026-12-10 : « lecture et écriture suffisent ». Pas de
choix geste par geste (annoter sans organiser les albums, etc.) : « Qui entre » détaille
chaque niveau en gestes, mais les gestes d'un niveau s'accordent ensemble (AUTH-10), et
aucun niveau plus fin n'a jamais existé. L'export se règle déjà personne par personne dans
« Entrés ici » de la base ; la propriété de la base est le rôle de responsable.

**« Aucun accès », et la désactivation qu'on garde** — Hugo, 2026-12-10 : mettre un compte
en pause dans UN projet se fait par sa ligne de membre, à « aucun accès » ; il reste membre,
ses lignes restent, son travail aussi. Désactiver un compte dans TOUTE l'instance n'est pas
de ce chantier : l'idée est gardée, et elle est déjà conçue dans `AUTH-7` (le groupe
`archives` et une règle `deny` du portail), où le renvoi est posé.

**Ce que la fermeture fait au travail déjà fait** — vérifié dans le code le 2026-12-10, à la
question de Hugo (« ça ne risque pas de produire une erreur concernant les annotations
réalisées ? ») :

- Rien n'est effacé ni marqué. Un relevé ne porte aucun droit : il vit sur une région, et son
  état (« à revoir », « à compléter ») se dérive du texte et de la grille, jamais de son
  auteur. Relevés, doutes, passes signées, notes et le journal restent tels quels, avec leur
  auteur ; les autres continuent de les retoucher.
- Ce que le compte ne fait plus : écrire, répondre à un doute, marquer « terminée », et,
  s'il n'écrit dans aucun autre album du projet, renommer une étiquette provisoire du Mode
  libre (`autorisation.ecrit_dans_le_projet`, le fait `annotateur`). Rouvert, il retrouve
  tout.
- **Ctrl+Z pendant la fermeture PASSE l'acte, définitivement** (`routes/annulation.py`,
  `undo.annuler`, la doctrine d'AUTH-14) : si le compte écrit encore ailleurs — une autre
  collection, son bac à sable —, le Ctrl+Z qui vise un geste fait sur la base répond « n'est
  plus à votre portée » et sort ce geste de la pile ; rouvert, il ne pourra plus l'annuler.
  S'il n'écrit nulle part, Ctrl+Z est refusé (403) et rien ne sort de la pile. Effet mineur
  (un geste par appui), laissé à la doctrine d'AUTH-14 sauf avis contraire de Hugo.
- Une page déjà ouverte garde ses contrôles jusqu'au rechargement : la page Annotation lit
  `ecrivable` à l'ouverture (`static/annotation.js`, `ecrivable()`). Le geste suivant est
  refusé par le serveur, en 404 « introuvable » sur une planche qu'on voit encore : la règle
  « 404 sur une donnée » ; d'où la case de l'écran sur la saisie.
- Une ligne « Entrés ici » à son login sur la base, posée à la main, s'additionne toujours :
  fermer la ligne de membre ne la retire pas. « Qui entre » de la base les montre côte à
  côte, et la note de « Qui y entre » le dit (cf. « La forme de la ligne »).

Hors du chantier : la case « exporter », qui se règle déjà ligne par ligne dans « Entrés
ici » ; le responsable, propriétaire de la base quel que soit le réglage.
