# Cum s-a făcut harta de relief (`relief/`)

1. Se descarcă plăcile de altitudine Mapzen Terrain Tiles, nivel 5 (32x32 plăci, ~64 MB):
   `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/5/{x}/{y}.png` în `/tmp/terr/5/{x}_{y}.png`.
2. `make.py` le lipește și le trece în proiecție echirectangulară (8192x4096 altitudini).
3. `shade.py` face umbrirea reliefului și culorile pe altitudine; Groenlanda și Antarctica sunt gheață
   (conturul Groenlandei din world-atlas, în `/tmp/wa/ice.json`). Scrie:
   - `base.webp` – 2048x1024, tot globul (~120 KB), se încarcă mereu;
   - `t/x_y.webp` – 8x4 bucăți de 1024x1024 (45°x45°), doar cele cu uscat; se încarcă doar la zoom, doar cele văzute.

Marea din imagini e colorată ca uscatul jos: pe glob relieful se vede doar prin conturul vectorial al uscatului.
