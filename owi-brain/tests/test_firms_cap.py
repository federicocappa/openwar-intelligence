"""Test del tetto FIRMS stratificato per teatro (19/11/2026), senza rete. Uso: python tests/test_firms_cap.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import aux  # noqa: E402

big = [dict(zone="sudan", frp=1000.0 - i * 0.1) for i in range(3000)]
small = [dict(zone="ukraine", frp=5.0) for _ in range(27)] + [dict(zone="gaza", frp=8.0) for _ in range(227)]
pts = sorted(big + small, key=lambda p: -p["frp"])
old = pts[:2500]
assert sum(p["zone"] == "ukraine" for p in old) == 0, "premessa: il tetto globale svuota l'Ucraina"
new = aux._firms_cap(pts, cap=2500, per_zone=150)
cnt = lambda z: sum(p["zone"] == z for p in new)
assert len(new) == 2500, len(new)
assert cnt("ukraine") == 27 and cnt("gaza") == 150, (cnt("ukraine"), cnt("gaza"))
assert cnt("sudan") == 2500 - 27 - 150
assert all(new[i]["frp"] >= new[i + 1]["frp"] for i in range(len(new) - 1)), "ordine FRP"
assert aux._firms_cap(pts[:100], cap=2500) == pts[:100], "sotto il tetto non cambia nulla"
print("OK: tetto FIRMS stratificato")
