# Provenance

Retrieved 23 December 2026, User-Agent `DataHub (+https://datahub.io)`. No key or login. Eurostat's last update: 15 December 2026.

| File | URL | sha256 |
| --- | --- | --- |
| isoc_e_aits.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_e_aits/A.10-49+50-249+GE10+GE250.C10-T951_X_L..PC_ENT.?format=SDMX-CSV | eb5683404aaf9a26e59d418c54fba581f92e1bcc793d2b15d337d083f8691e71 |
| isoc_e_aitn.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_e_aitn/A.GE10..ANY.PC_ENT.?format=SDMX-CSV | 9ca5ed4bc138a3143e9d8d6c21b3294434592af9d857fcd3e8f2badd761c54aa |
| isoc_e_aips.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/isoc_e_aips/A.GE10.C10-T951_X_L..PC_ENT+PC_ENT_AI_TANY.?format=SDMX-CSV | 388d0f15bd9e2cb843f7dc1569a9314a86ec9471bc9a2702de3c55db44655745 |

robots.txt (https://ec.europa.eu/robots.txt) does not bar /eurostat/api/ or /eurostat/cache/.

Terms: https://ec.europa.eu/eurostat/web/main/help/copyright-notice. "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." Editorial content is under CC BY 4.0. Not reusable commercially: "Data for countries other than: Member States of the European Union (EU); Member States of the European Free Trade Association (EFTA); official EU acceding and candidate countries." The tables hold no such country today; scripts/build.py leaves out any that appears.

Left out: the euro area average (its membership changes from year to year), firms of 10 to 249 staff (small plus medium), and percentages of businesses with internet access.

## New tables in December 2026

Eurostat's note of 10 December 2026 (https://ec.europa.eu/eurostat/databrowser-backend/api/public/explanatory-notes/get/Info_note_ISOC_ENT_20261215.pdf): from 15 December 2026 the old tables, isoc_eb_ai and isoc_eb_ain2, are archived with data up to 2025, and new ones carry 2026 under NACE Rev. 2.1, with "estimated figures for the period 2021-2025" for selected breakdowns. Totals by country for 2021 to 2025 are the same in both, except that the new tables round to one decimal. That is why Eurostat's December 2025 news said 20.0% for 2025 and 7.7% for 2021 and the new table gives 19.9 and 7.6. Only the industry figures carry the "estimated" flag.

## What makes the years comparable

From the model questionnaires (https://circabc.europa.eu, "Eurostat model questionnaires", ICT-ENT 2021 V1.2, 2023 V1.2, 2024 V1.4, 2025 V1.5, 2026 V1.1):

- 2021, 2023, 2024: seven kinds of AI, nearly the same wording. 2022: no question on AI.
- 2025: an eighth kind, "generating pictures, videos, sound/audio"; "programming codes" added to the kind that generates text or speech; the introduction now lists "systems that create content (generative AI)". 2026: same question and introduction as 2025.
- A test of the added kind: a firm using two or more kinds uses at least one of the original seven. In the EU 22.6% used two or more in 2026, against 7.6% using any in 2021.
- What AI is used for: four purposes in this data for 2021 and seven from 2023. In 2026 the question was optional; Czechia, Denmark, Estonia, France, Italy, Latvia, Lithuania, Malta and Romania have no figures, nor do Moldova, Montenegro and Serbia.

Breaks (Eurostat's footnotes): Netherlands 2025, "improvement of imputation method"; France 2023, change of statistical unit from legal unit to enterprise. Sweden 2023 is flagged in the data.

Coverage: NACE Rev. 2.1 sections C to O without L (finance), plus T95.1 (computer repair). About 1.55 million EU enterprises with ten or more staff, 173,000 surveyed in 2026.

North Macedonia has figures for some 2021 splits only; its total is confidential.
