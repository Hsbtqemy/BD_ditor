---
chantier: AUTH-15
statut: à venir
---

# AUTH-15 — fermer l'écriture d'un membre sur la base, sans toucher aux autres

**Point de départ** — 2026-12-09 : la demande de Hugo et la règle lue dans le code. Rien
n'est écrit. La forme se tranche sur une maquette interactive avant toute ligne de code.

## Reste

### Décisions de Hugo

- [ ] **La règle est choisie** — attendu : l'option retenue écrite dans le Contexte. (a) proposée : un niveau d'accès à la base PAR LIGNE de membre du projet (`projet_acces`), « comme le projet », « lecture » ou « écriture », qui remplace pour ce membre la position du projet ; (b) écartée en proposition : une ligne explicite de la base qui l'emporte sur l'accès dérivé, ce qui donnerait aux lignes de la base un autre sens qu'à celles de toute autre collection
- [ ] **Le cas d'une personne membre par deux lignes est tranché** — attendu : écrit dans le Contexte, pour un étudiant membre par son login ET par le groupe `etudiants`, quand la ligne du groupe passe en lecture : (1) la ligne la plus généreuse l'emporte (la règle des accès aujourd'hui), donc il écrit encore ; ou (2) la ligne la plus restrictive l'emporte
- [ ] **La maquette de la ligne de membre est tranchée** — attendu : une maquette interactive de « Qui y entre » dans la fiche d'un projet de l'Administration, et de « Qui entre » de la base (groupe « Par le projet »), sur laquelle Hugo a choisi la forme du réglage et ses mots

### Le serveur

- [ ] **Fermer l'écriture d'un membre lui laisse la lecture de la base, et rien d'autre ne change** — attendu : base ouverte, deux membres A et B ; la ligne de A réglée à « lecture » ; A reçoit 404 en écriture sur un album de la base et le lit, B écrit encore ; remise à « comme le projet », A écrit de nouveau. Joué sous les deux identités, sur la route d'écriture d'une région
- [ ] **Le réglage d'une ligne de GROUPE vaut pour tous ses membres** — attendu : le groupe `etudiants` membre du projet, sa ligne à « lecture » ; un compte qui porte ce groupe dans `Remote-Groups` lit la base sans y écrire ; un compte hors du groupe n'est pas touché
- [ ] **Le réglage se lit et se règle là où l'on règle le projet** — attendu : `GET /api/projets/{id}/membres` rend le niveau de chaque ligne à qui gère le projet, `PUT …/membres` le pose, journalisé comme un accès (`lien` sous `projet_acces`), non annulable ; 403 nommé à qui ne gère pas le projet
- [ ] **La migration v41 pose la colonne sans rien ouvrir ni fermer** — attendu : chargée depuis la vraie base v40 (`tools/fabriquer_base_de_version.py`, le dernier état v40 de `main`), chaque ligne existante vaut « comme le projet », et la portée de chaque compte de la base est la même avant et après
- [ ] **« Qui entre » de la base dit le niveau propre à un membre** — attendu : `autorisation.acces_derives` rend pour A une ligne `lecture` « par le projet », et `GET /api/collections/{id}/acces-du-projet` la rend telle

### L'écran

- [ ] **Hugo ferme puis rouvre l'écriture d'un compte de test sur la recette** — attendu : dans l'Administration, fiche du projet, « Qui y entre », la ligne d'un compte membre passée à « lecture » ; ce compte, dans une autre fenêtre, ouvre une planche de la base dans la page Annotation et la voit éteinte comme une grille qu'on ne fait que lire ; la ligne remise à « comme le projet » et la page actualisée, il pose un relevé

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

La proposition (a) loge l'exception là d'où vient l'accès : la ligne de membre du projet.
Elle garde à « Qui entre » une seule règle sur toutes les collections, et un groupe membre
(une promotion) se ferme d'un geste. Elle touche `autorisation.py` (`bases_des_projets` doit
lire, pour chaque projet, le niveau des lignes par lesquelles le compte en est : son login
et ses groupes), `projet_acces` (une colonne, migration v41) et le module montable
`static/lib/membres-projet.js`, qui a deux hôtes : la fiche du projet et le dialogue
« Inviter… » du bac à sable (mode `bacASable`), où le réglage n'est probablement pas à
offrir — à confirmer avec la maquette.

Hors du chantier : la case « exporter », qui se règle déjà ligne par ligne dans « Entrés
ici » ; le responsable, propriétaire de la base quel que soit le réglage.
