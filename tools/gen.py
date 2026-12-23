"""Generate iso4217-data.tex from the official SIX list-one.xml (stdlib only).
usage: python3 -I gen.py <list-one.xml> <out.tex>"""
import sys, xml.etree.ElementTree as ET
src, out = sys.argv[1], sys.argv[2]
root = ET.parse(src).getroot()
pub = root.get("Pblshd")
cur = {}
for e in root.iter("CcyNtry"):
    code = (e.findtext("Ccy") or "").strip()
    if not code:
        continue  # e.g. ANTARCTICA: no universal currency
    name = e.findtext("CcyNm").strip()
    num = (e.findtext("CcyNbr") or "").strip()
    mnr = (e.findtext("CcyMnrUnts") or "").strip()
    ctry = e.findtext("CtryNm").strip()
    c = cur.setdefault(code, {"name": name, "num": num, "mnr": mnr, "ctry": []})
    c["ctry"].append(ctry)
bad = set('\\{}%#$&^_~')
lines = ["%% iso4217-data.tex -- generated from ISO 4217 List One (published %s)" % pub,
         "%% Source: https://www.six-group.com/en/products-services/financial-information/data-standards.html",
         "%% Do not edit by hand; regenerate with tools/gen.py.",
         r"\def\ISOcurrency@published{%s}" % pub]
for code in sorted(cur):
    c = cur[code]
    for v in [c["name"], c["num"], c["mnr"]]:
        assert not (set(v) & bad), (code, v)
    assert len(code) == 3 and code.isalpha() and code.isupper(), code
    mnr = c["mnr"] if c["mnr"].isdigit() else "-"
    lines.append(r"\ISOcurrency@def{%s}{%s}{%s}{%s}" % (code, c["name"], c["num"], mnr))
lines.append(r"\def\ISOcurrency@count{%d}" % len(cur))
lines.append(r"\endinput")
open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(len(cur), "currencies, published", pub)
