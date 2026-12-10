"""Ce que la v41 (AUTH-15, « fermer l'écriture d'un membre sur la base ») change à toute base
qui migre, pour les tests de migration des versions d'AVANT : ils migrent jusqu'à la version
courante, et comparent « avant » et « après » ligne à ligne. La v41 :

- pose une colonne sur `projet_acces` (`COLONNES_V41`, écrite ici à la main pour que ces
  tests ne soient pas le miroir d'une constante) : `acces_base`, NULL pour toute ligne —
  « par défaut », la position du projet.

Rien d'autre ne change : ni index, ni ligne. Ce que la v41 vaut est éprouvé par
`tests/test_migration_v41.py`, sur la vraie base v40."""

COLONNES_V41 = {"projet_acces": ("acces_base",)}


def sans_la_v41(table: str, ligne: dict) -> dict:
    """Une ligne lue APRÈS la migration, sans ce que la v41 y a posé."""
    return {k: v for k, v in ligne.items() if k not in COLONNES_V41.get(table, ())}
