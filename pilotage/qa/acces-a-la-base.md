---
passe: L'accès d'un membre à la base se règle sur sa ligne
chantier: AUTH-15
duree: 25 min
---

# QA — l'accès à la base, ligne par ligne

**Où** — la pile de recette locale, `https://bd.127-0-0-1.sslip.io`, reconstruite sur `2f25052`
(« Droits : un accès à la base propre à chaque ligne de membre (AUTH-15, v41) ») ou après, état
`apres-moustache` restauré (`C:\temp\bd-recette\etat-de-base.ps1 restaurer apres-moustache`).
Au démarrage, l'application migre la base en v41. Les mots de passe sont dans
`C:\temp\bd-recette\comptes.txt`, hors dépôt. Deux fenêtres côte à côte, à 1 280 px de large
(`fenetres.ps1 proprio stagiaire`).

**Le décor de l'état restauré** — « Projet principal » : `proprio` en est responsable,
`stagiaire` membre par son compte (et les groupes `annotateurs`, `etudiants`). Sa collection
de base, « Projet principal », est PROTÉGÉE et ne porte qu'un album vide, « Base QA ».
`stagiaire` écrit dans « Collection Test » par un accès à son nom : c'est pourquoi la passe
travaille sur une COPIE que `proprio` tire dans la base — `stagiaire` n'y écrit que par le
projet, et c'est ce réglage-là qu'on éprouve.

**Écrite le 2026-12-10** d'après le code d'`AUTH-15` ; jouée par personne à l'écran. Le
serveur est joué par `tests/test_acces_base.py`, l'écran par
`tests/test_e2e_projets.py::test_l_acces_d_une_ligne_a_la_base_se_regle_sur_sa_ligne` et
`tests/test_e2e_ecran_3a.py`. Les zones s'enchaînent dans l'ordre : chacune part de l'état
laissé par la précédente.

**Ce que la passe ne juge pas** — la primauté du compte sur ses groupes : elle dépend des
groupes de `stagiaire` dans l'annuaire, et `tests/test_acces_base.py` la joue dans les deux
sens.

### Préparer la base — `proprio`
- [ ] Bibliothèque, « Collection Test », album « Lot TIFF QA », « Copie… » en tête de sa fiche : « Copier dans » propose « Projet principal » ; choisir « + le découpage », puis « Copier jusqu'au découpage » : la copie se fait sans demande, le volet s'ouvre sur elle, et « Sur les collections » n'y coche que « Projet principal »
- [ ] Administration › Projets › « Projet principal », « Ce que la base ouvre aux membres » : choisir « ouverte », puis « Appliquer : base ouverte » : le message dit que la base est désormais ouverte

### La ligne de membre — `proprio`, même fiche
- [ ] « Qui y entre » : la ligne de `stagiaire` porte, après la liste du rôle, une seconde liste qui affiche « par défaut (écriture) », plus pâle que le nom ; au survol, « Accès à la base »
- [ ] Ouvrir cette liste : quatre valeurs, « par défaut (écriture) », « lecture », « écriture », « aucun accès », toutes à l'encre ordinaire dans la liste ouverte
- [ ] La ligne de `proprio` dit « propriétaire de la base » en texte, sans seconde liste ; les lignes des groupes `annotateurs` et `etudiants` ont la leur
- [ ] Sous la liste des membres, la note dit « Une ligne « Entrés ici » de la base s'ajoute à ce réglage. »
- [ ] « Ce que la base ouvre aux membres » : « en lecture », puis « Appliquer : base en lecture » : sans recharger, la liste de `stagiaire` affiche « par défaut (lecture) » ; remettre « ouverte » et appliquer : elle redit « par défaut (écriture) »

### Écrire par défaut — `stagiaire`
- [ ] Page Annotation (🖍️), « Collection » : « Projet principal » ; « Album » : « Lot TIFF QA » ; « Planche » : 3. Choisir la case c1 sur la minicarte, onglet « Mode libre », « + Nouvelle étiquette… », taper « regard », Entrée : « regard » se lit posé sur c1

### Fermer l'écriture — `proprio`, puis `stagiaire`
- [ ] `proprio`, fiche du projet : la liste de `stagiaire` passée à « lecture » : elle affiche « lecture » à l'encre ordinaire, et le garde après un rechargement de la page
- [ ] `stagiaire`, la page Annotation rechargée : « Lot TIFF QA » est encore dans la liste, « regard » toujours posé sur c1 ; cliquer une entrée de l'onglet « Mode libre » : rien ne se pose, et le message dit « Vous lisez cet album : rien ne s'y pose. »
- [ ] `proprio`, Bibliothèque, collection « Projet principal », onglet « Qui entre » : sous « Par le projet », `stagiaire` se lit « membre · lecture », avec « lire » et « Régler dans le projet ↗ » ; un membre qui suit le projet se lit « membre · par défaut »
- [ ] « Régler dans le projet ↗ » mène à la fiche de « Projet principal » dans l'Administration

### Rouvrir — `proprio`, puis `stagiaire`
- [ ] `proprio` remet la liste de `stagiaire` à « par défaut (écriture) » : elle redevient pâle
- [ ] `stagiaire` recharge la page : « regard » est toujours posé sur c1 ; choisir la case c2, cocher « regard » sur la case c2 : il s'y pose

### Fermer pendant que la page est ouverte — les deux fenêtres
- [ ] `stagiaire`, SANS recharger : choisir la case c2 ; `proprio` passe sa liste à « lecture » ; `stagiaire` écrit « à revoir » dans la note du Contexte puis quitte le champ (Tab) : un message dit que la note n'est pas enregistrée, et « à revoir » reste dans le champ
- [ ] `stagiaire` recharge la page : la note de c2 est vide, et un clic sur une entrée du « Mode libre » dit « Vous lisez cet album : rien ne s'y pose. »

### Aucun accès — `proprio`, puis `stagiaire`
- [ ] `proprio` passe la liste de `stagiaire` à « aucun accès » : `stagiaire` reste dans « Qui y entre », au rôle « membre » ; dans « Qui entre » de la base (Bibliothèque), il n'est plus sous « Par le projet »
- [ ] `stagiaire`, page Annotation rechargée : la liste « Collection » ne propose plus « Projet principal », et la bande du haut dit toujours « Projet principal »
- [ ] `stagiaire`, Bibliothèque : le rail ne montre plus la collection « Projet principal », « Collection Test » y est toujours, et son « Lot TIFF QA » à elle s'ouvre comme avant
- [ ] `proprio` remet « par défaut (écriture) » ; `stagiaire` recharge la page Annotation : « Projet principal » revient dans « Collection », et sur « Lot TIFF QA », planche 3, « regard » est posé sur c1 et c2

### Pas de réglage dans un bac à sable — `proprio`
- [ ] Ouvrir son bac à sable (« Mon bac à sable » dans la bande, ou le choisir dans la liste « Projet » s'il existe), « Inviter… » sur la ligne rayée, faire entrer `stagiaire` : sa ligne porte son login, « depuis le … » et ✕, sans liste d'accès à la base ; puis revenir à « Projet principal » dans la liste « Projet »

### Les thèmes — `proprio`, fiche du projet
- [ ] La liste de `stagiaire` à « lecture », celle d'`arrivant` à « par défaut (écriture) » : en thème clair, puis en thème sombre (« Aa » dans la bande), « par défaut (écriture) » se lit plus pâle que « lecture », et les deux restent lisibles
