"""AUTH-15 — fermer l'écriture d'un membre sur la base, sans toucher aux autres (Hugo,
2026-12-10).

« Fermer l'accès à la modification pour pouvoir corriger, mais laisser en lecture, et rouvrir
éventuellement. Tout en laissant les autres comptes actifs avec leurs propres droits. » La
règle (a) : un niveau de la base PAR LIGNE de membre du projet (`projet_acces.acces_base`,
v41), « par défaut » (la position du projet), « lecture », « écriture » ou « aucun ». Ce que
ces tests tiennent :

- une ligne fermée lit sans écrire, les autres membres écrivent encore, et la ligne remise
  « par défaut » écrit de nouveau ;
- « aucun » ferme la base sans faire sortir du projet ;
- la ligne d'un GROUPE vaut pour ses membres, et la ligne d'un COMPTE prime sur celles de ses
  groupes, dans les deux sens ; sans ligne à son login, la plus généreuse de ses groupes ;
- fermer n'efface ni ne change rien de ce qui est posé ;
- le réglage se lit et se règle là où l'on règle le projet, s'écrit au journal, et ne se
  règle pas dans un bac à sable.
"""
import pytest

import autorisation
from conftest import ADMIN, make_png
from test_collection_de_base import _base, _projet, _vues
from test_projets import _membre, _sql

MARC = {"Remote-User": "marc"}                                   # membre par son compte
LEA = {"Remote-User": "lea"}                                     # membre par son compte
EVE = {"Remote-User": "eve", "Remote-Groups": "etudiants"}       # membre par son groupe
JULES = {"Remote-User": "jules", "Remote-Groups": "etudiants"}   # compte ET groupe
HORS = {"Remote-User": "hors", "Remote-Groups": "autres"}        # d'aucune ligne


def _regler(client, pid, principal, acces, genre="utilisateur", role="membre", qui=ADMIN):
    return client.put(f"/api/projets/{pid}/membres", headers=qui,
                      json={"genre": genre, "principal": principal, "role": role,
                            "acces_base": acces})


def _niveau(client, qui, base):
    vue = _vues(client, qui).get(base)
    return vue and vue["mon_niveau"]


@pytest.fixture
def projet(client, derriere_proxy, db_path):
    """« Étude C », base OUVERTE en écriture, une seconde collection « Autre » ; rita
    responsable, marc, lea et jules membres par leur compte, le groupe `etudiants` membre.
    Un album de la base, une planche, une région."""
    pid = _projet(client, nom="Étude C")
    for principal, role, genre in (("rita", "responsable", "utilisateur"),
                                   ("marc", "membre", "utilisateur"),
                                   ("lea", "membre", "utilisateur"),
                                   ("jules", "membre", "utilisateur"),
                                   ("etudiants", "membre", "groupe")):
        assert _membre(client, pid, principal, role, genre).status_code == 200
    base = _base(db_path, pid)["id"]
    autre = client.post("/api/collections", json={"nom": "Autre", "projet_id": pid},
                        headers=ADMIN).json()["id"]
    album = client.post("/api/albums", json={"titre": "Spirou", "collection_id": base},
                        headers=ADMIN).json()["id"]
    planche = client.post(f"/api/albums/{album}/import", headers=ADMIN,
                          files={"file": ("p.png", make_png(), "image/png")}).json()["id"]
    region = client.post(f"/api/planches/{planche}/regions", headers=ADMIN,
                         json={"type": "bulle", "x": 10, "y": 10, "w": 60, "h": 40}).json()
    return {"id": pid, "base": base, "autre": autre, "album": album, "planche": planche,
            "region": region["id"]}


def _annoter(client, projet, qui, note="vu"):
    return client.put(f"/api/regions/{projet['region']}/annotation", headers=qui,
                      json={"note": note})


# --------------------------------------------------------------------------- #
# Fermer, rouvrir
# --------------------------------------------------------------------------- #
def test_fermer_l_ecriture_laisse_la_lecture_et_rien_d_autre_ne_change(client, projet):
    assert _annoter(client, projet, MARC).status_code == 200
    assert _regler(client, projet["id"], "marc", "lecture").status_code == 200
    # Marc lit l'album, et sa planche, mais n'écrit plus : 404 sur une donnée.
    assert _niveau(client, MARC, projet["base"]) == "lecture"
    assert projet["album"] in {a["id"] for a in client.get("/api/albums", headers=MARC).json()}
    assert client.get(f"/api/planches/{projet['planche']}/releves", headers=MARC
                      ).status_code == 200
    assert _annoter(client, projet, MARC, "plus").status_code == 404
    # Léa, à côté, écrit toujours.
    assert _annoter(client, projet, LEA, "Léa").status_code == 200
    assert _niveau(client, LEA, projet["base"]) == "ecriture"
    # Rouvert : il écrit de nouveau.
    assert _regler(client, projet["id"], "marc", "defaut").status_code == 200
    assert _annoter(client, projet, MARC, "de nouveau").status_code == 200


def test_ouvrir_une_ligne_dans_une_base_en_lecture(client, projet):
    """L'autre sens : la base passe en lecture pour tous, la ligne de Léa garde l'écriture."""
    assert client.put(f"/api/projets/{projet['id']}/acces-membres", headers=ADMIN,
                      json={"acces_membres": "lecture"}).status_code == 200
    assert _regler(client, projet["id"], "lea", "ecriture").status_code == 200
    assert _niveau(client, LEA, projet["base"]) == "ecriture"
    assert _niveau(client, MARC, projet["base"]) == "lecture"


def test_par_defaut_suit_la_position_du_projet(client, projet):
    for position, attendu in (("lecture", "lecture"), (None, None), ("ecriture", "ecriture")):
        assert client.put(f"/api/projets/{projet['id']}/acces-membres", headers=ADMIN,
                          json={"acces_membres": position}).status_code == 200
        assert _niveau(client, MARC, projet["base"]) == attendu, position


def test_aucun_acces_ferme_la_base_sans_sortir_du_projet(client, projet):
    # Une autre collection du projet où marc entre par une ligne à son nom.
    assert client.put(f"/api/collections/{projet['autre']}/acces", headers=ADMIN,
                      json={"genre": "utilisateur", "principal": "marc",
                            "niveau": "ecriture"}).status_code in (200, 201)
    assert _regler(client, projet["id"], "marc", "aucun").status_code == 200
    vues = _vues(client, MARC)
    assert projet["base"] not in vues
    assert vues[projet["autre"]]["mon_niveau"] == "ecriture"
    assert projet["album"] not in {a["id"] for a in client.get("/api/albums",
                                                               headers=MARC).json()}
    assert client.get(f"/api/planches/{projet['planche']}/releves", headers=MARC
                      ).status_code == 404
    # Toujours du projet : à son rôle dans la liste, et il nomme le projet.
    membres = {m["principal"]: m for m in client.get(f"/api/projets/{projet['id']}/membres",
                                                     headers=ADMIN).json()}
    assert (membres["marc"]["role"], membres["marc"]["acces_base"]) == ("membre", "aucun")
    assert projet["id"] in {p["id"] for p in client.get("/api/projets", headers=MARC).json()}
    # Rouvert : il lit et écrit.
    assert _regler(client, projet["id"], "marc", "defaut").status_code == 200
    assert _annoter(client, projet, MARC).status_code == 200


# --------------------------------------------------------------------------- #
# Groupes et comptes
# --------------------------------------------------------------------------- #
def test_la_ligne_d_un_groupe_vaut_pour_ses_membres(client, projet):
    assert _regler(client, projet["id"], "etudiants", "lecture", genre="groupe"
                   ).status_code == 200
    assert _niveau(client, EVE, projet["base"]) == "lecture"
    assert _annoter(client, projet, EVE).status_code == 404
    # Hors du groupe, rien ne change.
    assert _niveau(client, MARC, projet["base"]) == "ecriture"
    assert _niveau(client, HORS, projet["base"]) is None


def test_la_ligne_du_compte_prime_dans_les_deux_sens(client, projet):
    pid, base = projet["id"], projet["base"]
    # Le groupe en lecture, le compte par défaut (écriture) : il écrit.
    assert _regler(client, pid, "etudiants", "lecture", genre="groupe").status_code == 200
    assert _niveau(client, JULES, base) == "ecriture"
    assert _annoter(client, projet, JULES).status_code == 200
    # Le compte en lecture, le groupe en écriture : il n'écrit pas.
    assert _regler(client, pid, "etudiants", "ecriture", genre="groupe").status_code == 200
    assert _regler(client, pid, "jules", "lecture").status_code == 200
    assert _niveau(client, JULES, base) == "lecture"
    assert _annoter(client, projet, JULES, "non").status_code == 404
    # « Aucun » à son compte ferme, même quand son groupe écrit.
    assert _regler(client, pid, "jules", "aucun").status_code == 200
    assert _niveau(client, JULES, base) is None


def test_sans_ligne_a_son_login_la_plus_genereuse_de_ses_groupes(client, projet):
    pid, base = projet["id"], projet["base"]
    assert _membre(client, pid, "tuteurs", "membre", "groupe").status_code == 200
    assert _regler(client, pid, "etudiants", "lecture", genre="groupe").status_code == 200
    assert _regler(client, pid, "tuteurs", "aucun", genre="groupe").status_code == 200
    deux = {"Remote-User": "sam", "Remote-Groups": "etudiants,tuteurs"}
    assert _niveau(client, deux, base) == "lecture"
    assert _regler(client, pid, "tuteurs", "ecriture", genre="groupe").status_code == 200
    assert _niveau(client, deux, base) == "ecriture"


def test_le_role_reste_cumule(client, projet):
    """Membre par son compte, en « aucun », et responsable par un groupe : il reste
    responsable, donc propriétaire de la base — la primauté du compte ne vaut que pour le
    niveau de membre."""
    pid = projet["id"]
    assert _membre(client, pid, "chefs", "responsable", "groupe").status_code == 200
    assert _regler(client, pid, "marc", "aucun").status_code == 200
    chef = {"Remote-User": "marc", "Remote-Groups": "chefs"}
    assert _niveau(client, chef, projet["base"]) == "proprietaire"


def test_la_regle_ligne_par_ligne():
    """Table de vérité, à même les deux fonctions de la règle."""
    nl = autorisation.niveau_de_ligne
    assert [nl(None, "ecriture"), nl("defaut", "lecture"), nl(None, None)] == \
        ["ecriture", "lecture", None]
    assert [nl("lecture", "ecriture"), nl("ecriture", None), nl("aucun", "ecriture")] == \
        ["lecture", "ecriture", None]
    assert nl("proprietaire", "ecriture") == "lecture", "une valeur inconnue se dégrade"
    nb = autorisation.niveau_dans_la_base
    assert nb([], "ecriture") is None
    assert nb([("groupe", "lecture"), ("utilisateur", None)], "ecriture") == "ecriture"
    assert nb([("groupe", "ecriture"), ("utilisateur", "aucun")], "ecriture") is None
    assert nb([("groupe", "lecture"), ("groupe", "aucun")], "ecriture") == "lecture"


# --------------------------------------------------------------------------- #
# Le travail déjà fait
# --------------------------------------------------------------------------- #
def test_fermer_n_efface_ni_ne_change_rien_de_ce_qui_est_pose(client, projet, db_path):
    gid, version = _sql(db_path, "SELECT g.id, v.numero FROM grille g "
                                 "JOIN projet_grille pg ON pg.grille_id = g.id "
                                 "JOIN grille_version v ON v.id = pg.version_id "
                                 "WHERE g.projet_id = ? AND g.travail = 1",
                        (projet["id"],))[0].values()
    r = client.post("/api/releves", headers=MARC,
                    json={"region_id": projet["region"], "grille_id": gid, "version": version,
                          "nouvelle_entree": {"libelle": "ton : ironie"}})
    assert r.status_code == 201, r.text
    releve_id = r.json()["id"]
    assert _annoter(client, projet, MARC, "à revoir").status_code == 200
    r = client.post(f"/api/releves/{releve_id}/doutes", headers=MARC,
                    json={"texte": "ironie, ou sarcasme ?"})
    assert r.status_code == 201, r.text
    r = client.put(f"/api/regions/{projet['region']}/passes/{gid}", headers=MARC, json={})
    assert r.status_code == 200, r.text

    def lu(qui):
        rendu = client.get(f"/api/planches/{projet['planche']}/releves", headers=qui)
        assert rendu.status_code == 200, rendu.text
        return rendu.json()

    def releves(qui):
        return lu(qui)["releves"]
    avant, passes = releves(ADMIN), lu(ADMIN)["passes"]
    assert len(avant) == 1 and avant[0]["auteur"] == "marc"
    assert avant[0]["doute"] is not None and passes

    assert _regler(client, projet["id"], "marc", "lecture").status_code == 200
    assert releves(ADMIN) == avant and lu(ADMIN)["passes"] == passes
    assert lu(MARC)["passes"] == passes
    # Marc lit les mêmes relevés — même auteur, même état, mêmes causes —, et la page le
    # sait : il ne peut plus les modifier.
    sans = [{k: v for k, v in r.items() if k != "modifiable"} for r in releves(MARC)]
    assert sans == [{k: v for k, v in r.items() if k != "modifiable"} for r in avant]
    assert [r["modifiable"] for r in releves(MARC)] == [False]
    assert _sql(db_path, "SELECT note FROM annotations WHERE region_id = ?",
                (projet["region"],))[0]["note"] == "à revoir"

    assert _regler(client, projet["id"], "marc", "defaut").status_code == 200
    assert [r["modifiable"] for r in releves(MARC)] == [True]
    r = client.put(f"/api/releves/{avant[0]['id']}", headers=MARC,
                   json={"nouvelle_variante": "sarcasme",
                         "vu": {"variante_cle": avant[0]["variante_cle"]}})
    assert r.status_code == 200, r.text


# --------------------------------------------------------------------------- #
# Se lit et se règle là où l'on règle le projet
# --------------------------------------------------------------------------- #
def test_le_reglage_se_lit_et_s_ecrit_au_journal(client, projet, db_path):
    membres = client.get(f"/api/projets/{projet['id']}/membres", headers=ADMIN).json()
    assert {m["acces_base"] for m in membres} == {"defaut"}
    r = _regler(client, projet["id"], "marc", "lecture", qui={"Remote-User": "rita"})
    assert r.status_code == 200, r.text
    assert {m["principal"]: m["acces_base"] for m in r.json()}["marc"] == "lecture"
    assert _sql(db_path, "SELECT acces_base FROM projet_acces WHERE principal = 'marc'"
                )[0]["acces_base"] == "lecture"
    acte = _sql(db_path, "SELECT type, agent, avant, apres FROM evenement "
                         "WHERE cible_table = 'projet_acces' AND agent = 'rita'")
    assert len(acte) == 1 and acte[0]["type"] == "lien"
    assert '"acces_base": "defaut"' in acte[0]["avant"]
    assert '"acces_base": "lecture"' in acte[0]["apres"]
    # « Par défaut » s'écrit NULL, et le rôle changé sans le dire ne remet rien à zéro.
    assert _membre(client, projet["id"], "marc", "membre").status_code == 200
    assert _sql(db_path, "SELECT acces_base FROM projet_acces WHERE principal = 'marc'"
                )[0]["acces_base"] == "lecture"
    assert _regler(client, projet["id"], "marc", "defaut").status_code == 200
    assert _sql(db_path, "SELECT acces_base FROM projet_acces WHERE principal = 'marc'"
                )[0]["acces_base"] is None


def test_qui_ne_gere_pas_le_projet_ne_regle_rien(client, projet):
    assert _regler(client, projet["id"], "lea", "lecture", qui=MARC).status_code == 403
    assert _regler(client, projet["id"], "lea", "tout").status_code == 422


def test_qui_entre_de_la_base_dit_le_niveau_propre(client, projet):
    assert _regler(client, projet["id"], "marc", "lecture").status_code == 200
    assert _regler(client, projet["id"], "lea", "aucun").status_code == 200
    lignes = {(l["genre"], l["principal"]): l for l in client.get(
        f"/api/collections/{projet['base']}/acces-du-projet", headers=ADMIN).json()["lignes"]}
    assert (lignes["utilisateur", "marc"]["niveau"],
            lignes["utilisateur", "marc"]["acces_base"]) == ("lecture", "lecture")
    assert (lignes["utilisateur", "jules"]["niveau"],
            lignes["utilisateur", "jules"]["acces_base"]) == ("ecriture", "defaut")
    assert ("utilisateur", "lea") not in lignes
    assert lignes["utilisateur", "rita"]["niveau"] == "proprietaire"


def test_pas_de_reglage_dans_un_bac_a_sable(client, derriere_proxy, db_path):
    moi = {"Remote-User": "bac"}
    r = client.post("/api/bac-a-sable", headers=moi)
    assert r.status_code == 201, r.text
    pid = r.json()["id"]
    r = _regler(client, pid, "ami", "lecture", qui=moi)
    assert r.status_code == 422 and "bac à sable" in r.json()["detail"], r.text
    assert _regler(client, pid, "ami", None, qui=moi).status_code == 200
