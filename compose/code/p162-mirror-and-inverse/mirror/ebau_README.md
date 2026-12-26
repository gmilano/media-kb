Nearly a third of businesses in the EU, 32.5%, used artificial intelligence in 2026. A year earlier it was a fifth, and in 2021 one in 13. The figures cover businesses with ten or more staff in 34 European countries and leave out finance, farming, mining, health and education.

Updated annually.

## What stands out

- **The Netherlands and Denmark lead with 59%.** Romania is lowest in the EU with 12%. The Netherlands jumped from 33% to 59% in a single year, the biggest rise of any country.
- **Small firms are where large ones were five years ago.** 29% of firms with 10 to 49 staff use AI. For firms with 250 or more it was 28% in 2021 and is 71% now.
- **Software and IT service firms use it most, at 80%.** Transport and storage is lowest, at 22%.
- **Analysing text is the most common kind of AI, used by 21% of businesses.** Making pictures, video or sound is next at 19%. Only 2% use robots, drones or self-driving vehicles.

## Data

- `data/business-ai-use.csv`: share of businesses using AI, by country and year.
- `data/by-size.csv`: small, medium and large businesses.
- `data/by-industry.csv`: main industries, most of them since 2021, and finer ones for 2026.
- `data/by-kind.csv`: kinds of AI used.
- `data/by-purpose.csv`: what it is used for, such as marketing or accounting.

For people rather than businesses, see [generative AI use in Europe](https://datahub.io/core/generative-ai-use-europe).

## Caveats

- **Using AI can mean one tool in one office.** These are shares of firms, not of workers.
- **The question changed in 2025.** It added making pictures, video or sound, began to mention generative AI, and named writing computer code as one use. It was the same in 2025 and 2026. The new wording may have added some users, but the added kind can't explain the rise since 2021: 23% of businesses used two or more kinds in 2026, three times the share using any at all in 2021.
- **The survey didn't ask about AI in 2022.**
- **What AI is used for covers fewer countries in 2026.** Nine EU countries, including France, Italy and Denmark, have no figures, so don't compare that EU average with earlier years.
- **Industry figures for 2021 to 2025 are Eurostat's estimates**, made to fit a new classification.
- **Some figures are shaky or missing.** See the `status` column. The Dutch method changed in 2025, so compare 2025 with 2026 but not with earlier years. France and Sweden have a break in 2023. Denmark's fall from 24% in 2021 to 15% in 2023 is not explained.

## Source and licence

Source: Eurostat, survey of ICT use in enterprises, tables on AI by [kind and size](https://doi.org/10.2908/ISOC_E_AITS), [industry](https://doi.org/10.2908/ISOC_E_AITN) and [purpose](https://doi.org/10.2908/ISOC_E_AIPS), last updated 15 December 2026, accessed 23 December 2026. See [how the survey works](https://ec.europa.eu/eurostat/cache/metadata/en/isoc_e_esms.htm). DataHub renamed the groups; Eurostat is not responsible for this version.

Licence: CC BY 4.0. Eurostat's [copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) allows reuse if the source is credited. Commercial reuse is limited to EU, EFTA and candidate countries, the only ones here.

## Upkeep

Living: a [monthly job](https://github.com/datasets/europe-business-ai-use/blob/main/.github/workflows/update.yml) checks Eurostat, which adds a year each December or January. The 2027 figures are due in December 2027.
