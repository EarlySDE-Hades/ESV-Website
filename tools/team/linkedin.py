"""LinkedIn links for everyone on the Team page, kept in tools/team/linkedin.xlsx.

Open the sheet, paste a profile URL into the "LinkedIn URL" column, save, then run
`python tools/build.py`. Leave a cell empty and that person shows no LinkedIn link.

Where the link appears:
  - people with a quick view (a <template id="team-<slug>"> in main.html): under their bio,
    and on their full profile page if they have one;
  - everyone else: a small "LinkedIn" link under their name on the Team page.

    python tools/team/linkedin.py --sync   # add any new people from main.html to the sheet
"""
import re
import sys
from html import escape, unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHEET = HERE / "linkedin.xlsx"
HEADERS = ("Name", "Section", "LinkedIn URL", "ID (don't change)")
ICON = '<img class="profile__li" src="assets/brand/linkedin.webp" alt="" width="18" height="18" />'


def load():
    """{slug: url} for every row with a URL."""
    from openpyxl import load_workbook
    ws = load_workbook(SHEET, read_only=True).active
    out = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        name, _, url, slug = (list(row) + [None] * 4)[:4]
        url = (url or "").strip() if isinstance(url, str) else ""
        if not slug or not url:
            continue
        if not url.startswith("http"):
            url = "https://" + url
        if "linkedin.com/" not in url:
            print(f"linkedin.xlsx: skipped {name}: not a LinkedIn URL ({url})", file=sys.stderr)
            continue
        out[str(slug).strip()] = url
    return out


def people(src):
    """(slug, name, section) for every card on the Team page, in page order."""
    out, section = [], ""
    for m in re.finditer(r'<h[12] class="section-title" id="[\w-]+">([^<]+)</h[12]>|<img class="person__photo" src="assets/team/([\w-]+)\.webp"[\s\S]*?<span class="person__name">([^<]+)</span>', src):
        if m.group(1):
            section = unescape(m.group(1))
        else:
            out.append((m.group(2), unescape(m.group(3)), section))
    return out


def apply(src):
    """main.html with each person's LinkedIn link put in from the sheet (and any old hard-coded ones taken out)."""
    links = load()
    src = re.sub(r'[ \t]*<a class="profile__linkedin"[^>]*>[\s\S]*?</a>\n', "", src)
    for slug, url in links.items():
        tpl = f'<template id="team-{slug}"'
        if tpl in src:
            i = src.index(tpl)
            j = src.index('<div class="profile__text">', i)
            k = src.index("</div>", j)
            line = src.rfind("\n", 0, k) + 1
            indent = re.match(r"[ \t]*", src[line:]).group(0)
            a = f'{indent}  <a class="profile__linkedin" href="{escape(url)}" target="_blank" rel="noopener">{ICON}LinkedIn profile</a>\n'
            src = src[:line] + a + src[line:]
        else:
            m = re.search(rf'<img class="person__photo" src="assets/team/{re.escape(slug)}\.webp"[\s\S]*?<span class="person__name">([^<]+)</span>[\s\S]*?</span>\n', src)
            if not m:
                print(f"linkedin.xlsx: no one on the Team page has the ID {slug}", file=sys.stderr)
                continue
            indent = re.match(r"[ \t]*", src[src.rfind("\n", 0, m.start()) + 1:]).group(0)
            a = (f'{indent}<a class="person__li" href="{escape(url)}" target="_blank" rel="noopener">{ICON}LinkedIn'
                 f'<span class="visually-hidden">: {m.group(1)} (opens in a new tab)</span></a>\n')
            src = src[:m.end()] + a + src[m.end():]
    return src


def sync(seed=None):
    """Write the sheet: everyone on the Team page, keeping URLs already in it (or taken from `seed`)."""
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    have = load() if SHEET.exists() else {}
    have = {**(seed or {}), **have}
    src = (HERE / "main.html").read_text(encoding="utf-8")
    wb = Workbook(); ws = wb.active; ws.title = "LinkedIn"
    ws.append(HEADERS)
    for slug, name, section in people(src):
        ws.append((name, section, have.get(slug, ""), slug))
    head = PatternFill("solid", fgColor="EFEBFE")
    for c in ws[1]:
        c.font = Font(bold=True, color="1A1714"); c.fill = head; c.alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 22
    for r in ws.iter_rows(min_row=2):
        r[1].font = Font(color="6B635E"); r[3].font = Font(color="A39B95")
        if r[2].value:
            r[2].hyperlink = r[2].value; r[2].font = Font(color="4B38D8", underline="single")
    for col, w in zip("ABCD", (28, 28, 58, 26)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"
    dv = DataValidation(type="custom", formula1='OR(C2="",ISNUMBER(SEARCH("linkedin.com/",C2)))', allow_blank=True,
                        showErrorMessage=True, errorTitle="Not a LinkedIn link", error="Paste a linkedin.com profile URL, or leave the cell empty.")
    ws.add_data_validation(dv); dv.add(f"C2:C{ws.max_row}")
    wb.save(SHEET)
    print(f"{SHEET.name}: {ws.max_row - 1} people, {sum(1 for r in ws.iter_rows(min_row=2) if r[2].value)} with a LinkedIn URL")


if __name__ == "__main__" and "--sync" in sys.argv:
    sync()
