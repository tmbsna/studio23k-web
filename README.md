# studio23k.eu

Nova stranica Studio23k na istom sustavu kao tmbingo.com: statički HTML, CSS i JS, bez builda, objava na Cloudflare Pages.

Studio23k je brend za EU i inozemno tržište (na engleskom). TMBingo by Studio23k je za Hrvatsku, na tmbingo.com.

## Struktura (od 30. 11. 2026. cijela stranica je na engleskom, za klijente iz EU-a i inozemstva)
Sve stranice generira `python3 izvor/build.py .` (tekstovi i cijene su u tom fajlu):
- `index.html` naslovna
- `services/` usluge (9), među njima `services/eu-ready-stores/` za kineske i druge brendove izvan EU-a (cijene u `EN_PRICES`)
- `work/` radovi
- `enquiry/` obrazac (Web3Forms) i `enquiry/thanks/`
- `assets/studio.css`, `assets/js/studio.js` zajednički stil i skripta
- `sitemap.xml`, `robots.txt`, `llms.txt` za Google i AI pretrage
- `_redirects` i `_headers` (Cloudflare Pages): stare hrvatske adrese (/usluge/, /upit/, /tmbingo/) vode na tmbingo.com, /radovi/ na /work/, /en/ na /services/eu-ready-stores/, plus stare WordPress adrese

Hrvatski klijenti idu na tmbingo.com (veći projekti: https://tmbingo.com/projekti-po-mjeri/). Stari HR generator je u povijesti gita.

## Objava
Cloudflare Pages projekt `studio23k-web` objavljuje granu `main` automatski (build command prazno, output `.`). Domena www.studio23k.eu ide preko CNAME u cPanelu.

## Lokalni pregled
```sh
python3 -m http.server 8000
```
