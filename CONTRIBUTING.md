**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this calendar accurate. Corrections, dates that a
new norm created, changes published by a regulator and suggestions of
dates to add are welcome through
[GitHub Issues](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/issues)
or a pull request.

## Inclusion criteria

A date or a promotion rule enters the list only if all of this is true:

1. The date has **commercial use in Brazil** (retail, e-commerce or
   services plan campaigns around it).
2. The **rule that sets the date can be verified**: a fixed day, or a
   movable rule (Easter computation, n-th weekday of a month) that gives
   the same date for anyone who applies it.
3. Every norm is **read in an official source**: planalto.gov.br, the
   Diário Oficial da União, the Chamber of Deputies, the Senate, gov.br
   or the CONAR website.
4. A date that a **federal norm creates** comes with the link to the
   official text of that norm.

Blog posts, law firm articles, agency guides and course material are not
accepted as the source of a rule.

## How to suggest a change

Open an issue or a pull request with:

- the date or the promotion rule;
- the norm, the article and the link to the official text, or the rule
  that sets the date;
- what changed and since when (date of publication or of entry into
  force).

## Pull requests

1. Edit only `data/calendario.json`. The README tables, the CSVs and the
   `.ics` file are generated.
2. Write the rule of each date in the `calc` field. The script computes
   the date from it and checks the `date` written for the year.
3. Use a new kebab-case `id` for a new date or rule. Existing ids do not
   change.
4. Write every note in all three languages (`pt`, `en`, `es`), with no `|`
   character.
5. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the norm says, with the article. Mark any interpretation as
  this list's reading.
- Do not promise rankings, sales, AI citation or any other result.
- No affiliate, agency or consultant links.
- This list is not legal advice; notes should not read as if it were.
