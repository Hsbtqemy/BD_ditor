"""AUTH-15, « fermer l'écriture d'un membre sur la base » — la migration v41, sur une VRAIE
base v40.

La règle de Hugo (2026-10-16, `CLAUDE.md` § Schéma & migrations) : une migration se vérifie
sur une base de la version précédente qui a VÉCU. `tests/bases/v40-a7685a0.sql` est faite par
le code de la production (`a7685a0`, la tête de `main` avant la v41), ses routes sous trois
comptes : elle porte des lignes de membre de toutes les sortes — comptes et groupes, membres
et responsables, invités de bac à sable — et des bases dans les trois positions : ouverte, en
lecture (« Étude lue », posée pour ce test), protégée.

Ce que la v41 fait : une colonne sur `projet_acces`, `acces_base`, NULL — « par défaut » —
pour toute ligne. Rien d'autre ne change, et c'est ce qui compte : la portée de chaque
membre dans la base de son projet est celle que la v40 lui donnait, la position du projet.
"""
import json
import sqlite3
from pathlib import Path

import pytest

import autorisation
import database
import main
import migration_v41

BASE_V40 = Path(__file__).resolve().parent / "bases" / "v40-a7685a0.sql"


def _sql(db, q, p=()):
    c = sqlite3.connect(db)
    c.row_factory = sqlite3.Row
    try:
        r = [dict(x) for x in c.execute(q, p)]
        c.commit()
        return r
    finally:
        c.close()


def _faits() -> dict:
    faits = {}
    for ligne in BASE_V40.read_text(encoding="utf-8").splitlines():
        if not ligne.startswith("--"):
            break
        if ligne.startswith("--   ") and " : " in ligne:
            cle, val = ligne[5:].split(" : ", 1)
            faits[cle] = json.loads(val)
    return faits


@pytest.fixture
def vraie_v40(tmp_path, monkeypatch):
    """`tests/bases/v40-a7685a0.sql`, chargée dans une base du test ; les dossiers d'images
    sont ceux du test, vides."""
    from pipeline import ingest
    db = tmp_path / "vraie.sqlite"
    c = sqlite3.connect(db)
    c.executescript(BASE_V40.read_text(encoding="utf-8"))
    c.close()
    monkeypatch.setattr(database, "DB_PATH", db)
    monkeypatch.setattr(main, "DATA_DIR", tmp_path)
    monkeypatch.setattr(ingest, "CORPUS_DIR", tmp_path / "corpus")
    monkeypatch.setattr(ingest, "DERIVATIVES_DIR", tmp_path / "derivatives")
    return db


def _tables(db):
    return [r["name"] for r in _sql(db, "SELECT name FROM sqlite_master WHERE type = 'table' "
                                        "AND name NOT LIKE 'sqlite_%' "
                                        "AND name NOT LIKE 'recherche_%' ORDER BY name")]


def _lignes(db, t):
    return sorted(json.dumps(migration_v41.sans_la_v41(t, r), sort_keys=True,
                             ensure_ascii=False) for r in _sql(db, f'SELECT * FROM "{t}"'))


def _etat(db):
    return {"lignes": {t: _lignes(db, t) for t in _tables(db)},
            "seq": _sql(db, "SELECT name, seq FROM sqlite_sequence ORDER BY name"),
            "index": sorted(r["name"] for r in _sql(
                db, "SELECT name FROM sqlite_master WHERE type = 'index' AND sql IS NOT NULL"))}


def test_la_base_chargee_est_bien_une_v40_qui_a_vecu(vraie_v40):
    """Le décor d'abord : sans lui, le test suivant passerait sur une base vide."""
    f = _faits()
    assert _sql(vraie_v40, "PRAGMA user_version")[0]["user_version"] == 40
    cols = [c["name"] for c in _sql(vraie_v40, "PRAGMA table_info(projet_acces)")]
    assert "acces_base" not in cols
    assert f["bases_par_position"] == {"ecriture": 3, "lecture": 1, "protégée": 2}
    assert set(f["projet_acces_par_sorte"]) == {
        "membre · groupe", "membre · utilisateur", "responsable · groupe",
        "responsable · utilisateur"}


def test_une_vraie_base_v40_migre_sans_rien_perdre(vraie_v40):
    avant = _etat(vraie_v40)
    database.init_db()
    assert _sql(vraie_v40, "PRAGMA user_version")[0]["user_version"] == database.SCHEMA_VERSION
    assert database.SCHEMA_VERSION >= 41
    # 1. La colonne, la dernière, NULL partout : « par défaut ».
    cols = [c["name"] for c in _sql(vraie_v40, "PRAGMA table_info(projet_acces)")]
    assert cols[-1] == "acces_base"
    assert {r["acces_base"] for r in _sql(vraie_v40, "SELECT acces_base FROM projet_acces")} \
        == {None}
    # 2. Le reste, ligne pour ligne, compteurs et index compris.
    assert _etat(vraie_v40) == avant
    # 3. Rejouée, elle ne fait rien.
    database.init_db()
    assert _etat(vraie_v40) == avant


class _Requete:
    def __init__(self, login, groupes=""):
        self.headers = {"Remote-User": login, "Remote-Groups": groupes}


def test_la_portee_de_chaque_membre_dans_la_base_ne_change_pas(vraie_v40, monkeypatch):
    """Après la migration, chaque ligne de membre d'un projet ordinaire ouvre la base au
    niveau que la v40 lui donnait — la position du projet, propriétaire pour un responsable
    —, lu sur une PORTÉE résolue, ligne par ligne (un groupe par un compte qui n'est que de
    lui)."""
    monkeypatch.setattr(autorisation, "AUTH_PROXY", True)
    attendu = {}
    for r in _sql(vraie_v40,
                  "SELECT pa.genre, pa.principal, pa.role, c.id AS base, c.acces_membres "
                  "FROM projet_acces pa JOIN projet p ON p.id = pa.projet_id "
                  "JOIN collection c ON c.projet_id = p.id AND c.base = 1 "
                  "WHERE p.bac_a_sable_de IS NULL AND p.jeu = 0"):
        niveau = ("proprietaire" if r["role"] == "responsable" else r["acces_membres"])
        attendu[r["genre"], r["principal"], r["base"]] = niveau
    assert {"ecriture", "lecture", None, "proprietaire"} <= set(attendu.values())
    database.init_db()
    conn = database.get_connection()
    try:
        for (genre, principal, base), niveau in attendu.items():
            req = (_Requete(principal) if genre == "utilisateur"
                   else _Requete("compte-du-groupe", principal))
            p = autorisation.resoudre(conn, req)
            if niveau == "proprietaire":
                assert p.peut_administrer(base), (principal, base)
            elif niveau == "ecriture":
                assert p.peut_ecrire(base) and not p.peut_administrer(base), (principal, base)
            elif niveau == "lecture":
                assert p.peut_lire(base) and not p.peut_ecrire(base), (principal, base)
            elif base in p.lecture:
                # Une base protégée : le membre n'y entre que par une ligne « Entrés ici »,
                # qui ne vient pas de la v41.
                assert _sql(database.DB_PATH,
                            "SELECT 1 FROM collection_acces WHERE collection_id = ? "
                            "AND genre = ? AND principal = ?", (base, genre, principal)), \
                    (principal, base)
    finally:
        conn.close()
