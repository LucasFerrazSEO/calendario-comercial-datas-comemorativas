"""Build and validate the Brazilian commercial calendar.

Reads data/calendario.json (the only source of truth) and:

- validates every date and rule (unique id, required fields, notes in
  three languages, links that start with https);
- recomputes each date for the calendar year from its rule (fixed day,
  Easter offset or n-th weekday of a month) and fails if the date written
  in the JSON differs from the computed one;
- writes data/datas.csv (one row per date), data/regras.csv (one row per
  promotion rule) and data/calendario-{year}.ics (all-day events);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py              # validate and write
    python scripts/build.py --check      # validate and fail if anything is out of date
    python scripts/build.py --year 2028  # print the dates of another year (writes nothing)

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "calendario.json"
DATES_CSV = ROOT / "data" / "datas.csv"
RULES_CSV = ROOT / "data" / "regras.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")

WEEKDAYS = {
    "en": ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"),
    "pt": ("segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"),
    "es": ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"),
}
KIND = {
    "fixed": {"en": "Fixed", "pt": "Fixa", "es": "Fija"},
    "movable": {"en": "Movable", "pt": "Móvel", "es": "Móvil"},
}
HOLIDAY = {
    "national": {"en": "National holiday", "pt": "Feriado nacional", "es": "Feriado nacional"},
    "optional": {"en": "Optional day off (federal)", "pt": "Ponto facultativo (federal)", "es": "Día opcional (federal)"},
    "no": {"en": "No", "pt": "Não", "es": "No"},
}
BASIS = {
    "law": {"en": "Federal norm", "pt": "Norma federal", "es": "Norma federal"},
    "convention": {"en": "Commercial convention", "pt": "Convenção comercial", "es": "Convención comercial"},
    "religious": {"en": "Religious calendar", "pt": "Calendário religioso", "es": "Calendario religioso"},
    "international": {"en": "International date", "pt": "Data internacional", "es": "Fecha internacional"},
}
RULE_KIND = {
    "law": {"en": "Law", "pt": "Lei", "es": "Ley"},
    "self": {"en": "Self-regulation", "pt": "Autorregulação", "es": "Autorregulación"},
    "guidance": {"en": "Official guidance", "pt": "Orientação oficial", "es": "Orientación oficial"},
}
REQUIRED = ("id", "name", "kind", "calc", "date", "basis", "holiday", "how", "official",
            "rules", "notes", "seo_notes", "checked")

HEAD = {
    "dates": {
        "en": "| Date | {y} | Weekday | Type | Rule | Basis | Holiday |",
        "pt": "| Data | {y} | Dia da semana | Tipo | Regra | Base | Feriado |",
        "es": "| Fecha | {y} | Día de la semana | Tipo | Regla | Base | Feriado |",
    },
    "rules": {
        "en": "| Id | Rule | Type | Source | What it requires |",
        "pt": "| Id | Regra | Tipo | Fonte | O que exige |",
        "es": "| Id | Regla | Tipo | Fuente | Qué exige |",
    },
    "official": {"en": "Official source", "pt": "Fonte oficial", "es": "Fuente oficial"},
    "no_official": {"en": "none; no federal norm creates this date", "pt": "nenhuma; não há norma federal que crie esta data",
                    "es": "ninguna; no hay norma federal que cree esta fecha"},
    "how": {"en": "How to calculate", "pt": "Como calcular", "es": "Cómo calcular"},
    "applies": {"en": "Promotion rules that apply", "pt": "Regras de promoção que se aplicam",
                "es": "Reglas de promoción que se aplican"},
    "notes": {"en": "What to watch in this date", "pt": "Pontos de atenção da data",
              "es": "Puntos de atención de la fecha"},
    "seo": {"en": "In practice for content and SEO", "pt": "Na prática, para conteúdo e SEO",
            "es": "En la práctica, para contenido y SEO"},
    "checked": {"en": "Checked on", "pt": "Conferido em", "es": "Verificado el"},
    "excluded": {
        "en": "| Item | Why it is not in the list |",
        "pt": "| Item | Por que ficou de fora |",
        "es": "| Ítem | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict) -> None:
    if not isinstance(obj, dict):
        fail(f"{where}: expected an object with pt, en and es")
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def slug(text: str) -> str:
    """Anchor GitHub generates for a heading."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def easter(year: int) -> date:
    """Gregorian Easter Sunday (anonymous Gregorian algorithm)."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month, day = divmod(h + l - 7 * m + 114, 31)
    return date(year, month, day + 1)


def nth_weekday(year: int, month: int, n: int, weekday: int) -> date:
    """n-th weekday (0 = Monday) of a month."""
    first = date(year, month, 1)
    return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))


def compute(calc: dict, year: int) -> date:
    kind = calc.get("type")
    offset = timedelta(days=calc.get("offset", 0))
    if kind == "fixed":
        return date(year, calc["month"], calc["day"]) + offset
    if kind == "easter":
        return easter(year) + offset
    if kind == "nth":
        return nth_weekday(year, calc["month"], calc["n"], calc["weekday"]) + offset
    fail(f"unknown calc type {kind!r}")
    raise SystemExit  # for type checkers


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    year = data["year"]
    rule_ids: set[str] = set()
    for r in data["rules"]:
        rid = r.get("id", "?")
        for key in ("id", "name", "kind", "source", "url", "ref", "requires"):
            if key not in r:
                fail(f"rule {rid}: missing field {key}")
        if rid in rule_ids:
            fail(f"duplicate rule id {rid}")
        rule_ids.add(rid)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", rid):
            fail(f"rule {rid}: id must be kebab-case")
        if r["kind"] not in RULE_KIND:
            fail(f"rule {rid}: kind {r['kind']!r} not in {sorted(RULE_KIND)}")
        if not r["url"].startswith("https://"):
            fail(f"rule {rid}: url must start with https://")
        for key in ("source", "ref"):
            if "|" in r[key]:
                fail(f"rule {rid}: {key} contains a pipe")
        check_text(f"rule {rid} name", r["name"])
        check_text(f"rule {rid} requires", r["requires"])
    seen: set[str] = set()
    anchors: dict[str, set[str]] = {lang: set() for lang in LANGS}
    previous = None
    for d in data["dates"]:
        did = d.get("id", "?")
        for key in REQUIRED:
            if key not in d:
                fail(f"{did}: missing field {key}")
        if did in seen:
            fail(f"duplicate id {did}")
        seen.add(did)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", did):
            fail(f"{did}: id must be kebab-case")
        check_text(f"{did} name", d["name"])
        check_text(f"{did} how", d["how"])
        for lang in LANGS:
            a = slug(d["name"][lang])
            if a in anchors[lang]:
                fail(f"{did}: duplicate heading in {lang}")
            anchors[lang].add(a)
        if d["kind"] not in KIND:
            fail(f"{did}: kind {d['kind']!r} not in {sorted(KIND)}")
        if (d["kind"] == "fixed") != (d["calc"].get("type") == "fixed" and not d["calc"].get("offset")):
            fail(f"{did}: kind and calc disagree")
        if d["basis"] not in BASIS:
            fail(f"{did}: basis {d['basis']!r} not in {sorted(BASIS)}")
        if d["holiday"] not in HOLIDAY:
            fail(f"{did}: holiday {d['holiday']!r} not in {sorted(HOLIDAY)}")
        computed = compute(d["calc"], year)
        if d["date"] != computed.isoformat():
            fail(f"{did}: date {d['date']} differs from the rule, which gives {computed.isoformat()}")
        if previous and d["date"] < previous:
            fail(f"{did}: dates must be in calendar order")
        previous = d["date"]
        if d["basis"] == "law" and not d["official"]:
            fail(f"{did}: a date based on a federal norm needs its official source")
        for o in d["official"]:
            for key in ("title", "url"):
                if key not in o:
                    fail(f"{did}: official source missing field {key}")
            if not o["url"].startswith("https://"):
                fail(f"{did}: official url must start with https://")
            if "|" in o["title"]:
                fail(f"{did}: official title contains a pipe")
        for rid in d["rules"]:
            if rid not in rule_ids:
                fail(f"{did}: rule {rid!r} not declared")
        for i, note in enumerate(d["notes"]):
            check_text(f"{did} note {i + 1}", note)
        if not d["seo_notes"]:
            fail(f"{did}: at least one SEO note is required")
        for i, note in enumerate(d["seo_notes"]):
            check_text(f"{did} seo note {i + 1}", note)
    for e in data["excluded"]:
        if "|" in e["name"]:
            fail(f"excluded {e['name']}: name contains a pipe")
        check_text(f"excluded {e['name']}", e["reason"])
    return data


def build_dates_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "date_pt", "date_en", "date_es", f"date_{data['year']}", "weekday", "kind", "basis",
                "holiday", "how_pt", "how_en", "how_es", "official", "rules", "checked"])
    for d in data["dates"]:
        wd = date.fromisoformat(d["date"]).weekday()
        w.writerow([d["id"], d["name"]["pt"], d["name"]["en"], d["name"]["es"], d["date"], WEEKDAYS["en"][wd],
                    d["kind"], d["basis"], d["holiday"], d["how"]["pt"], d["how"]["en"], d["how"]["es"],
                    " ; ".join(o["url"] for o in d["official"]), " ; ".join(d["rules"]), d["checked"]])
    return buf.getvalue()


def build_rules_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "rule_pt", "rule_en", "rule_es", "kind", "source", "reference", "url",
                "requires_pt", "requires_en", "requires_es", "checked"])
    for r in data["rules"]:
        w.writerow([r["id"], r["name"]["pt"], r["name"]["en"], r["name"]["es"], r["kind"], r["source"], r["ref"],
                    r["url"], r["requires"]["pt"], r["requires"]["en"], r["requires"]["es"], data["checked"]])
    return buf.getvalue()


def ics_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def ics_fold(line: str) -> str:
    """Fold a content line at 75 octets (RFC 5545, 3.1)."""
    out, cur = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        if len(cur) + len(b) > (75 if not out else 74):
            out.append(cur.decode("utf-8"))
            cur = b""
        cur += b
    out.append(cur.decode("utf-8"))
    return "\r\n ".join(out)


def build_ics(data: dict) -> str:
    year = data["year"]
    stamp = data["checked"].replace("-", "") + "T000000Z"
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0",
             "PRODID:-//LucasFerrazSEO//calendario-comercial-datas-comemorativas//PT-BR",
             "CALSCALE:GREGORIAN", f"X-WR-CALNAME:Calendário comercial {year}"]
    for d in data["dates"]:
        start = date.fromisoformat(d["date"])
        desc = d["how"]["pt"] + (" Fonte: " + d["official"][0]["url"] if d["official"] else "")
        lines += ["BEGIN:VEVENT", f"UID:{d['id']}-{year}@calendario-comercial-datas-comemorativas",
                  f"DTSTAMP:{stamp}", f"DTSTART;VALUE=DATE:{start.strftime('%Y%m%d')}",
                  f"DTEND;VALUE=DATE:{(start + timedelta(days=1)).strftime('%Y%m%d')}",
                  f"SUMMARY:{ics_escape(d['name']['pt'])}", f"DESCRIPTION:{ics_escape(desc)}",
                  "TRANSP:TRANSPARENT", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(ics_fold(x) for x in lines) + "\r\n"


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    year = data["year"]
    rules = {r["id"]: r for r in data["rules"]}

    lines = [HEAD["dates"][lang].format(y=year), "|---|---|---|---|---|---|---|"]
    for d in data["dates"]:
        wd = WEEKDAYS[lang][date.fromisoformat(d["date"]).weekday()]
        lines.append(f"| [{d['name'][lang]}](#{slug(d['name'][lang])}) | {d['date']} | {wd} | "
                     f"{KIND[d['kind']][lang]} | {d['how'][lang]} | {BASIS[d['basis']][lang]} | "
                     f"{HOLIDAY[d['holiday']][lang]} |")
    out["dates"] = "\n".join(lines)

    lines = [HEAD["rules"][lang], "|---|---|---|---|---|"]
    for r in data["rules"]:
        lines.append(f"| `{r['id']}` | {r['name'][lang]} | {RULE_KIND[r['kind']][lang]} | "
                     f"[{r['source']}, {r['ref']}]({r['url']}) | {r['requires'][lang]} |")
    out["rules"] = "\n".join(lines)

    parts: list[str] = []
    for d in data["dates"]:
        wd = WEEKDAYS[lang][date.fromisoformat(d["date"]).weekday()]
        parts += [f"### {d['name'][lang]}", "",
                  f"**{year}:** {d['date']} ({wd}). **{HEAD['how'][lang]}:** {d['how'][lang]}", ""]
        srcs = "; ".join(f"[{o['title']}]({o['url']})" for o in d["official"]) or HEAD["no_official"][lang]
        parts += [f"**{HEAD['official'][lang]}:** {srcs}", ""]
        applied = ", ".join(f"[{rules[rid]['name'][lang]}](#{slug(HEAD_RULES_TITLE[lang])})" for rid in d["rules"])
        if applied:
            parts += [f"**{HEAD['applies'][lang]}:** {applied}", ""]
        if d["notes"]:
            parts += [f"**{HEAD['notes'][lang]}**", ""]
            parts += [f"- {note[lang]}" for note in d["notes"]]
            parts.append("")
        parts += [f"**{HEAD['seo'][lang]}**", ""]
        parts += [f"- {note[lang]}" for note in d["seo_notes"]]
        parts += ["", f"{HEAD['checked'][lang]}: {d['checked']}.", ""]
    out["details"] = "\n".join(parts).rstrip("\n")

    lines = [HEAD["excluded"][lang], "|---|---|"]
    for e in data["excluded"]:
        lines.append(f"| {e['name']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


HEAD_RULES_TITLE = {"en": "Promotion rules", "pt": "Regras de promoção", "es": "Reglas de promoción"}


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def print_year(data: dict, year: int) -> None:
    for d in data["dates"]:
        when = compute(d["calc"], year)
        print(f"{when.isoformat()}  {WEEKDAYS['pt'][when.weekday()]:<13}  {d['name']['pt']}")


def main() -> None:
    data = load()
    if "--year" in sys.argv:
        i = sys.argv.index("--year")
        if i + 1 >= len(sys.argv) or not sys.argv[i + 1].isdigit():
            fail("--year needs a year, e.g. --year 2028")
        print_year(data, int(sys.argv[i + 1]))
        return
    check = "--check" in sys.argv
    ics_path = ROOT / "data" / f"calendario-{data['year']}.ics"
    outputs = {DATES_CSV: build_dates_csv(data), RULES_CSV: build_rules_csv(data), ics_path: build_ics(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_bytes().decode("utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_bytes(content.encode("utf-8"))
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    print(f"ok: {len(data['dates'])} dates in {data['year']}, {len(data['rules'])} rules, "
          f"{len(data['excluded'])} excluded" + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
