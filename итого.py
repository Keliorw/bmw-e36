"""Итог расходов по журналу работ: суммы по валютам и по категориям."""
import csv
from collections import defaultdict
from pathlib import Path

rows = list(csv.DictReader(Path(__file__).with_name("журнал-работ.csv").open(encoding="utf-8")))
by_cur = defaultdict(float)
by_cat = defaultdict(lambda: defaultdict(float))
by_type = defaultdict(lambda: defaultdict(float))
for r in rows:
    s = float((r["сумма"] or "0").replace(",", ".").replace(" ", ""))
    cur = r["валюта"] or "—"
    if s:
        by_cur[cur] += s
        by_cat[r["категория"]][cur] += s
        by_type[r.get("тип") or "—"][cur] += s

print(f"Записей в журнале: {len(rows)}")
if not by_cur:
    print("Потрачено: пока ничего не записано")
for cur, s in by_cur.items():
    print(f"Итого: {s:,.2f} {cur}".replace(",", " "))
for cat, sums in by_cat.items():
    print(f"  {cat}: " + ", ".join(f"{s:,.2f} {c}".replace(",", " ") for c, s in sums.items()))
print("По типу:")
for t, sums in by_type.items():
    print(f"  {t}: " + ", ".join(f"{s:,.2f} {c}".replace(",", " ") for c, s in sums.items()))
