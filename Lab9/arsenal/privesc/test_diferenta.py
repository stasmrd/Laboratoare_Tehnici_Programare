#B4
def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}

#Am folosit: pytest -q test_diferenta.py
