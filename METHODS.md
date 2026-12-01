# Technical notes
- Annual/monthly/market data: 2025 Ministry report, tables 2–3. 2024 market figures are rounded to thousands; calculated growth may differ slightly from official percentages.
- Market means country of residence. Overnight tourist trips include visits for leisure, business and visiting friends/relatives, including Polish nationals residing abroad. Same-day visitors excluded.
- `latest_2026.csv`: POT/GUS releases; accommodation arrivals are not the same population as total international overnight trips. Rounded values; no extrapolation between series.
- `profile.csv`: Ministry tables 4, 7–9. Selected categories only for purpose and accommodation; spending and organization cover all categories subject to rounding.
- `spending.csv`: Ministry figure 3; excludes resale goods. Overseas and Scandinavia are group averages and not individual-market spending. Estimated aggregate multiplies rounded average by annual trips; no separate official total is asserted.
- 2027 scenarios: 22.8m × (1+g), g=0%, 5%, 10%; analyst-selected assumptions, not estimated probabilities or validated forecasts. 2026 base is conditional ministry projection.
- Sources: https://www.gov.pl/attachment/b13bb02b-944f-4de5-991b-ecc0d3ee3aa7 ; https://www.pot.gov.pl/pl/pcb/news-pl/wakacje-2026-polska-turystyka-rosnie-trzy-razy-szybciej-niz-unijna-srednia/ ; https://new.stat.gov.pl/informacje-prasowe/polska-przezywa-turystyczny-boom-rekord-padl-nie-tylko-w-wakacje ; https://www.gov.pl/web/sport/dobre-perspektywy-dla-polskiej-turystyki-w-2026-r
- Static transcribed snapshots. No live API. No country-by-month cross-tab or individual business revenue data; recommendations require A/B tests.
