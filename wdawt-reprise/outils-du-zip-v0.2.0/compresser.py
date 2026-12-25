"""Allège les captures sans changer un pixel. Facultatif : pip install pyoxipng."""
from concurrent.futures import ThreadPoolExecutor
from chemins import SORTIE as D
try:
    import oxipng
except ImportError:
    raise SystemExit("pyoxipng n'est pas installé : les captures restent telles quelles.")
L = [*D.glob("screens/*.png"), *D.glob("later/*.png")]; avant = sum(p.stat().st_size for p in L)
with ThreadPoolExecutor() as x: list(x.map(lambda p: oxipng.optimize(p, level=3, strip=oxipng.StripChunks.safe()), L))
print(len(L), "images,", avant // 1000, "->", sum(p.stat().st_size for p in L) // 1000, "ko")
