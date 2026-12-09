"""PERF-1 : la lecture groupée des doubles (`grille_import.Doubles`) répond, pour toute paire
d'entrées, ce que `_fusion_en_double` répond paire par paire.

`_fusion_en_double` reste la règle du REFUS d'une fusion ; `Doubles` ne sert qu'à dire au
formulaire où une fusion serait acceptée (`fusionner_dans`), sans une requête par paire.
Deux écritures d'une même règle finissent par se contredire : ce test les tient ensemble,
sur des relevés tirés au hasard — des cibles de région et de surface aux mêmes numéros, des
variantes, des relevés sur des mots, et d'autres versions et grilles qui ne doivent rien
compter."""
import random
import sqlite3

import pytest

import grille_import

GRILLE, VERSION = 1, 10
ENTREES = ["a", "b", "c", "d", "e"]


def _base(graine: int) -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.executescript(
        "CREATE TABLE releve (id INTEGER PRIMARY KEY, region_id INTEGER, planche_id INTEGER,"
        " grille_id INTEGER NOT NULL, version_id INTEGER NOT NULL, entree_cle TEXT NOT NULL,"
        " variante_cle TEXT);"
        "CREATE TABLE releve_mot (releve_id INTEGER NOT NULL, position INTEGER NOT NULL,"
        " forme TEXT NOT NULL);")
    hasard = random.Random(graine)
    for _ in range(hasard.randint(5, 40)):
        n = hasard.randint(1, 4)
        region, planche = (n, None) if hasard.random() < 0.7 else (None, n)
        grille, version = hasard.choice([(GRILLE, VERSION)] * 6 + [(GRILLE, 11), (2, 20)])
        cur = conn.execute(
            "INSERT INTO releve (region_id, planche_id, grille_id, version_id, entree_cle,"
            " variante_cle) VALUES (?, ?, ?, ?, ?, ?)",
            (region, planche, grille, version, hasard.choice(ENTREES),
             hasard.choice([None, "x", "y"])))
        if hasard.random() < 0.2:
            conn.execute("INSERT INTO releve_mot VALUES (?, 0, 'mot')", (cur.lastrowid,))
    return conn


@pytest.mark.parametrize("graine", range(60))
def test_les_doubles_groupes_repondent_comme_la_regle(graine):
    conn = _base(graine)
    doubles = grille_import.Doubles(conn, GRILLE, VERSION)
    for de in ENTREES:
        for dans in ENTREES:
            if de == dans:
                continue
            for une in (True, False):
                attendu = grille_import._fusion_en_double(conn, GRILLE, VERSION, de, dans,
                                                          une=une)
                assert doubles.en_double(de, dans, une=une) == attendu, (de, dans, une)


def test_le_tirage_rencontre_les_deux_reponses():
    """Sans quoi l'accord ci-dessus passerait sur des bases où rien n'est jamais en double,
    ou tout l'est."""
    vus = set()
    for graine in range(60):
        conn = _base(graine)
        for de in ENTREES:
            for dans in ENTREES:
                if de != dans:
                    for une in (True, False):
                        vus.add((une, grille_import._fusion_en_double(
                            conn, GRILLE, VERSION, de, dans, une=une)))
    assert vus == {(True, True), (True, False), (False, True), (False, False)}
