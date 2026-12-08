# Entry rules and travel authorization fees for U.S., UK, Canadian, Australian and EU passports

What 22+ destinations require before you travel (visa, electronic travel authorization, nothing), maximum stays, passport validity rules and official fees, each row checked against the destination government's own pages.

- **Data:** [`data/entry-rules.csv`](data/entry-rules.csv) (one row per destination and passport) and [`data/travel-authorization-fees.csv`](data/travel-authorization-fees.csv) (one row per ETA, eVisa or entry system, with the official application URL and sources).
- **Home page, sources and change log:** https://tripplanclear.com/data/ and https://tripplanclear.com/changes/. The official pages behind every rule are monitored daily; when a rule changes, the site and these files change the same day.
- **Copy of:** https://tripplanclear.com/data/entry-rules.csv and https://tripplanclear.com/data/travel-authorization-fees.csv; `python sync.py` refreshes it.
- Check `last_checked` before relying on a row.

## How to cite

Trip Plan Clear, "Entry rules and travel authorization fees," https://tripplanclear.com/data/ (accessed <date>). Licensed CC BY 4.0.

Archived snapshots on Zenodo: [doi:10.5281/zenodo.24972322](https://doi.org/10.5281/zenodo.24972322) (all versions). Cite the DOI for a fixed copy; use the web page for the current data.

## License and limits

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit Trip Plan Clear and link to the home page above.
Rules change; the destination government's own page is the final word. Not legal or immigration advice. Errors: hello@tripplanclear.com.
