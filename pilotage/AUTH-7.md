---
chantier: AUTH-7
statut: interrompu
---

# AUTH-7 — administrer les comptes sans console

**Arrêté sur** — 2026-10-10, `68edccd` : **les deux tests de `208e781` ne tombent plus dans l'image.** Ils lisent `deploy/authelia/configuration.yml`, que le `.dockerignore` exclut depuis le 2026-09-05 ; verts sur le poste, ils sont tombés en `FileNotFoundError` dans la suite que `deployer.sh` joue dans l'image, le jour de la fusion `dev` → `main`, et ont fait refuser le déploiement avant toute migration. Ils se sautent désormais là où `deploy/` n'est pas copié, et là seulement — le skip se décide sur le compose, pour qu'un `configuration.yml` manquant sur un poste reste une erreur. Conséquence écrite : la procédure de repli n'est rejouée que sur le poste de développement, PAS dans l'image ni sur le serveur, contrairement à ce que disait le message de skip.

Avant lui, `208e781` (2026-09-16) : **la procédure de repli de l'annuaire visait des
NUMÉROS de ligne, et `bcd2e11` les avait décalés.** Le bloc `elevated_session` ajouté plus haut
dans `configuration.yml` a déplacé `file:` et `ldap:` de dix-huit lignes : sur la production,
après la fusion, la commande documentée aurait édité d'autres lignes le jour de la panne. Elle
vise désormais des repères, et un test rejoue les commandes de la page. Section datée
ci-dessous.

**État antérieur** — 2026-09-14, `bcd2e11` : **le code qui enrôle un second facteur avait cinq
minutes, et personne ne l'avait décidé.** `identity_validation.elevated_session` n'était pas
déclaré, donc il vivait sur le défaut compilé ; il est aligné sur les quinze minutes que ce
même fichier donne déjà au lien de réinitialisation, pour la raison qui y est écrite — les
deux passent par le MÊME notifier, mesuré en enrôlant un appareil de bout en bout et non
déduit. Ce qui a emporté la décision est que l'asymétrie était INVERSÉE : le lien pose un
nouveau mot de passe et suffit seul à prendre un compte, quand le code ne sert qu'à
quelqu'un déjà authentifié. **Déployé en RECETTE seulement** — la pile locale a reçu le
fichier et sert quinze minutes depuis le 2026-09-14, vérifié dans le conteneur ; la
production tourne encore sur cinq, non par défaut d'accès au serveur — ce motif, d'abord
écrit ici, était FAUX — mais parce que ce commit vit sur `dev` et que la veille ne déploie
que depuis `main` (`INFRA-10`, qui dit ce que la fusion déclenchera).

**État antérieur** — 2026-09-11, `c7efda6` : **quatre textes affirmaient encore que les comptes
et les groupes vivent dans `users_database.yml`** — le commentaire du schéma de
`database.py`, le § 6 de `modele-et-droits.md`, `deploiement-docker.md` et
`exploitation.md`. Ils disent désormais l'annuaire, le fichier restant le repli. La
recherche a porté sur tout le dépôt : 18 fichiers citent ce fichier, dont 14 légitimement.
Plus tôt le même jour, `fd7be0f` : **le contrôle du fichier des comptes dit enfin si ce
fichier sert** — sa sortie commence par REPLI. Le reste de la fiche attend des gestes sur
l'instance ou une décision de l'équipe, et une case neuve sur l'installation.

Plus tôt, 2026-09-07, `1d3d01c` : **la vue des comptes est livrée, et le repli a
enfin une procédure.** Trois des quatre cases « voir » sont fermées — `GET /api/comptes`
rend un VERDICT groupé plutôt que des chiffres, et signale le retour d'un login connu. La
quatrième ne l'est pas et ne le sera pas ainsi : « aucun accès » reste indistinguable de
« des accès par un GROUPE », parce que l'application ne connaît que les groupes de la
personne qui frappe (AUTH-1). La vue le DÉCLARE, ce qui est honnête et ne répond pas.

Deux instruments ont approuvé en regardant ailleurs, le même jour, à deux tailles
différentes. Un `elif` faisait dire « laisse des actes » à un compte qui laissait AUSSI des
accès — exact, et tronqué là précisément où quelqu'un décide. Et `test_a11y_administration_collections`
auditait déjà cette modale, mais SANS proxy : `utilisateur` y est vide, si bien qu'axe
approuvait le message « aucun compte » et n'avait jamais vu le tableau. C'est le piège
qu'`UX-10` décrit pour les listes de surfaces, rencontré une taille en dessous — l'instrument
regarde le bon écran et n'y voit pas le bon état.

Le retour arrière, lui, reste NON éprouvé, mais il cesse d'être une intention : la manœuvre
est écrite dans `pilotage/qa/repli-annuaire.md`. L'écrire a déplacé la question — la
mécanique se vérifie en dix secondes, la clé du fichier de repli ne se vérifie pas du tout.

**Plus tôt le même jour : LA BASCULE EST FAITE.** L'authentification de l'instance
passe par LLDAP. `chercheur` entre avec son mot de passe d'annuaire et son TOTP **déjà
enrôlé**, sans réinscription — l'hypothèse centrale de cette fiche, écrite depuis deux jours
et jamais éprouvée sur ce chemin, est confirmée. `bd-admins` traverse jusqu'à
`Remote-Groups` : l'administration fonctionne comme avant.

**Ce que la journée a appris sur la méthode, et qui vaut plus que le résultat.** Deux
vérifications ont chacune évité une panne, et aucune des deux n'était une formalité.

`validate-config` dans un conteneur JETABLE a refusé la configuration : « ldap: option
'password' is required ». Le bloc lit ses valeurs par gabarit, et Authelia résout `env` dans
SON conteneur — or `LLDAP_BASE_DN` et `LLDAP_AUTHELIA_PASS` étaient passées à `lldap` et pas
à lui. Un `restart` aurait coupé le portail pour tout le monde, et le message envoie chercher
un mot de passe manquant dans `.env`, où il se trouve pourtant. **C'était la deuxième fois
que cette erreur exacte se produisait** — le 2026-09-05, `ANNUAIRE_DOMAINE` était passé à
Caddy et pas à Authelia. Une garde mécanique est possible : croiser les `{{ env "…" }}` de
`configuration.yml` avec l'environnement du service `authelia`. Elle aurait attrapé les deux.

Et l'ordre « prouver la chaîne AVANT le proxy » a payé : le `curl` interne à 302 a fermé la
moitié de l'espace de recherche avant qu'un défaut n'apparaisse. Au passage, le premier essai
rendait 400 et j'ai failli chercher un défaut dans le bloc annuaire — la comparaison avec
`bd.edito-revue.fr`, dont on SAIT qu'il fonctionne, a rendu 400 aussi. Comparer à un cas
connu bon a coûté une commande et évité une chasse.

Plus tôt, le 2026-09-06, `e3e572b` : **le seul des quatre orphelins réparable sans
console est réparé, et il l'est avant la vue qui devait le lire.** Un login repris laisse
désormais une trace datée au journal A3. La raison de ne pas attendre est que cette trace
ne se RECONSTRUIT pas : l'ancienne valeur est perdue à l'instant de l'écrasement, et le
login ne portera pas l'année — donc la réutilisation est le régime, pas l'exception.

Et la poser a découvert autre chose, hors périmètre de cette fiche : la charge d'un
événement partait au dépôt mot pour mot, à côté d'une colonne `agent` soigneusement
pseudonymisée. Trois fuites vivantes, réparées dans le commit d'avant (`3114f4a`). Écrire
un nom dans le journal n'était pas anodin, et c'est en cherchant si ça l'était qu'on l'a vu.

Plus tôt le même jour, `e193ae4` : **le chiffrage est fait et il recommande LLDAP** —
le volume ne suffit pas à basculer, le critère de délégation ne mord pas (cercle restreint),
et se tromper vers LLDAP ne coûte qu'un import documenté quand se tromper vers Authentik
coûte le remplacement du seul point d'entrée. **Mais des gens attendent déjà** : rien ne se
migre avant de les débloquer à la main. Le seul déclencheur qui retournerait la réponse est
la délégation large, pas le volume.

Plus tôt le même jour : **la vérification la moins chère n'annule rien, elle ferme
l'attente. Et la suivante a retourné le problème.** La demande voulait les deux gestes
actifs, supprimer et désactiver, la désactivation étant vue comme un pis-aller. C'est
l'inverse : dans cette architecture, désactiver est complet et réversible depuis un
panneau, tandis que **supprimer laisse quatre orphelins** dont un ne
se nettoie qu'en console — et dont le quatrième ment dans la vue qui devait rassurer. La
suppression n'est donc offrable qu'à une condition, et cette condition a changé de nature
le jour même. Ce n'est pas la FORME du login, écartée par
l'équipe comme une friction à chaque arrivée : c'est ce que le compte a **laissé**. Rien au
journal ni dans `collection_acces` : on supprime. Quelque chose : on archive. La règle est
validée et son critère mesuré — deux requêtes, et **naviguer ou lire ne laisse rien**.
L'équipe a choisi de garder la suppression comme geste courant du panneau, la vue servant
de garde-fou : la vigilance redevient donc la garantie, en connaissance de cause, et toute
la charge passe sur la vue des comptes — qui doit rendre un VERDICT et signaler le retour
d'un login connu.

Le même jour, plus tôt : **aucune version d'Authelia n'administre les comptes**, et la
plus récente non plus — sur sa feuille de route, « User Management » n'est pas commencé et
ne porte aucune version cible. Attendre n'est donc pas une option ; il reste à choisir
entre l'annuaire et le fichier. Un constat collatéral est parti dans `INFRA-9` : cette
instance tourne sur une mineure qui ne reçoit plus de correctifs de bogue.

**La demande, en propres termes** — 2026-09-06 : *« pouvoir gérer la création
de compte sans passer par la console, surtout au lancement du produit. Et avoir une vue sur
tous les comptes actifs, pouvoir révoquer des droits ou supprimer directement un
utilisateur. »*

**Le critère d'acceptation, précisé le même jour** : *« tant qu'on peut avoir un panneau de
contrôle, où on peut activer, désactiver, créer, attribuer, potentiellement dans DEUX
ESPACES SÉPARÉS, ça me va. Tant qu'on évite la console. »*

Cela tranche une question que la fiche portait sans le dire : **il n'y a pas à unifier les
deux moitiés.** Attribuer un accès à une collection reste dans BDéditeur (panneau
👥 Collections, existant) ; créer, activer et désactiver un compte vit ailleurs. Deux
écrans, un seul critère — zéro console pour les gestes courants.

Conséquence sur la section « ce que BDéditeur pourrait apporter » plus bas, **révisée le
2026-09-06** : la vue de l'usage (`premiere_vue`/`derniere_vue`) n'est toujours pas la
demande, et elle ne conditionne toujours aucun choix d'annuaire — le cadrage de l'équipe le
confirme même : *l'annuaire sert à FAIRE, pas à SAVOIR*. Mais elle a cessé d'être un
bonus. Depuis que la suppression reste un geste courant du panneau, **c'est elle qui la
rend sûre**, et les deux exigences qui l'accompagnent ne sont plus facultatives.

Aujourd'hui, créer un compte c'est : éditer `users_database.yml` en SSH, générer un hash
avec la CLI d'Authelia, contrôler le YAML, redémarrer le conteneur. Quatre gestes, sur le
serveur, dont un qui peut fermer l'instance à tout le monde s'il rate.

## Ce que la demande recouvre, et qui ne vit pas au même endroit

**Elle traverse deux systèmes**, et la moitié existe déjà. Le confondre ferait construire
deux fois ce qui est là.

| Geste demandé | Qui en est propriétaire | État |
|---|---|---|
| Créer un compte, mot de passe, second facteur | **Authelia** (`users_database.yml`) | SSH obligatoire |
| Voir les comptes existants | Authelia — et l'usage réel, `utilisateur` | aucun écran |
| Révoquer l'accès à une COLLECTION | **BDéditeur** (`collection_acces`) | panneau 👥 Collections, existe |
| Retirer quelqu'un d'un GROUPE | **Authelia** | SSH obligatoire |
| Supprimer un utilisateur | Authelia, **et des traces côté BDéditeur** | voir le piège ci-dessous |

« Révoquer des droits » désigne donc deux choses distinctes : l'accès à une collection se
retire déjà à l'écran ; l'appartenance à un groupe, non.

## Le piège que ni Authelia ni un annuaire ne verraient

**Supprimer un compte dans le système d'authentification laisse BDéditeur dans un état
qu'il s'interdit à lui-même.**

`collection_acces` référence un `principal` — un login ou un nom de groupe — et jamais une
appartenance ; c'est l'invariant d'AUTH-1, et il est délibéré. Conséquence : rien ne relie
la suppression d'un compte aux lignes qui le citent. Or `routes/collections.py` refuse par
un **409** qu'une collection se retrouve sans propriétaire, et cette garde ne s'exécute que
sur les opérations de l'application. Une suppression faite ailleurs — dans un annuaire, ou
à la main dans le YAML — passe à côté et produit exactement l'état interdit.

S'y ajoutent le journal de provenance (A3), qui cite l'agent et doit lui **survivre** — le
supprimer effacerait des chaînes de révision —, et la ligne `utilisateur`, simple miroir
d'affichage, qui deviendrait orpheline.

C'est le vrai contenu de ce chantier. L'écran est la partie facile.

## Le modèle proposé — 2026-09-06 : l'enseignant possède, l'étudiant passe

Posé par l'équipe, et il simplifie beaucoup : **le propriétaire d'une collection est
toujours l'ENSEIGNANT** — un compte stable —, tandis que les comptes ÉTUDIANTS tournent au
rythme des cours. Et pour ceux-là, non pas suppression mais **désactivation et archivage**.

Ce modèle est déjà servi par ce qui existe, sur les deux moitiés :

- **La désactivation est native.** Le backend fichier d'Authelia porte `disabled: false`
  par compte. Un compte désactivé ne se connecte plus, mais son login reste un principal
  valide : `collection_acces` garde son sens, le journal A3 continue d'attribuer, et rien
  ne devient orphelin. C'est exactement l'archivage demandé, sans rien construire.
- **Retirer l'accès d'un étudiant à la fin d'un cours ne détruit rien** — c'est un geste du
  panneau 👥 Collections, et `test_retirer_un_acces_ne_detruit_aucune_donnee` le prouve :
  l'album reste, le journal continue de le lui attribuer.
- **Le fantôme devient rare**, puisque le propriétaire est stable. Il ne disparaît pas
  pour autant : un enseignant part aussi, à l'échelle de quelques années, et la mesure
  ci-dessus reste le chemin de sortie.

**Deux limites, à connaître avant de choisir l'annuaire.**

BDéditeur **ne peut pas savoir qu'un compte est désactivé.** Il ne voit que des en-têtes,
et un compte désactivé cesse simplement d'apparaître. `utilisateur.derniere_vue` dira « ne
s'est pas connecté depuis six mois », jamais « archivé ». Les deux vues sont
complémentaires et aucune ne remplace l'autre : l'annuaire sait qui EXISTE, l'application
sait qui est VENU.

Et la désactivation est une propriété du backend, pas d'Authelia. Le fichier l'a ;
**rien ne garantit qu'un annuaire donné l'ait**, et la « supprimer » y remplacerait la
« désactiver ». C'est devenu un critère de choix, pas un détail d'implémentation.

## Trois chemins, et ce que chacun coûte

**1. Garder le fichier, documenter les gestes.** L'état actuel : `docs/exploitation.md`
porte la procédure, contrôle YAML compris. Coût nul, mais chaque arrivée passe par vous et
par un terminal — c'est précisément ce que la demande refuse.

**2. Un annuaire LDAP avec interface web** (LLDAP est le candidat pour une petite équipe).
Authelia passe du backend `file` au backend `ldap` ; la création de compte, les mots de
passe et les groupes se gèrent à l'écran. **BDéditeur n'y touche pas d'une ligne** :
l'application ne connaît que les en-têtes du proxy, et `collection_acces` stocke des NOMS
de groupes — un groupe LDAP `stagiaires` remplace le groupe fichier `stagiaires` sans que
rien ne s'en aperçoive. L'isolement d'AUTH-1 paie exactement ici. Coût : un service de plus
à faire tourner, sauvegarder et tenir à jour, et les comptes existants à recréer.

**Corrigé le 2026-09-06 — LLDAP ne sait pas désactiver**, et ce chemin s'écrivait comme si
c'était acquis. L'issue lldap#750 le demande depuis le 2 décembre 2023, *help wanted*,
toujours ouverte, sans PR. Le chemin tient quand même, mais pour une raison qu'il faut
écrire : **la désactivation n'a pas à venir de l'annuaire.** Elle vient d'`access_control`,
par une règle `deny` en tête sur un groupe `archives` — et ce qu'on demande alors à LLDAP,
c'est de gérer une APPARTENANCE de groupe, ce qu'il fait nativement et bien. Ne pas confier
à l'annuaire ce que le proxy tranche déjà est d'ailleurs cohérent avec AUTH-1 : l'annuaire
dit QUI, Authelia dit s'il entre.

**3. Un outil d'administration écrit ici.** À écarter, sauf raison forte : il faudrait
manipuler des hashs de mots de passe, orchestrer un redémarrage d'Authelia, et surtout ce
serait un outil DISTINCT de BDéditeur — l'application n'authentifie personne (AUTH-1), et
lui confier la base d'authentification effondrerait le raisonnement de sécurité entier.
Écrire un gestionnaire de comptes est un métier ; LLDAP le fait déjà.

## Reste

### Trancher (la décision appartient à l'équipe)
- [x] Le rythme d'arrivée est cadré — **2026-09-06, par l'équipe** : le projet est aujourd'hui porté par un projet unique, mais il va s'ouvrir à d'autres personnes, avec des activités liées à certains COURS, donc des corpus très spécifiques et des groupes qui changent. Ce n'est plus « deux comptes stables ». Le motif redouté est nommé : *« on pourrait trop rapidement devoir gérer un SAV à l'aveugle »* — administrer sans voir. Cela déplace la balance vers le chemin 2, sans le trancher : c'est la case suivante
- [ ] **L'annuaire retenu sait DÉSACTIVER un compte sans le supprimer** — mesuré pour les trois candidats le 2026-09-06. **LLDAP : non**, issue #750 ouverte depuis le 2 décembre 2023, *help wanted*, sans PR. **Kanidm : oui, mais son admin passe par la CLI** — sa web UI vise le libre-service et ses panneaux d'admin ont été retirés, donc hors critère. **Authentik : oui**, et il REMPLACE Authelia. La case reste ouverte parce que la conception a bougé : la désactivation vient désormais d'une règle `deny`, pas de l'annuaire — ce qui rend la réponse de LLDAP non disqualifiante
- [x] **Le login ne portera PAS l'année** — tranché le 2026-09-06 par l'équipe : *« pas les années, ça me paraît beaucoup trop éloigné des préoccupations de facilitation. Tant qu'on peut créer des comptes, on n'a pas à être gêné par ça. »* Un login qu'on n'ose pas dicter coûte à chaque arrivée, pour un risque rare : faire payer le cas courant pour le cas rare est le mauvais échange. La non-réutilisation ne peut donc plus reposer sur la forme du login, et se déplace — case suivante
- [x] **Une reprise de login laisse une trace datée** — 2026-09-06, `e3e572b`. **Le titre de cette case disait l'inverse du défaut**, et le corriger a changé la réparation : `premiere_vue` survit très bien, c'est justement le problème — elle date le nouvel arrivant de l'arrivée de son PRÉDÉCESSEUR. La colonne n'a rien de faux (elle dit la première fois que ce LOGIN a été vu) ; c'est ce qu'on en déduirait qui le serait. Des deux attendus écrits, le premier était impossible — BDéditeur n'apprend jamais qu'un annuaire a supprimé un compte, l'app n'authentifiant personne (AUTH-1). Reste le second, et il est fait : `nom` ou `email` qui change sous un login connu produit un événement A3 portant les DEUX valeurs. La règle refuse de compter une valeur qui apparaît ou disparaît — variation d'en-tête, pas succession —, sans quoi la trace battrait à chaque alternance dans une table append-only. Elle constate un changement d'ATTRIBUTS, jamais de personne : quelqu'un qui se marie déclenche la même chose. La vue interprétera
- [x] **Et l'enjeu dépassait l'administration** — le journal A3 attribue les actes au LOGIN. Deux personnes l'ayant porté, l'export les fond en un seul `annotateur-N` et la chaîne de révision devient fausse, ce que la doctrine d'AUTH-1 refuse explicitement. L'événement étant DATÉ, la coupe reste reconstructible : on ne l'applique pas, on cesse de la perdre. Ce n'était pas dans la fiche — la case ne parlait que de la vue des comptes
- [x] **La règle est validée, et son critère est MESURÉ** — 2026-09-06. Ce qui décide, c'est ce que le compte a LAISSÉ, et « laisser » se réduit à deux requêtes : `SELECT COUNT(*) FROM evenement WHERE agent = ? AND agent_type = 'humain'` et `SELECT COUNT(*) FROM collection_acces WHERE genre = 'utilisateur' AND principal = ?`. Zéro aux deux → la suppression n'orpheline rien. Autre chose → on archive. **Aucune session humaine n'ouvre d'activité** — `ouvrir_activite` n'est appelé que par `passe_ml` et le réindex NLP, deux agents machine —, donc naviguer, chercher et lire ne laissent RIEN : seules les 18 routes d'écriture journalisent. La règle est ainsi plus étroite qu'annoncée, et c'est ce qui la rend praticable
- [x] **La suppression reste un geste courant du panneau, à côté de créer et archiver** — tranché le 2026-09-06 par l'équipe, la vue servant de garde-fou consulté avant. **La contrepartie est acceptée en connaissance de cause** : la vigilance redevient la garantie, alors que la fiche cherchait à s'en passer. Elle se paie donc sur la VUE, qui n'est plus un tableau à interpréter mais l'unique chose qui empêche une suppression fautive — voir les deux cases de la zone suivante, qui étaient des conforts et deviennent des exigences
- [x] **Le rythme d'arrivée est chiffré** — 2026-09-06, par l'équipe : *« un outil censé durer minimum 5 ans, le temps du financement du projet. Avec des personnes nouvelles qui s'y agrègent chaque année, voire chaque semestre, allant de 0, voire 1 ou 2, jusqu'à potentiellement 30, à chaque fois. »* Au pire — deux intakes par an de 30, cinq ans — 300 comptes, soit ~20 h de saisie ÉTALÉES, 4 h par an. La douleur n'est pas le total mais le PIC : trente personnes dans la semaine où l'on a le moins de temps
- [x] **Qui crée les comptes est tranché** — 2026-09-06 : *« vous et un ou deux collègues »*. **Le critère qui pouvait décider seul ne mord donc pas** : il n'y a personne à qui déléguer un pouvoir qu'il faudrait borner, et l'invitation bornée d'Authentik n'a pas d'usage ici. C'est ce qui fait pencher, plus que le volume
- [x] **L'échéance est connue, et elle commande l'ordre** — 2026-09-06 : *« des gens attendent déjà »*. On ne migre donc RIEN maintenant : les comptes se créent à la main avec la procédure du runbook, et le chantier se planifie ensuite, à froid, sur une instance qui tourne. INFRA-9 passe avant, comme prévu
- [x] **Le chemin est choisi : LLDAP (chemin 2), et la raison n'est pas celle qu'on croyait** — 2026-09-06, par l'équipe : *« le problème est d'aller trafiquer un yml sur un serveur qui n'est pas accessible à tout le monde. Tant qu'on a une interface web disponible et que remplir un formulaire est juste entrer quelques infos et rattacher quelque part, aucun problème. »* Ce n'est donc PAS le temps gagné — cet argument reste faible, et la saisie demeure : trente personnes restent trente formulaires. C'est que **le geste cesse d'exiger un shell sur le VPS**. Aujourd'hui, déléguer la création d'un compte revient à déléguer un accès serveur ; demain, une adresse et un mot de passe suffisent. Un pouvoir cesse d'être surdimensionné
- [x] **L'interface de LLDAP est derrière Authelia et réservée à `bd-admins`** — écrit le 2026-09-06 sur la branche `auth-7-lldap`. Le service ne publie AUCUN port ; Caddy sert son interface sur un sous-domaine dédié, derrière le même `forward_auth` que l'application, et `access_control` y exige `group:bd-admins` en `two_factor`. `default_policy: 'deny'` fait le reste : sans cette règle, le domaine serait refusé à tout le monde — c'est la bonne façon d'ajouter une surface
- [x] **Le compte de service `authelia` est dans `lldap_password_manager`** — fait le 2026-09-07, et VÉRIFIÉ en LDAP plutôt que sur l'écran qui l'a créé : `ldapsearch` renvoie `memberof: cn=lldap_password_manager`. Ni `strict_readonly` (réinitialiser un mot de passe ÉCRIT), ni `lldap_admin` (un service n'a pas à créer de comptes). Sans le bon groupe, la lecture aurait parfaitement marché et seule la réinitialisation aurait échoué — des semaines plus tard, le jour où quelqu'un en a besoin
- [ ] **Le recours des administrateurs est éprouvé AVANT d'en avoir besoin.** LLDAP interdit à un `password_manager` de changer le mot de passe d'un `lldap_admin` — protection anti-élévation, et conséquence directe : **« Mot de passe oublié ? » ne fonctionnera pas pour vos propres comptes.** Attendu : on sait, avant de se verrouiller dehors, qu'on rentre par l'interface de LLDAP, et en dernier ressort par `LLDAP_LDAP_USER_PASS` dans `.env`. Cette variable est donc à conserver HORS de la machine
- [x] **Le retour arrière EXISTE, éprouvé de bout en bout le 2026-09-10** — passe `pilotage/qa/repli-annuaire.md`, dans les deux sens, sur l'instance en service. La clé a été vérifiée AVANT toute coupure (`crypto hash validate`, condensé passé par une variable, mot de passe à l'invite) ; le fichier a authentifié `chercheur` jusqu'à l'Atelier ; **l'appareil TOTP déjà enrôlé a satisfait le second facteur dans ce sens aussi**, ce qui n'était jusque-là qu'une déduction ; `acces.admin` est resté `true`, donc `bd-admins` traverse depuis les lignes `groups:` du fichier ; et le retour est prouvé par un compte qui n'existe QUE dans l'annuaire. **Coupure : moins d'une seconde de service** — deux minutes de bout en bout, le reste étant un humain qui tape un code. Un repli qu'on n'a pas déclenché n'est pas un repli : celui-ci l'a été
- [ ] **Le repli PERD DÉJÀ des gens, et ça empire tout seul** — mesuré le 2026-09-10, trois jours après que la passe eut prévu la dégradation. `users_database.yml` porte DEUX logins, `chercheur` et `stagiaire` ; l'annuaire en porte davantage — au moins `essai-sansgroupe` et les stagiaires admis en écriture. Basculer sur le repli authentifierait donc correctement une population plus petite, **ce qui ressemble à un succès** et ne se signale nulle part. Attendu, à trancher : ou bien toute création dans l'annuaire s'accompagne d'une écriture dans le fichier, ou bien le repli est déclaré PARTIEL par écrit — « il ouvre à l'administrateur, pas à l'équipe ». La troisième réponse, le laisser croire complet, est la seule à exclure
- [ ] **État antérieur de cette case — 2026-09-07.** Inverser les deux commentaires est écrit, en place et lisible dans le fichier, mais personne ne l'a exécuté. C'est exactement la réserve que cette fiche oppose ailleurs : *un repli qu'on n'a pas déclenché n'est pas un repli*. La leçon du notifier SMTP, qu'on n'a su bon qu'en le vidant pour de bon. À faire à froid, pas le jour où il faudra. **La manœuvre est écrite le 2026-09-07** — `pilotage/qa/repli-annuaire.md`, une passe rejouable — et l'écrire a déplacé la question : la mécanique se vérifie en dix secondes par `validate-config`, tandis que rien ne dit que quelqu'un connaisse encore les mots de passe dont `users_database.yml` porte les condensés. Un fichier gardé par prudence dont personne n'a la clé n'est pas un recours
- [ ] **La vue des comptes rend son verdict AVANT que la suppression soit déléguée** — conséquence directe du choix du 2026-09-06. Créer exige `lldap_admin`, qui inclut SUPPRIMER : il n'existe aucun rôle « peut inscrire, ne peut pas détruire » (les deux autres niveaux, `password_manager` et `strict_readonly`, sont faits pour des SERVICES). Donc la règle « ce que le compte a laissé » s'appliquera à des gens qui n'étaient pas dans la conversation où elle s'est décidée. C'est ce qui rend « verdict, pas des chiffres » non cosmétique
- [ ] **Exiger le second facteur pour s'élever, ou garder le secours par le notifier** — mesuré le 2026-09-15 en recette, section datée « Un second facteur perdu se remplace sans console ». Un administrateur qui a perdu son téléphone remplace son appareil depuis « Gérer les appareils » avec son mot de passe et un code envoyé par le notifier, sans console ; la même porte s'ouvre donc à qui tient son mot de passe ET sa boîte aux lettres. `elevated_session.require_second_factor`, que la version servie connaît et que la configuration ne déclare pas, fermerait cette porte avec le recours. Attendu : une décision écrite avec son coût — garder le secours, et écrire que le second facteur d'un administrateur vaut, pour ce geste, l'accès à sa boîte ; ou l'exiger, et écrire que la perte d'un téléphone se répare en console, et par qui

### Le temps 2, fait le 2026-09-07
- [x] **L'arbitrage du second facteur SURVIT au changement de backend** — vérifié après la bascule, sur les deux versants : `chercheur` (`bd-admins`) se voit exiger son TOTP et l'appareil DÉJÀ enrôlé est accepté ; `stagiaire` entre au mot de passe seul, et le journal ne porte aucune ligne « requires 2FA » pour lui. La politique d'accès ne dépend donc pas de la source des comptes, seulement des GROUPES qu'elle reçoit — ce qui n'allait pas de soi, puisque ces groupes viennent désormais de `memberof` et non d'une liste écrite à la main
- [x] **Le parcours d'arrivée est éprouvé sur le compte prévu pour ça** — `stagiaire` a posé son mot de passe par « Mot de passe oublié ? ». Cela établit trois choses d'un coup : le notifier remet réellement, le compte de service ÉCRIT dans LDAP (d'où `lldap_password_manager` et pas `strict_readonly`), et un arrivant peut se doter d'un mot de passe sans qu'un administrateur ne le lui transmette. Éprouvé sur un compte dont l'échec ne coûtait rien, avant qu'une vraie arrivée n'en dépende
- [x] **Un détour instructif, noté pour ne pas le rejouer** : le portail a réclamé un second facteur à ce qui semblait être `stagiaire`. La ligne de journal ne NOMME pas le compte — seulement la cible et « requires 2FA » —, donc elle ne permettait pas de conclure. Une observation propre en navigation privée a montré que `stagiaire` entre bien au mot de passe seul : la ligne était celle de `chercheur`. **L'hypothèse spontanée était fausse dans les deux sens** : « `stagiaire` a encore un appareil enrôlé » n'aurait de toute façon rien expliqué, posséder un appareil n'ayant jamais fait EXIGER le second facteur — c'est la politique qui décide, pas l'inventaire des appareils

### Le temps 1, engagé le 2026-09-07
- [x] **LLDAP tourne sur l'instance** — base créée et migrée jusqu'au schéma 11, les trois groupes techniques posés (`lldap_admin`, `lldap_password_manager`, `lldap_strict_readonly`), le compte `admin` créé avec le mot de passe fourni, LDAP sur 3890 et l'interface sur 17170. Aucun port publié : il n'est joignable que par Caddy
- [x] **La chaîne interne est prouvée AVANT de toucher au proxy de l'hôte** — `curl` avec `Host` + `X-Forwarded-Proto: https` sur `127.0.0.1:8080` rend **302**. Cela établit trois choses d'un coup : Caddy a lu le bloc annuaire, `forward_auth` répond, la route vers LLDAP existe. Tout défaut suivant est donc dans nginx, et nulle part ailleurs — c'est le seul moment où « le service ne tourne pas » et « le proxy ne route pas » se distinguent sans effort
- [x] **La restriction à `bd-admins` est prouvée SUR LES DEUX VERSANTS** — 2026-09-07, par l'interface réelle : `stagiaire` reçoit un **403**, `chercheur` entre et atteint la page de connexion de LLDAP. Un seul des deux n'aurait rien montré — un refus universel et une règle juste se ressemblent d'un côté, une ouverture universelle et une règle juste se ressemblent de l'autre. C'est la méthode d'`INFRA-8`, et elle a resservi
- [x] **L'annuaire demande une SECONDE authentification, et c'est une propriété, pas une friction** — Authelia garde la porte, LLDAP garde son contenu. Un accès Authelia accordé par erreur ne donne donc pas les clés de l'annuaire. Le coût est réel et assumé : un administrateur s'authentifie deux fois
- [x] **Le proxy de l'hôte sert l'annuaire** — 2026-09-07. Pas de bloc séparé : `annuaire` a été AJOUTÉ aux `server_name` du bloc qui sert déjà `bd` et `auth`, et le certificat étendu par `certbot --expand` (un ajout, aucun retrait — la ligne à lire avant de confirmer). Le partage n'est pas de la paresse : les `proxy_set_header` sont hérités PAR CONSTRUCTION, dont `X-Forwarded-Proto $scheme` — celui-là même dont l'absence avait rendu 400 au test interne. Un bloc séparé aurait été une occasion de l'oublier, et l'oubli ne ressemble pas à une erreur de nginx
- [x] **L'étiquette est `lldap/lldap:v0.6.3-alpine`, version EXACTE** — 2026-09-10, relevée sur l'instance avant d'être écrite (`org.opencontainers.image.version`, image `sha256:2a8454b6…`). C'est la leçon d'INFRA-9 appliquée au service voisin, **et le défaut était PIRE ici** : `authelia:4.38` était une mineure flottante, qui suivait fidèlement une branche ayant cessé de bouger ; `stable` n'est pas une version du tout, c'est un LABEL mobile que rien ne borne — pas même un majeur. L'annuaire pouvait changer de modèle de données au premier `pull`, sur le service qui authentifie tout le monde depuis le 2026-09-07. **`-alpine` est délibéré** : c'est la variante qui TOURNAIT, et épingler `v0.6.3` tout court aurait changé l'image de base en silence sous couvert de figer l'existant — une épingle reproduit l'état, elle ne le corrige pas. Coût assumé, identique à Authelia : plus rien n'arrive tout seul, monter devient un GESTE, et la contrepartie est écrite dans le compose — le schéma d'LLDAP a déjà migré jusqu'à 11, donc une montée se prépare comme celle du 2026-09-06

### Ce que la reprise du 2026-09-07 a vérifié, et ce qu'elle a trouvé
- [x] **La branche `auth-7-lldap` survit à la dérive** — rebasée sur `dev` (17 commits de retard), **zéro conflit**, et elle a bien absorbé le relèvement de session d'hier (`expiration: 12 hours`, `inactivity: 1 hour`). L'étiquette `authelia/authelia:4.39.22` est intacte
- [x] **Le bloc `ldap:` est encore valide en 4.39, et c'est le point qui pourrissait** — il avait été écrit AVANT la montée. Vérifié contre la documentation de la version servie : `address`, `implementation`, `base_dn`, `user`, `password` sont toutes des clés courantes, et `implementation: 'lldap'` est une valeur acceptée (aux côtés de `custom`, `activedirectory`, `rfc2307bis`, `freeipa`, `glauth`). Une préparation à sec écrite avant un changement de version est exactement ce qui échoue au pire moment ; celle-ci tient
- [x] **`verifier_comptes.py` (INFRA-11) approuvera un fichier qui ne gouverne plus rien** — trouvé en rapprochant les deux chantiers, le 2026-09-07. Après la bascule, `users_database.yml` cesse d'être la source, mais il RESTE SUR LE DISQUE comme recours (c'est écrit, et c'est juste). Lancer le contrôle rendra donc « ok, N comptes » sur un fichier sans effet — la forme habituelle du défaut ici : un instrument qui rassure en regardant ailleurs. Il n'est branché nulle part (ni `deployer.sh`, ni le timer), donc il ne BLOQUE pas la bascule ; il faudra qu'il dise quel backend est actif, ou qu'il refuse de répondre quand ce n'est pas `file`. **Fait le 2026-09-11 (`fd7be0f`), et il DIT au lieu de refuser** : sa sortie commence par REPLI, « actif » ou INCONNU avec sa raison. Refuser de répondre aurait désarmé le contrôle du seul recours, et le fichier reste celui que le retour arrière servira. **La mesure a imposé la forme** : la configuration servie ne se lit pas en YAML (ses directives de gabarit font échouer PyYAML), si bien qu'une lecture YAML aurait répondu INCONNU pour toujours. Le script lit donc le bloc comme du TEXTE, et un test exige que la configuration du dépôt se lise. Ce qu'il ne voit toujours pas : un condensé PÉRIMÉ, dont le mot de passe a changé dans l'annuaire
- [ ] **La panne d'INFRA-11 est l'argument le plus concret de cette fiche, et elle est arrivée après le chiffrage** — 2026-09-06 à 22:43 : ajouter un compte a coupé le portail SIX MINUTES pour tout le monde, un préfixe `Digest: ` collé avec le condensé. Le chiffrage concluait que le gain n'était pas le temps de saisie mais la disparition du shell ; il manquait ceci, qui est plus fort — **l'étape supprimée est celle qui a déjà cassé la production**. À reporter dans le raisonnement du chemin 2, qui reste écrit sans cet argument

### Ce qu'il faut savoir AVANT de choisir (mesures, pas opinions)
- [x] **Une version plus récente d'Authelia administre-t-elle les comptes ? NON — et pas davantage la prochaine.** Vérifié le 2026-09-06 sur la feuille de route officielle (relevé du 2026-08-24, donc à jour) et sur les publications : la dernière version est 4.39.22, du 2026-09-03, et rien n'y administre de comptes. L'entrée « Dashboard / Control Panel and CLI for Administrators » est ACTIVE, mais l'étape *Design* est seule « in progress » ; l'*Initial Implementation* vise 4.40.0 sans être commencée, et **« User Management » n'est pas commencé et ne porte aucune version cible du tout** — c'est la DERNIÈRE étape de la liste. La vérification était censée pouvoir annuler la moitié de la fiche ; elle fait l'inverse et **ferme l'attente**, ce qui a la même valeur : on ne diffère plus le choix en espérant qu'amont le règle
- [x] Ce que devient une collection dont on supprime le dernier propriétaire **hors de l'application** — reproduit le 2026-09-06 (`test_un_proprietaire_disparu_laisse_une_collection_administrable_par_un_admin_seul`). **Ce n'est pas une impasse, mais elle exige un administrateur.** La ligne survit : la collection garde un propriétaire FANTÔME, qui ne peut plus se connecter. Un tiers ne voit rien (404). L'administrateur ne peut pas retirer le fantôme tel quel — le 409 « dernier propriétaire » l'en empêche, et il a raison. La seule sortie : désigner un remplaçant, PUIS retirer. Faisable entièrement à l'écran, sans SQL — mais impossible sans `bd-admins`
- [x] Ce que devient le journal A3 quand l'agent cité n'existe plus : **il survit**, et par construction. `activite.agent` est une colonne TEXTE sans clé étrangère, et rien ne joint jamais `utilisateur` — la seule requête sur cette table (`noms_lisibles`) sert aux verrous de planche, pas au journal. Une chaîne de révision continue donc d'attribuer ses actes à quelqu'un qui n'a plus de compte, ce qui est exactement ce qu'on veut : retirer un droit d'entrée n'efface pas ce qui a été fait
- [x] **Et le verrou de planche ne bloque personne** — vérifié en lisant la route plutôt qu'en le supposant. `verrou_par` est « purement informatif : n'importe qui peut toujours déverrouiller ». Une planche verrouillée par un compte disparu se libère sans recours administrateur. C'est le genre de dépendance qu'on redoute à tort, et la nommer évite de la chercher
- [ ] **Les panneaux TIERS sont évalués avant d'en écrire un.** `asalimonov/authelia-admin` se présente comme un panneau de gestion des utilisateurs, groupes, appareils TOTP et bannissements — exactement la moitié « créer / activer / désactiver » du critère. **Trois réserves, et aucune n'est levée au 2026-09-06** : il s'annonce pour une intégration LLDAP, donc il PRÉSUPPOSE le chemin 2 au lieu de l'éviter ; sa page visible ne mentionne que créer / éditer / supprimer, jamais désactiver, ce qui manquerait le modèle « pas de suppression, désactivation et archivage » ; et il demande l'accès au fichier de configuration ET à `db.sqlite3` d'Authelia, c'est-à-dire un couplage à un schéma privé que chaque montée de version peut rompre (`INFRA-9`). Projet à 200 étoiles, 6 forks, MIT — un candidat, pas un composant d'Authelia
- [ ] **Une règle `deny` en tête d'`access_control` refuse bien l'accès à l'application** — à ÉPROUVER sur l'instance, pas déduit de l'ordre promis. Attendu : un compte du groupe `archives` est refusé sur `bd.edito-revue.fr` alors que les trois règles suivantes l'autoriseraient, et l'effet porte sur une session DÉJÀ ouverte, la portée se recalculant à chaque requête. Le portail `auth.` reste joignable, ce qui est sans importance — il n'y a rien derrière
- [ ] **Ce que devient un TOTP orphelin quand le login revient** — la seule des quatre conséquences de la suppression qui ne se lise pas dans le code d'ici, donc la seule à mesurer sur l'instance. Attendu à confirmer : le stockage d'Authelia étant indexé par nom d'utilisateur et indépendant du backend, le nouvel arrivant ne peut PAS s'enrôler — une configuration existe déjà — pendant que l'appareil de l'ancien produit encore des codes valides pour ce login. Se mesure en supprimant un compte d'essai puis en le recréant sous le même nom — **la même manipulation répond à la case de migration ci-dessous**, qui interroge la même propriété dans l'autre sens : ce qui fait SUIVRE un TOTP au changement de backend est ce qui le fait RESTER après une suppression
- [ ] **Si Authentik : le séparateur de groupes est traité DANS LE MÊME GESTE que le renommage d'en-têtes** — mesuré le 2026-09-06, et c'est une soirée épargnée. `autorisation.groupes()` découpe `Remote-Groups` sur des VIRGULES ; Authentik sépare `X-authentik-groups` par des PIPES. Attendu : soit un mapping de propriété qui émet des virgules et BDéditeur ne bouge pas d'une ligne, soit une ligne qui découpe sur les deux. Jamais après la bascule — la panne se ferme en silence et le bandeau d'AUTH-1 accuse le mauvais coupable (voir plus bas)
- [x] **Le coût réel de la migration est DEUX COMPTES**, mesuré le 2026-09-07 et non estimé : `collection_acces` est VIDE (aucun accès explicite n'a jamais été accordé — `chercheur` voit tout parce qu'il est administrateur, `stagiaire` ne voit rien), et `utilisateur` ne contient que `chercheur` et `stagiaire`. La corvée annoncée était deux formulaires. **Et l'hypothèse sur le TOTP est CONFIRMÉE** : `chercheur` s'est connecté avec son mot de passe LLDAP puis son appareil DÉJÀ enrôlé, sans réinscription — les appareils vivent dans le stockage propre d'Authelia, indexés par login, indépendamment du backend. C'était l'inconnue portée par cette fiche depuis deux jours
- [ ] **Le délai pour récupérer un second facteur est de CINQ minutes, et personne ne l'avait décidé** — mesuré le 2026-09-13. `identity_validation.elevated_session.code_lifespan` vaut 5 minutes par défaut (littéral `DefaultIdentityValidation`, lu dans le schéma au tag `v4.39.22`, la version servie ; corroboré par la documentation, qui donne le même défaut de 5 minutes à l'autre flux), et notre configuration ne déclarait AUCUN bloc `elevated_session` — c'est donc ce défaut qui a tourné jusqu'au 2026-09-14, et qui tourne encore partout où rien n'a été déployé. Ce qui rend le constat sérieux n'est pas le chiffre mais son asymétrie : nos `jwt_lifespan: '15 minutes'` sont un TRIPLEMENT délibéré du même défaut, posé avec sa raison écrite dans le fichier — la remise du courriel s'ajoute au temps de relever sa boîte, et un jeton expiré ressemble à une panne. Or l'enrôlement d'un appareil emprunte le MÊME notifier, mesuré et non déduit, et n'a jamais reçu ce raisonnement. En recette le notifier est un fichier, donc une passe y sera verte sans rien dire du délai ; en production il est SMTP, et le destinataire est quelqu'un qui cherche d'abord son téléphone. **Tranché le 2026-09-14 par l'équipe : aligné sur 15 minutes**, appliqué au dépôt par `bcd2e11`, avec le raisonnement écrit à côté du réglage pour que personne n'ait à le refaire. `elevation_lifespan` (10 minutes) n'est pas touchée : c'est la fenêtre de la session une fois le code échangé, et l'allonger élargirait la durée d'un POUVOIR, non le confort d'une saisie. **La case reste OUVERTE parce que la PRODUCTION n'est pas déployée** — la pile de recette, elle, sert bien quinze minutes depuis le 2026-09-14 (fichier recopié, Authelia redémarré 67 minutes plus tard, donc il l'a chargé), ce qui ferme la moitié recette de la case et pas l'autre ; la production tourne toujours sur cinq, non par défaut d'accès au serveur — ce motif, d'abord écrit ici, était FAUX — mais parce que ce commit vit sur `dev` et que la veille ne déploie que depuis `main` (`INFRA-10`). Cocher ici ferait passer un fichier modifié pour une instance corrigée. Reste aussi à constater, et seule la passe `qa/totp-appareil-perdu` le tranchera : que le parcours de SECOURS d'un compte déjà enrôlé passe bien par l'élévation — seul l'enrôlement INITIAL a été mesuré

### Ce que BDéditeur pourrait apporter, et qu'aucun annuaire ne saura
- [x] La demande dit « comptes ACTIFS », et un annuaire ne connaît que les comptes DÉCLARÉS. `utilisateur` porte `premiere_vue` et `derniere_vue` : BDéditeur sait qui a réellement ouvert l'application, et quand. Un tableau en lecture seule dans le panneau 👥 Collections répondrait à la moitié « voir » de la demande, sans dépendre du chemin choisi pour la moitié « créer ». **Promu le 2026-09-06 de confort à CONDITION** : depuis que la sûreté d'une suppression se juge sur ce que le compte a laissé, c'est ce tableau qui doit le dire — il lui faut donc, en plus de l'usage, le compte d'actes au journal A3 et les accès détenus. **Fait le 2026-09-07** (`1e9e298` le cœur, `1d3d01c` l'écran) : `GET /api/comptes`, réservée aux administrateurs comme `accord-inter` et pour la même raison — elle porte sur des PERSONNES —, rendue sous la liste du panneau 👥 Collections
- [ ] Ce tableau croise l'usage et les accès : qui a une portée vide alors qu'il s'est connecté — c'est-à-dire quelqu'un qui attend un droit qu'on a oublié de lui donner. Personne ne voit ce cas aujourd'hui, ni côté Authelia ni côté application. **RESTE OUVERTE après la livraison du 2026-09-07, et c'est la limite structurelle de la vue** : « aucun accès » y est indistinguable de « des accès par un GROUPE », l'application ne connaissant que les groupes de la personne qui frappe (AUTH-1). La vue le DÉCLARE plutôt que de laisser conclure, ce qui est honnête et ne répond pas : quelqu'un qui attend un droit se lit exactement comme un administrateur
- [x] **La vue rend un VERDICT, pas des chiffres** — « aucun acte, aucun accès : supprimable » ou « 42 actes, 2 collections : à archiver », et les comptes sont GROUPÉS par verdict. Exigence née du choix du 2026-09-06 : un tableau de nombres demande d'interpréter au moment où l'on est pressé, ce qui est précisément la vigilance qu'on voulait éviter. Lire dans quelle liste quelqu'un se trouve demande moins que compter ses actes. **Fait**, et le verdict parle de CONSÉQUENCE et non de recommandation — « rien à orpheliner », jamais « supprimable » : l'écran dit ce qu'une suppression casserait, décider reste humain et se fait ailleurs. La passe de revue y a trouvé un `elif` qui taisait la moitié du motif — un compte laissant des actes ET des accès ne lisait que « laisse des actes » —, corrigé et verrouillé par `test_le_verdict_nomme_TOUT_ce_qui_serait_orphelin`
- [x] **La vue signale le RETOUR d'un login connu** — le filet quand la vigilance a manqué. Le geste de suppression vit dans l'autre panneau et rien ne peut l'empêcher ; ce qui reste possible, c'est de voir qu'un login réapparaît alors que `utilisateur` en garde déjà la ligne, avec des actes au journal. C'est la différence entre une provenance corrompue en silence et une provenance corrompue signalée — et c'est bon marché, la ligne étant déjà là. **Fait** : `_identite_reprise` (`e3e572b`) journalise le changement, la colonne « Signal » le rend en `--ink-red`, et un test exige qu'une reprise ne soit PAS comptée comme un acte — la compter ferait passer un mariage pour du travail laissé, et rendrait un compte neuf indéfiniment inarchivable. **Sa portée est étroite et il faut le savoir** : elle ne se déclenche que si `nom` ou `email` passe d'une valeur renseignée à une AUTRE valeur renseignée, donc un login rendu à quelqu'un dont le proxy ne transmet rien ne signale rien

### La documentation d'installation, relue le 2026-09-11
- [ ] **`docs/deploiement-docker.md` décrivait une première installation SANS annuaire — réécrit, reste à l'ÉPROUVER**, alors que la configuration versionnée active LLDAP — relevé en balayant `users_database` après `c7efda6`. Le guide ne nomme jamais LLDAP et fait copier le gabarit du fichier des comptes pour créer le premier compte. Or `deploy/authelia/configuration.yml` active le bloc `ldap:`, qui lit `LLDAP_BASE_DN` et `LLDAP_AUTHELIA_PASS` — des variables que ce guide ne fait jamais poser. C'est la configuration que `validate-config` a déjà refusée une fois pour cette raison exacte (« ldap: option 'password' is required », 2026-09-07). **Tranché le même jour par l'équipe : LLDAP d'emblée, amorcé par un tunnel SSH.** L'amorçage était le vrai obstacle, et la bascule du 2026-09-07 n'avait pas eu à le résoudre : l'interface de LLDAP est derrière Authelia, réservée à `bd-admins`, et Authelia authentifie par un annuaire encore vide. La bascule l'avait contournée par le fichier des comptes, qui servait encore. Une installation neuve l'ouvre UNE fois par un tunnel vers le conteneur, qui ne publie aucun port, pour y créer le compte de service, `bd-admins` et le premier administrateur ; rien n'est à modifier dans le dépôt. Écrit dans `deploiement-docker.md` (`378ac5e`), avec le fichier des comptes comme REPLI sous le même login. Attendu : sur une instance vierge, le guide suivi à la lettre mène à une connexion `bd-admins` avec second facteur, sans éditer aucun fichier versionné. L'épreuve tranchera aussi une inconnue que le guide écrit comme telle : Authelia refuse-t-il de démarrer tant que son compte de service manque ? Et le même commit retire la réserve « pas encore joué sur une instance neuve » du guide. **Éprouvé EN PARTIE le 2026-09-11, sur une pile locale neuve** : les vrais `docker-compose.yml` et `configuration.yml`, dans un projet isolé du dépôt. **L'inconnue est tranchée** : Authelia REFUSE de démarrer tant que le compte de service manque — contrôle de démarrage fatal, `Invalid Credentials`, redémarrage perpétuel — et démarre dès l'amorçage fait ; le guide le dit désormais. Après l'amorçage : premier facteur accepté pour les comptes de l'annuaire, 401 pour un mauvais mot de passe ; un compte ordinaire reçoit 200 sur l'application avec `Remote-Groups`, et 403 sur l'annuaire ; un `bd-admins` est renvoyé au second facteur sur les deux. Les comptes y ont été créés par l'API de LLDAP, pas par l'interface cliquée. **Reste à éprouver**, donc l'attendu tel qu'il est écrit : le tunnel SSH, le DNS, les certificats, Caddy et l'enrôlement du second facteur. Noté en route, non évalué : l'image de LLDAP porte un `bootstrap.sh` officiel, qui amorce l'annuaire depuis des fichiers et pourrait remplacer le tunnel. **Différé le 2026-09-11 par l'équipe** : l'épreuve complète ne se monte pas exprès sur un serveur jetable. Ce qui la rouvre est la prochaine installation NEUVE réelle — une seconde instance, ou la reconstruction de celle-ci — : c'est elle qui jouera le guide à la lettre, et le commit qui en rendra compte retirera la réserve du guide

## La vérification qui devait annuler la fiche — 2026-09-06

Elle a rendu une réponse claire et un effet qu'on n'attendait pas : **elle ne retire rien
du travail, elle retire une raison d'attendre.** C'est le meilleur usage d'une mesure à
dix minutes — non pas trouver une économie, mais empêcher qu'on remette la décision à une
version qui n'arrive pas.

Le détail compte, parce qu'une lecture rapide de la feuille de route dirait le contraire.
L'entrée existe, elle est classée ACTIVE, et elle annonce 4.40.0 : de quoi conclure « c'est
pour bientôt, attendons ». Mais 4.40.0 ne concerne que l'*Initial Implementation*, la
*Segregation*, la gestion des SESSIONS et celle des clients OpenID Connect. **La gestion
des UTILISATEURS est la dernière étape de la liste, elle n'est pas commencée, et elle est
la seule à ne porter aucune version.** Ce n'est donc pas « la prochaine version » : c'est
une étape sans date, derrière quatre autres.

## La préparation, écrite à sec — 2026-09-06

Quatre fichiers, sur la branche **`auth-7-lldap`** et non sur `main` : basculer
`authentication_backend` de `file` vers `ldap` sans LLDAP en face fermerait l'instance au
prochain `deployer.sh`. La branche fusionne le jour de la bascule, pas avant.

Le service ne publie **aucun port** — LLDAP écoute 3890 (LDAP, pour Authelia) et 17170
(web) sur le réseau interne seulement. Publier 17170 aurait déplacé le panneau d'un serveur
fermé vers l'internet ouvert, c'est-à-dire l'inverse exact de ce que le chantier cherche.
Son interface passe par Caddy, derrière le même `forward_auth` que l'application.

**Trois choses trouvées en écrivant, et aucune n'était dans le plan.**

**Le compte de service ne peut pas être en lecture seule.** L'usage recommandé pour une
intégration LDAP est `lldap_strict_readonly` ; il ne convient pas ici, parce que
`password_reset.disable: false` fait qu'Authelia doit ÉCRIRE un mot de passe — et c'est ce
chemin qui porte l'inscription depuis qu'on a décidé de ne plus transmettre de mots de
passe. Il faut donc `lldap_password_manager`.

**Ce qui entraîne un piège qu'il vaut mieux connaître avant de le rencontrer.** LLDAP
interdit à un `password_manager` de changer le mot de passe d'un `lldap_admin` — protection
anti-élévation, parfaitement fondée. Conséquence : **« Mot de passe oublié ? » cessera de
fonctionner pour les comptes qui administrent l'annuaire**, c'est-à-dire les vôtres. Le
recours est l'interface de LLDAP elle-même, et en dernier ressort `LLDAP_LDAP_USER_PASS`
dans `.env` — qui devient donc la seule façon de rentrer si l'on se verrouille dehors, et
mérite d'être conservée ailleurs que sur cette machine.

**Et une variable lue à deux endroits, prise à la relecture.** `ANNUAIRE_DOMAINE` est rendue
par Authelia dans sa règle d'accès ET par Caddy comme nom de site. Je ne l'avais passée qu'à
Caddy : la règle aurait porté sur un domaine VIDE, donc un annuaire refusé à tout le monde
par `default_policy`. Panne fermée — la bonne direction — mais incompréhensible sur
l'écran. C'est la forme du notifier SMTP configuré des deux côtés, en moins grave. Elle
porte aussi une valeur de repli, sans quoi un `{$VAR}` vide rendrait le bloc de site
illisible et Caddy refuserait de démarrer : **plus d'instance du tout, pour un annuaire non
configuré.**

## Le chiffrage, et ce qu'il conclut — 2026-09-06

**Recommandation : LLDAP.** Ce n'est pas serré une fois l'asymétrie comptée — mais la case
du choix reste ouverte, la décision appartenant à l'équipe.

**Le volume ne suffit pas à basculer.** Vingt heures de saisie étalées sur cinq ans, contre
plusieurs jours de remplacement PLUS cinq ans d'entretien d'une pile plus lourde. Sur le
temps seul, Authentik ne se rentabilise qu'après quatre à huit cohortes — deux à quatre
ans. L'argument horaire est faible, et il faut le dire au lieu de s'appuyer dessus.

**Le critère qui pouvait tout emporter ne mord pas.** « Vous et un ou deux collègues » est
un cercle restreint et de confiance. Ce qu'apportait l'invitation — une création BORNÉE à
un groupe, avec usages et expiration — est une propriété de sécurité qui ne sert qu'en
délégation large. Ici, personne à border.

**Et l'incertitude sur la survie du projet tranche le reste.** *« Tout dépend aussi si ce
projet vit en dehors du besoin actuel et qu'il perdure. »* Sous cette incertitude, l'option
la moins chère à ENTRETENIR gagne : le scénario où le financement s'arrête est exactement
celui où l'on ne veut pas avoir payé d'infrastructure. LLDAP est minuscule ; Authentik
publie tous les mois avec des migrations de schéma, et `INFRA-9` vient de montrer ce que
coûte un tapis roulant de versions même sur Authelia.

**L'asymétrie ferme la question, et c'est le fait le plus utile de la journée.** Choisir
LLDAP maintenant n'est pas une impasse : Authentik lit un annuaire LDAP comme SOURCE, et sa
documentation précise que la source peut ensuite être retirée sans supprimer les comptes —
« thereby acting as an import functionality ». Se tromper vers LLDAP coûte un import
documenté ; se tromper vers Authentik coûte une couche d'authentification remplacée pour
rien, sur le seul point d'entrée de l'instance.

**Le déclencheur à surveiller, et c'est le SEUL** : si le cercle s'élargit à « chaque
enseignant inscrit sa classe », l'invitation bornée redevient une propriété sans équivalent
LLDAP, et la réponse change. Il est devenu CONCRET le même jour : créer un compte dans
LLDAP exige `lldap_admin`, qui inclut supprimer — il n'y a pas de rôle « peut inscrire, ne
peut pas détruire ». Élargir le cercle, c'est donc distribuer le droit de supprimer
n'importe qui, et le signal est net plutôt que graduel. Ce n'est pas le volume qu'il faut
surveiller — 30 personnes créées par vous restent 30 formulaires ; 30 créées par cinq
enseignants sont un pouvoir distribué qu'aucun panneau LLDAP ne sait borner.

**Ce que « des gens attendent déjà » change à l'ordre.** Rien ne se migre avant de les
débloquer. La procédure manuelle du runbook y suffit, et elle a gagné le même jour deux
choses qui manquaient : le contrôle YAML REPLIÉ dans la recette — il vivait cinquante
lignes plus haut, donc nulle part pour qui agit dans l'urgence — et le chemin sans
transmission de mot de passe, qui divise le geste par personne et rend une arrivée de
trente supportable sans annuaire.

## Changer de gestionnaire ne réglerait presque rien — sauf l'inscription — 2026-09-06

Question posée en séance : les orphelins seraient-ils différents ailleurs ? La réponse
protège surtout une décision future.

**Trois des quatre sont à NOUS**, et aucun annuaire ne les touche : `collection_acces`,
`evenement` et `utilisateur` sont des tables de BDéditeur, clées sur un login.

| Orphelin | Où il vit | Fichier | LLDAP | Kanidm (backend) | Authentik (remplace) |
|---|---|---|---|---|---|
| Droits `collection_acces` | BDéditeur | oui | oui | oui | oui\* |
| Provenance `evenement` | BDéditeur | oui | oui | oui | oui\* |
| Second facteur | Authelia `db.sqlite3` | oui | oui | oui | **non** |
| Miroir `utilisateur` | BDéditeur | oui | oui | oui | oui\* |

Un seul disparaît, et il faut quitter Authelia pour ça : avec un IdP intégré, le compte et
ses facteurs sont le MÊME objet. LLDAP ou Kanidm en backend LDAP n'y changent rien —
Authelia garde ses TOTP dans son stockage, indexés par nom d'utilisateur.

**L'astérisque est le vrai point.** Le problème n'est pas l'annuaire, c'est que **le login
EST l'identité**. Un identifiant stable jamais réattribué rendrait les trois inertes par
construction : c'est la version GRATUITE de la convention de nommage écartée le matin même,
puisque le login resterait `p.durand`, dictable, sans être la clé. Authentik en transmet un
(`X-authentik-uid`). Mais il coûte : le journal A3 est LISIBLE parce que sa clé est un
login, et `rapport_accord_inter.py` nomme exprès — *sans les noms on ne peut pas réunir
deux personnes pour arbitrer*. Cléer sur un identifiant opaque ferait de `utilisateur` une
pièce PORTANTE là où elle n'est qu'un miroir jetable : perdue aujourd'hui elle ne coûte
rien, demain elle emporterait la lisibilité du journal entier.

**Et un système d'authentification écrit ici ? Écarté — pas parce que « c'est
difficile ».** Il faudrait mots de passe, sessions, réinitialisation (avec la MÊME
dépendance SMTP qu'INFRA-8, qui n'est donc pas économisée), second facteur, régulation, et
une revue de sécurité pour toujours. En face, des gains réels qu'il faut reconnaître : un
seul panneau, de vraies clés étrangères entre comptes et droits, plus aucun en-tête à
croire, un service de moins et INFRA-9 qui disparaît. Deux arguments tranchent quand même.

AUTH-1 n'est pas un confort : « aucun secret en base » est ce qui rend l'histoire de
sécurité courte, et `GET /api/sauvegarde` déverserait désormais un fichier de mots de
passe — qui part sur ShareDocs. Surtout, **la surface d'attaque change de CATÉGORIE** :
aujourd'hui rien de BDéditeur n'est joignable sans passer Authelia, donc un défaut n'est
atteignable que par quelqu'un qui a déjà un compte ; un formulaire de connexion est, par
construction, joignable par l'internet entier. Ce n'est pas un degré, c'est un régime, et
c'est vrai même si le code est parfait.

La formule : **on écrirait un système d'authentification complet pour obtenir un écran
d'administration, qui en représente peut-être le sixième.**

**Ce qui retournerait la réponse n'est pas l'administration, c'est l'INSCRIPTION.** Le
geste coûteux n'est pas de gérer trente comptes, c'est de les CRÉER trente fois par
semestre. Authentik envoie un lien d'invitation dont l'inscrit sort avec son mot de passe
choisi ET dans le bon groupe — soit par un flux d'enrôlement par groupe (option native de
l'étape `user_write`), soit par un `groups_to_add` dans les attributs de l'invitation,
qu'une *expression policy* convertit juste avant l'écriture (« Evaluate on plan »
désactivé, « Re-evaluate policies » activé). **La seconde forme est préférable pour une
raison de sécurité** : l'avis `GHSA-9qwp-jf7p-vr7h` décrit un contournement de contrôle
d'accès par réutilisation de jeton, dont les configurations touchées sont exactement
« plusieurs flux d'enrôlement, avec étape d'invitation, accordant des permissions
différentes ». Corrigé depuis 2022 ; mais c'est la forme qui a produit la faille, quand
l'autre fait porter la permission par le jeton lui-même.

Alors la chaîne se boucle — **et c'est AUTH-1 qui le permet.** L'enseignant donne au groupe
`cours-bd-2026` un niveau sur la collection (une fois), crée une invitation portant ce
groupe (une fois), envoie le lien à trente personnes : chacune arrive avec son accès déjà
ouvert, zéro geste d'administration par personne. `collection_acces` référence un NOM de
groupe et ne stocke jamais d'appartenance, les groupes étant relus à chaque requête — ce
qui ressemblait à une limitation, « l'application ne sait rien des gens », est exactement
ce qui laisse un compte naître ailleurs et avoir ses droits immédiatement.

**Un piège mesuré, qui aurait coûté une soirée.** J'ai d'abord affirmé que BDéditeur ne
changerait pas d'une ligne, Caddy sachant RENOMMER un en-tête au passage — c'est vrai et
documenté (`Before>After`, exemple Tailscale). Mais **renommer un champ ne convertit pas sa
valeur** : `autorisation.groupes()` découpe sur des virgules, Authentik sépare par des pipes.
L'application recevrait un unique groupe nommé `a|b|c`, qui ne correspond à rien, et
**tous les accès par groupe s'évaporeraient — en silence, en se fermant.** Le bandeau
d'AUTH-1 aggraverait : recevant un groupe NON vide, il conclurait au troisième cas et
afficherait « il n'y a donc rien de cassé » sur une panne de proxy parfaitement réparable.
Il montre la preuve — le pipe est visible — et en tire l'inverse. Encore un instrument qui
approuve en regardant à côté.

## Supprimer et désactiver ne sont pas symétriques — 2026-09-06

La demande voulait **les deux gestes actifs**, la désactivation étant présentée comme un
pis-aller par rapport à la suppression. Les deux restent le bon objectif ; le rapport entre
eux est l'inverse de celui qu'on croyait.

**Supprimer un compte libère son login. Or dans cette application, un login est une CLÉ —
dans quatre tables, et aucune ne porte de contrainte d'intégrité.**

**1. Les droits.** `collection_acces.principal` est du TEXTE sans clé étrangère, et il
entre dans la clé primaire (`database.py`). Rien ne peut nettoyer ces lignes :
l'application n'apprend jamais qu'un compte a disparu, elle ne voit que des en-têtes.
**Recréer le même login rend immédiatement au nouvel arrivant les accès de l'ancien**, sans
qu'aucun écran ne le signale.

**2. La provenance, et c'est la plus grave pour cet outil.** La trace d'un humain vit dans
`evenement.agent` — colonne TEXTE, `agent_type` valant `humain` — et non dans
`activite.agent`, qui porte les passes ML ; la fiche citait d'abord la seconde, corrigé le
2026-09-06. Ni l'une ni l'autre n'a de clé étrangère : c'est voulu, et c'est ce qui fait
survivre le journal à la suppression de sa cible. La même propriété fait qu'un login
réutilisé **fusionne deux personnes RÉTROACTIVEMENT** : ANN-5 mesurerait l'accord
d'une personne avec elle-même, et
`pseudonymes()` les exporterait sous un seul `annotateur-N`. Une donnée de recherche
devient fausse sans que personne ne mente et sans qu'aucun test ne bronche.

**3. Le second facteur.** Supprimer dans l'annuaire ne touche pas le stockage propre
d'Authelia : TOTP et WebAuthn y restent, indexés par nom d'utilisateur. **C'est exactement
la propriété qui rendait la migration `file` vers `ldap` indolore** — l'hypothèse écrite
plus haut dans cette fiche — et elle se retourne ici. Reste à mesurer, c'est une case.

**4. Le miroir d'affichage, trouvé en dernier et le plus gênant** — parce qu'il ment
précisément dans l'instrument censé rassurer. `utilisateur.login` est une CLÉ PRIMAIRE
(`database.py`), donc la ligne survit à la disparition du compte. L'UPSERT de `main.py`
corrige bien `nom` et `email` à la requête suivante… mais **`premiere_vue` n'est pas dans
son `DO UPDATE`** : seuls `nom`, `email` et `derniere_vue` y figurent. Un login réutilisé
hérite donc de la **date d'arrivée de son prédécesseur**, et la vue des comptes montre une
personne « présente depuis mars » qui vient d'arriver. Mesuré, pas déduit.

**Aucun des quatre ne se règle depuis un panneau aujourd'hui.** Le premier se nettoie dans
👥 Collections, mais seulement si l'on y pense — rien ne le rappelle, et ce serait une
seconde chose à retenir au moment précis où l'on cherchait à ne plus rien retenir. Le
deuxième ne doit **pas** être nettoyé : le journal est append-only par construction, et
c'est correct. Le troisième exige `authelia storage user totp delete` et `webauthn delete`,
**console uniquement** — précisément ce que le critère d'acceptation refuse.

**Le quatrième, lui, est le seul qui NOUS appartienne**, et c'est ce qui le rend réparable :
les trois autres vivent chez Authelia ou dans un journal auquel on ne doit pas toucher,
quand `utilisateur` est une table de BDéditeur que la vue des comptes peut nettoyer ou
signaler. C'est aussi ce qui rend l'omission coûteuse — non traitée, elle ferait mentir la
vue à l'endroit exact où on lui demande de garantir quelque chose.

| | complet | depuis un panneau | réversible |
|---|---|---|---|
| **Désactiver** (`archives` + `deny`) | oui, rien ne reste | oui | oui |
| **Supprimer** (annuaire) | non, quatre orphelins | non, un geste en console | non |

**D'où une condition — dont la première version était mauvaise.** Elle tenait au NOM :
un login qui porte l'année ne se réutilise pas. Écartée par l'équipe le jour même, et pour
une raison juste — *« beaucoup trop éloigné des préoccupations de facilitation »*. Un login
qu'on n'ose pas dicter au téléphone coûte à chaque arrivée, quand le risque, lui, est rare.
Faire payer le cas courant pour le cas rare est le mauvais échange, et la règle avait
l'inconvénient des règles de vigilance : elle ne se vérifie pas.

**Ce qui décide n'est donc pas le login, c'est ce que le compte a LAISSÉ.** Aucun acte au
journal A3, aucune ligne dans `collection_acces` : la suppression n'orpheline rien — et
c'est le cas de tous les comptes qu'on supprime vraiment, essais, doublons, personnes
jamais venues. Quelque chose de laissé : on archive. Cette version se **vérifie** au lieu
de se respecter, ce qui est exactement ce qui manquait à la première.

**Et c'est la demande initiale qui la rend applicable.** « Une vue sur tous les comptes
actifs » cesse d'être un confort : elle connaît `premiere_vue`, `derniere_vue`, les accès
détenus, et le journal dit si le login a jamais produit un acte. Le panneau peut donc
écrire « aucun acte, aucun accès — la suppression n'orpheline rien » au lieu de laisser
juger de mémoire. La vue devient ce qui rend la suppression sûre : elle passe de confort à
condition, et c'est le seul morceau de cette fiche qui ne dépende d'aucun chemin.

**Un des quatre orphelins s'éteint d'ailleurs tout seul**, par l'arbitrage du facteur
d'INFRA-8. Le TOTP ne concerne que les comptes qui en ont un, et le second facteur est
CIBLÉ — administrateurs et sauvegarde, pas l'usage courant. Un compte étudiant n'en a donc
pas, et sa suppression n'en laisse pas : l'orphelin ne menace que `bd-admins`,
c'est-à-dire précisément les comptes qu'on ne supprime pas. Réserve à ne pas gommer — le
portail laisse probablement quiconque s'enrôler depuis ses réglages, donc c'est
« normalement pas » et non « jamais ». La case de mesure le dira.

## Le constat collatéral est parti dans `INFRA-9` — 2026-09-06

En cherchant la version qui administrerait les comptes, on a appris **où en est celle qui
tourne** : 4.38.19 quand la dernière publiée est 4.39.22, et la politique de versionnement
d'Authelia ne donne les correctifs de bogue qu'à la dernière mineure. Monter est un geste
d'exploitation, avec sa lecture des notes de version et son retour arrière — ce n'est pas
le travail d'AUTH-7. Le laisser dans cette fiche l'aurait endormi avec elle, qui est
`interrompu` : il a donc sa fiche, `INFRA-9`, avec le détail.

**Ce qui, en revanche, est bien l'affaire d'AUTH-7, c'est l'ORDRE.** Le chemin 2 — ajouter
un annuaire — se poserait sur la version qui tourne aujourd'hui. Choisir un annuaire pour
une mineure qu'on s'apprête à quitter serait le pire enchaînement possible : on éprouverait
l'intégration deux fois, la seconde en ayant oublié pourquoi la première avait conclu ce
qu'elle a conclu. `INFRA-9` passe donc avant la décision ci-dessous, ou avec elle.

## Un ajout de groupe prend effet en cinq minutes, mesuré en recette — 2026-09-15

**Un compte ajouté à un groupe dans LLDAP en reçoit les droits en cinq minutes environ, sans
se reconnecter ni rien redémarrer.** Mesuré pendant la passe `qa/annuaire-recette` :
`essai-recette`, déjà connecté à l'application, est rattaché au groupe `annotateurs` à
16:35:07 dans l'interface de LLDAP, et la Bibliothèque lui montre « esther v1 » à 16:40.
Relevé à la minute, donc entre 4 min 53 s et 5 min 52 s.

**Ce qui fixe ce délai n'est pas l'application** : elle relit `Remote-Groups` à chaque
requête (AUTH-1). C'est Authelia, qui ne relit les groupes de l'annuaire qu'à son intervalle
de rafraîchissement. Ni la configuration du dépôt ni celle de la pile de recette ne déclarent
`refresh_interval` : c'est donc son défaut qui a joué, cinq minutes selon la passe, et la
mesure ne le contredit pas.

**Ce que la mesure ne dit pas : le RETRAIT.** Le supposer symétrique est plausible, le même
rafraîchissement le porterait ; mais c'est la moitié qui compte pour la sûreté — pendant ce
délai, quelqu'un qu'on vient de retirer d'un groupe lirait encore. Elle reste à mesurer, sur
un compte d'essai retiré du groupe pendant qu'il a une page ouverte.

## Un second facteur perdu se remplace sans console, par le mot de passe et le notifier — 2026-09-15

**Relevé pour la première case de `qa/totp-appareil-perdu`**, qui demande de décrire cet écran
avant de chercher s'il offre un recours. Pile de recette, Authelia 4.39.22 ; compte
`admin-bd`, le seul à porter un TOTP (enrôlé le 2026-09-13, lu dans `totp_configurations`),
aucune clé de sécurité (`webauthn_credentials` vide). Atteint depuis une fenêtre privée
neuve : l'application, puis le mot de passe. Tel que l'équipe l'a recopié :

    Bonjour admin-bd
    Se déconnecter | Changer d'utilisateur | Méthodes
    Mot de passe à usage unique
    Entrez le mot de passe à usage unique
    Entrez le mot de passe à usage unique

    Gérer les appareils

**L'attendu de la case disait « un champ de code, et la question est de savoir si quelque
chose d'autre l'accompagne ». Quatre choses l'accompagnent** : trois liens en tête — se
déconnecter, changer d'utilisateur, « Méthodes » — et un lien « Gérer les appareils » sous le
champ. Aucun libellé ne parle d'appareil perdu. Le texte « Entrez le mot de passe à usage
unique » apparaît deux fois, tel que recopié ; qu'il s'agisse d'un intitulé et du texte
indicatif du même champ n'est pas vérifié.

**« Gérer les appareils » s'ouvre avec le MOT DE PASSE SEUL, et c'est mesuré.** Suivi depuis
cet écran, sans saisir de code, le lien mène à la page « Réglages » d'Authelia.
`authentication_logs` départage : dernier TOTP d'`admin-bd` à 15:30:24 UTC, puis une
connexion `1FA` neuve à 15:32:53 — la fenêtre privée rouverte pour le relevé — et AUCUN
second facteur après elle. La page vue ensuite l'a donc été par une session à un seul
facteur. Elle montre, relevé sur capture :

- « Mot de passe à usage unique » : un bouton « Ajouter » ÉTEINT, et l'appareil
  `bd.127-0-0-1.sslip.io` (« Ajouté hier », « Dernière utilisation il y a 3 minutes ») avec
  deux icônes, information et corbeille ;
- « Identifiants WebAuthn » : un bouton « Ajouter » ACTIF, et « Aucun identifiant WebAuthn n'a
  été enregistré » ;
- « Options » : « Méthode par défaut », un seul choix, « Mot de passe à usage unique ».

**Un chemin « appareil perdu » est donc PROPOSÉ** — la corbeille et l'ajout d'un identifiant
sont à l'écran d'une session qui n'a pas le téléphone. Rien n'y a été validé sur `admin-bd`,
le seul appareil enrôlé de la pile ; ce que le chemin exige a été joué ensuite sur un compte
d'essai.

**Et il va jusqu'au bout SANS l'ancien appareil — joué sur `stagiaire` le même jour** (heures
UTC, lues dans la base d'Authelia). Promu dans `bd-admins` depuis LLDAP, `stagiaire` a d'abord
reçu la proposition d'enrôlement, et non un mur : connexion `1FA` à 15:43:31, code d'élévation
émis à 15:44:21 et consommé à 15:46:15, premier appareil enregistré à 15:46:49. Puis la
perte, jouée sans saisir un seul code de cet appareil :

- 15:51:11 — connexion neuve, mot de passe seul ;
- « Gérer les appareils », puis la corbeille : une boîte de vérification d'identité, et un
  code à huit caractères émis par le notifier à 15:51:26, consommé à 15:52:24 ;
- la suppression confirmée, puis un nouvel appareil enregistré à 15:53:05, dont le code est
  accepté à 15:53:38.

`authentication_logs` ne porte aucun second facteur entre 15:51:11 et 15:53:05. Une
connexion avec l'ancien appareil, à 15:50:52, PRÉCÈDE la partie : la fenêtre rouverte a exigé
de nouveau le mot de passe à 15:51:11, ce qui prouve que cette session n'y était plus.

**Par quel flux — mesuré, pas déduit.** `one_time_code` porte les deux codes (intention
`use`) ; `identity_verification`, où vivent les jetons de réinitialisation de mot de passe,
n'a aucune ligne pour `stagiaire`, et le seul lien d'action du message est
`/revoke/one-time-code`. C'est l'élévation de session (`elevated_session`) qui porte le
secours, et non `reset_password`. **Son délai se lit sur le code lui-même** : émis à
15:51:26, il expirait à 16:06:26 — les quinze minutes que la pile a chargées (fichier du
2026-09-14, Authelia démarré le 2026-09-15 à 08:34). La production, sur `main`, sert encore
le défaut de cinq minutes.

**Ce qui n'est pas éprouvé : la remise par COURRIEL.** La pile écrit ses messages dans un
fichier, quand la production enverrait le même code par SMTP. Le nouvel appareil, lui, a bien
ouvert une porte : à 15:53:38, `authentication_logs` porte un `TOTP` réussi et `last_used_at`
est rempli — ce que la seule confirmation d'un enrôlement ne fait pas, mesuré dans `INFRA-8`
le 2026-09-13. *(La première rédaction de ce paragraphe, dans `6e7cec7`, en tirait « aucune
connexion `1FA` suivie d'un `TOTP` » : exact, et sans objet, faute d'avoir appliqué cette
distinction.)*

**Le recours en console, éprouvé le même jour sur `stagiaire`.** La commande a répondu sous
cette forme, en 4.39.22 :

    docker exec bd-authelia authelia storage user totp delete stagiaire --config /config/configuration.yml
    Successfully deleted TOTP configuration for user 'stagiaire'

Le chemin de configuration lui a été donné parce que l'aide de la version servie annonce pour
défaut `configuration.yml`, relatif, quand le fichier vit sous `/config` ; la forme sans ce
chemin n'a pas été essayée. Aucun redémarrage : la ligne quitte `totp_configurations`, et le
service ne la trouve plus à la connexion suivante. Le compte s'est alors ré-enrôlé de bout en
bout — proposition d'enrôlement, code d'élévation émis à 16:07:04 et consommé à 16:07:26,
appareil enregistré à 16:09:13, dont le code ouvre la porte à 16:10:20. **WebAuthn est
activé** — la page « Réglages » propose d'ajouter un identifiant — mais aucun n'existe sur la
pile : `webauthn delete` fait donc partie du recours écrit, sans avoir rien à supprimer
aujourd'hui.

**Remis en état.** `stagiaire` est retiré de `bd-admins` : sa connexion de 16:12:45 n'a plus
déclenché « requires 2FA », quand celles de 16:04:34 et 16:06:56 l'avaient fait. Son appareil
est supprimé par la même commande. `admin-bd` s'est reconnecté de zéro à 16:16:35 — un code
refusé à 16:16:48, puis accepté à 16:16:56 : son appareil tient.

**Le recours et la faiblesse sont la même porte.** Le code d'élévation a suffi à une session
à UN facteur. Le binaire servi connaît pourtant `elevated_session.require_second_factor` (lu
dans `/app/authelia`) ; la configuration ne le déclare pas, et le comportement mesuré est
celui d'un réglage qui ne l'exige pas. Quiconque tient le mot de passe d'un administrateur ET
la boîte où part le notifier peut donc remplacer son second facteur. L'exiger fermerait cette
porte, et fermerait du même coup le recours de l'administrateur qui a perdu son téléphone,
renvoyé à la console. C'est une décision, posée comme telle dans « Trancher ».

**Ce que ça corrige ailleurs.** La phrase « console uniquement » de la section « Supprimer et
désactiver ne sont pas symétriques » reste juste dans son contexte — nettoyer le TOTP d'un
compte SUPPRIMÉ, c'est-à-dire de quelqu'un d'autre — et ne vaut pas pour se dépanner soi-même.
Elle n'est pas réécrite, sa section étant datée ; c'est la nuance que la passe annonçait.

## Le repli visait des numéros de ligne — 2026-09-16

**Trouvé en lisant, par la session qui cadrait la gestion des comptes (`AUTH-12`).** La
procédure « Le repli de l'annuaire vers le fichier » de `docs/exploitation.md`, éprouvée de
bout en bout le 2026-09-10, basculait `authentication_backend` par `sed -i '85,93s/…/'` et
`sed -i '95,100s/…/'`. Justes sur `main`, où `# file:` est en ligne 85 et `ldap:` en 95. Sur
`dev`, `bcd2e11` — le délai du code d'élévation, dans cette même fiche — a inséré dix-huit
lignes plus haut : `# file:` en 103, `ldap:` en 113. **L'épreuve du 2026-09-10 ne protégeait
donc que la version du fichier où elle avait été jouée.** Une procédure de secours ne
s'exécute que le jour où l'on en a besoin, et rien d'autre ne l'aurait signalé.

**Corrigé par `208e781`**, sans changer ce que la procédure fait :

- quatre repères en colonne 0 encadrent les deux blocs (`# >>> repli-fichier`,
  `# <<< repli-fichier`, `# >>> annuaire-ldap`, `# <<< annuaire-ldap`). Les deux substitutions
  ne touchent que des lignes indentées, donc jamais un repère ;
- les `sed` visent ces repères par adresses de motif, et la lecture de contrôle montre les
  deux blocs, eux seuls ;
- `tests/test_repli_annuaire.py` extrait les commandes de la PAGE et les rejoue sur une copie :
  aucune adresse numérique, les repères encadrent exactement les deux blocs, et après la
  procédure la section porte `file` et plus `ldap`, sans une ligne changée ailleurs. Cinq
  mutants tués.

**Ce qui a été vérifié, et ce qui ne l'a pas été.** `authelia validate-config` (4.39.22, dans le
conteneur de la recette) accepte les deux états, avant et après la procédure. Le repli n'a
PAS été rejoué sur l'instance : la bascule elle-même n'a pas changé, seules les adresses des
commandes ont changé, et le test les rejoue.

## Contexte

**La désactivation, redemandée le 2026-12-10** (pendant le cadrage d'`AUTH-15`). Hugo veut
pouvoir désactiver un compte sans le retirer, et garde l'idée pour plus tard, « certainement
aussi quand on tentera de se faire une vraie interface de gestion des comptes si l'outil
prend une envergure bien plus grande ». Pour l'instant, la pause se fait projet par projet
(`AUTH-15`, « aucun accès » sur la ligne de membre). Le chemin de cette fiche tient
toujours : le groupe `archives` et la règle `deny` (§ Supprimer et désactiver ne sont pas
symétriques), dont la case « Une règle `deny` en tête d'`access_control` refuse bien
l'accès » reste à éprouver. Ce qui la rouvrira : la délégation large qui rouvre l'option (B)
d'`AUTH-12`, ou la première personne qu'il faudra écarter sans la supprimer.

Distinct d'`AUTH-6`, qui porte le MODÈLE — combien de comptes, quels groupes, quels droits.
Celui-ci porte l'OUTILLAGE de ce modèle une fois arrêté. Les deux se lisent ensemble : il
serait absurde de choisir un annuaire avant de savoir quels groupes on veut, et tout aussi
absurde d'arrêter un modèle sans savoir ce qu'il coûtera à administrer.

Le premier morceau d'AUTH-6 a déjà été pris le 2026-09-06 — comptes nominatifs en
`one_factor`, second facteur pour `bd-admins` et sur la sauvegarde (cf. `INFRA-8`). Il
rend ce chantier plus urgent, pas moins : sans second facteur à enrôler, il ne reste qu'un
mot de passe à créer, donc plus rien qui justifie un passage par la console.

**Renvoi vers `AUTH-12`, posé le 2026-09-16.** La demande d'administrer les comptes est
revenue, et elle dit que la séparation en deux espaces construite ici reste trop complexe à
l'usage. Son cadrage vit dans `AUTH-12`, et non dans une zone de cette fiche, pour qu'elle
garde sa plomberie lisible. Il cite sans les recopier les cases ouvertes d'ici — la règle
`deny`, le recours des administrateurs, le repli qui perd des gens, le second facteur pour
s'élever, le TOTP orphelin, les panneaux tiers — et fait de la règle `archives` une étape du
départ. Sa décision 1 (l'application écrit-elle dans l'annuaire ?) reprend l'écart du
« chemin 3 » et recommande de le tenir ; sa décision 5 met le critère « sans console » à
l'épreuve de l'arrivée d'une promotion.
