# Poland inbound tourism | Turystyka przyjazdowa do Polski

**[Business brief (PDF, one page)](reports/poland-tourism-business-brief.pdf)**

**Update / Aktualizacja: 2 December 2026**

| Indicator / Wskaźnik | Result / Wynik |
|---|---:|
| 2025 international overnight tourist trips | **21.41m (+8.6%)** |
| H1 2026 foreign accommodation arrivals | **4.2m (+10.5%)** |
| Jul–Aug 2026 foreign accommodation arrivals | **2.2m (+5.7%)** |

**Latest official update (30 November 2026):** combined domestic and inbound tourism expenditure was estimated at PLN 96bn for January–August 2026 (+8.9% YoY); this is not inbound-only spending. The ministry reports +8.5% inbound growth for 2025 in its November summary; this project uses the detailed April table (+8.6%). [Source](https://www.gov.pl/web/sport/turystyka-jako-sila-rozwoju-gospodarczego-polski).

Different statistical populations: overnight trips include private stays; accommodation statistics cover surveyed establishments.

## 01 Market growth / Wzrost rynku

| Market / Rynek | 2025 trips | Extra trips vs 2024 |
|---|---:|---:|
| Germany | 6.735m | +481k |
| United Kingdom | 1.229m | +143k |
| Ukraine | 3.740m | +130k |
| Italy | 0.687m | +117k |
| Czechia | 0.627m | +96k |

Germany and Ukraine represent 48.9% of trips. Germany leads absolute growth. Test UK, Italy and Czechia acquisition campaigns; do not interpret all trips as hotel customers.

![Largest source-market increases](growth.svg)

## 02 Seasonality / Sezonowość

![Monthly international overnight tourist arrivals](monthly.svg)

June–September account for 41.7% of annual trips. July–August account for 22.9% of annual overnight trips. August demand is 1.92 times February demand. In summer 2026, foreign accommodation nights rose 8.4%, ahead of arrivals (+5.7%).

## 03 Customer value / Wartość klienta

![Average spending per international trip](spending.svg)

Average spending in Poland, excluding resale goods: USD 439 per trip (2025). Selected overseas markets average USD 1,324 as a group, not each country. Approximate total: USD 9.40bn (21.414m × USD 439, not an official aggregate).

38.3% used hotels/motels/inns; 43.3% stayed with friends or family. Leisure accounts for 26.4% of trips; 79.5% organize their trips independently.

## 04 2027 planning scenarios / Scenariusze na 2027

| Assumed growth from 2026 ministry scenario | 2027 trips |
|---|---:|
| 0% | 22.80m |
| +5% | 23.94m |
| +10% | 25.08m |

Illustrative scenarios only, based on the ministry's conditional 2026 outlook of 22.8m, published 30 June 2026. Neither a final 2026 result nor a validated 2027 forecast.

## 05 Business actions / Rekomendacje

| Business | Action to test | KPI |
|---|---|---|
| Hotels | German and English landing pages; shoulder-season offers | Direct booking rate, RevPAR |
| Tour operators | English-language short tours and modular experiences | Conversion, contribution margin |
| Restaurants & retail | Multilingual menus and local-product offers | Spend per customer |

H1 2026 foreign accommodation arrivals grew faster than domestic arrivals (10.5% vs 6.4%). Nearly 60% of foreign summer accommodation arrivals concentrated in Mazowieckie, Małopolskie and Zachodniopomorskie.

## Data & methods / Dane i metody

[Technical notes](METHODS.md) · [Python](analyse.py) · [Monthly](monthly.csv) · [Markets](markets.csv) · [2026 accommodation](latest_2026.csv) · [Spending](spending.csv) · [Visitor profile](profile.csv)

Run `python analyse.py`. Sources: [Ministry annual report](https://www.gov.pl/attachment/b13bb02b-944f-4de5-991b-ecc0d3ee3aa7), [POT](https://www.pot.gov.pl/pl/pcb/news-pl/wakacje-2026-polska-turystyka-rosnie-trzy-razy-szybciej-niz-unijna-srednia/), [GUS](https://new.stat.gov.pl/informacje-prasowe/polska-przezywa-turystyczny-boom-rekord-padl-nie-tylko-w-wakacje), [Ministry 2026 outlook](https://www.gov.pl/web/sport/dobre-perspektywy-dla-polskiej-turystyki-w-2026-r). Independent research; not a company-specific revenue forecast.
