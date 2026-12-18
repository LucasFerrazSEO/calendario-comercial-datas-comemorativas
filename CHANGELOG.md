# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for note, article or link
fixes, minor for new dates, rules or a new calendar year, major for
changed ids or file formats.

## [1.0.0] - 2026-12-18

### Added

- Brazilian commercial calendar for 2027 with 15 dates (New Year's Day,
  Carnival, International Women's Day, Consumer Day, Easter, Mother's
  Day, Valentine's Day on 12 June, June festivals, Grandparents' Day,
  Father's Day, Customer Day, Children's Day, Black Friday, Cyber Monday
  and Christmas), each with the rule that sets the date, the 2027 date
  and weekday, the basis (federal norm, convention or religious
  calendar), whether it is a national holiday, the official source,
  points of attention and practical notes for content and SEO in
  Portuguese, English and Spanish.
- 17 promotion rules (Consumer Protection Code, e-commerce decree, price
  display, prize promotions and the SPA, CONAR, advertising to children,
  Digital Child Statute, LGPD and Senacon guidance) with article and
  official link.
- A list of items evaluated and left out, with the reason.
- `data/calendario.json` as the single source; `data/datas.csv`,
  `data/regras.csv` and `data/calendario-2027.ics` generated from it;
  `scripts/build.py`, which recomputes every date from its rule, validates
  the data, writes the tables of the three READMEs and prints the dates of
  any other year with `--year`.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
