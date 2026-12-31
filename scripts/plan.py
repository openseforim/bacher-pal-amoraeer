"""data/plan.json (the chapters), data/layout.json (the pages of the site), data/images.json, from Itkin's edition, which stays outside the repository; the build reads only the files.

  py -3.13 scripts/plan.py [--dry]            --dry: print, write nothing. Finished pages keep their file names: change no slug after a page is live.

A section of the edition is a chapter: one sage, or (57-59) many short ones. A long section is cut into parts for the agents (data/cuts.json, made once, about PART words,
never behind a heading; 57-59 only before a sage). A page of the site has at most about PAGE words. from, to = the printed pages."""
import json
import re
import sys

from pieces import ROOT, WORK, itkin, source

PART, PAGE = 4800, 14500
OFFSET = {1: 20, 2: 12, 3: 16}                           # number of the image file = printed page + OFFSET
NAMES = {
    1: ("preface-1", "Preface"), 2: ("hanina-ben-hama", "Ḥanina ben Ḥama"), 3: ("yannai", "Yannai"), 4: ("sons-of-hiyya", "The sons of Ḥiyya"), 5: ("jonathan-ben-eleazar", "Jonathan ben Eleazar"),
    6: ("hoshaya", "Hoshaya"), 7: ("yose-ben-zimra", "Yose ben Zimra"), 8: ("shimon-ben-yehotzadak", "Shimon ben Yehotzadak"), 9: ("joshua-ben-levi", "Joshua ben Levi"), 10: ("alexander", "Alexander"),
    11: ("yohanan", "Yoḥanan"), 12: ("shimon-ben-lakish", "Shimon ben Lakish"), 13: ("yose-ben-hanina", "Yose ben Ḥanina"), 14: ("hama-ben-hanina", "Ḥama ben Ḥanina"), 15: ("samuel-ben-nahman", "Samuel ben Naḥman"),
    16: ("simlai", "Simlai"), 17: ("appendix-1", "Appendix"), 18: ("corrections-1", "Additions and corrections"),
    22: ("preface-2", "Preface"), 24: ("eleazar-ben-pedat", "Eleazar ben Pedat"), 25: ("abbahu", "Abbahu"), 26: ("ammi-and-assi", "Ammi and Assi"), 27: ("hiyya-bar-abba", "Ḥiyya bar Abba"), 28: ("isaac", "Isaac"),
    29: ("levi", "Levi"), 30: ("simon", "Simon"), 31: ("abba-bar-kahana", "Abba bar Kahana"), 32: ("hanina-bar-pappa", "Ḥanina bar Pappa"), 35: ("corrections-2", "Corrections"),
    36: ("preface-3", "Preface"), 37: ("zeira", "Zeira"), 38: ("samuel-bar-isaac", "Samuel bar Isaac"), 39: ("helbo", "Ḥelbo"), 40: ("aivu", "Aivu"), 41: ("reuben", "Reuben"), 42: ("hanin", "Ḥanin"),
    43: ("jeremiah", "Jeremiah"), 44: ("aha", "Aḥa"), 45: ("judah-ben-simon", "Judah ben Simon"), 46: ("jonah-and-yose", "Jonah and Yose"), 47: ("yudan", "Yudan"), 48: ("huna", "Huna"),
    49: ("joshua-ben-nehemiah", "Joshua ben Nehemiah"), 50: ("pinhas-ben-hama", "Pinḥas ben Ḥama"), 51: ("berekhiah", "Berekhiah"), 52: ("avin", "Avin"), 53: ("judah-ben-shalom", "Judah ben Shalom"), 54: ("mani", "Mani"),
    55: ("azariah", "Azariah"), 56: ("tanhuma", "Tanḥuma"), 57: ("third-century", "Various Amoraim of the third century"), 58: ("fourth-century", "Various Amoraim of the fourth century"),
    59: ("uncertain-time", "Amoraim of uncertain time"), 62: ("corrections-3", "Corrections and additions"),
}
LEFT_OUT = {19, 20, 21, 23, 33, 34, 60, 61, 63}          # tables of contents and indexes
FRONT, BACK, MANY = {1, 22, 36}, {17, 18, 35, 62}, {57, 58, 59}
ROMAN = re.compile(r"^([IVX]+)\. ")


def lines(rows: list) -> str:
    return "[\n" + ",\n".join(" " + json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n"


def plain(t: str) -> str:
    return re.sub(r"<[^>]+>|\^\{\w+\}\)|\[p\. \w+\]", "", t).strip().rstrip(".,")


def cuts(n: int) -> list:
    """The last paragraph of each part but the last."""
    d = source(str(n))
    k = [len(WORK.MARK.findall(b["text"])) for b in d["main"]]
    cum, i = [0], 0
    for b, c in zip(d["main"], k):
        cum.append(cum[-1] + WORK.words(b["text"]) + sum(WORK.words(x["text"]) for x in d["notes"][i:i + c]))
        i += c
    parts = max(1, round(cum[-1] / PART))
    ok = [j for j in range(1, len(k)) if d["main"][j - 1]["type"] != "heading" and (n not in MANY or d["main"][j]["type"] == "heading")]

    def cost(j: int, q: int) -> float:                   # a cut before a heading is better: it may lie up to 700 words from the ideal place
        return abs(cum[j] - cum[-1] * q / parts) - (700 if d["main"][j]["type"] == "heading" else 0)
    return sorted({min(ok, key=lambda j: cost(j, q)) for q in range(1, parts)}) if ok else []


def main() -> None:
    f, g = ROOT / "data/cuts.json", ROOT / "data/page-names.json"
    fixed = {int(k): v for k, v in json.loads(f.read_text("utf-8")).items()} if f.exists() else {}
    names = json.loads(g.read_text("utf-8")) if g.exists() else {}
    chapters, layout, frozen = [], [], {}
    for n in itkin():
        if n in LEFT_OUT:
            continue
        vol, (slug, en), d = 1 if n < 22 else 2 if n < 36 else 3, NAMES[n], source(str(n))
        de = plain(d["main"][0]["text"])
        m = None if n in BACK | FRONT else ROMAN.match(de)
        c = {"vol": vol, "n": m[1] if m else "", "de": re.sub(r"^[IVX]+\. ", "", de), "en": en, "parts": []}
        chapters.append(c)
        inner = fixed.get(n, cuts(n))
        if inner:
            frozen[n] = inner
        ends, sections = [0, *inner, len(d["main"])], []
        for k, (lo, hi) in enumerate(zip(ends, ends[1:]), 1):
            key = f"{n}@{lo + 1}-{hi}" if inner else str(n)
            x = WORK.raw(key)
            pages = [int(q) for y in x["main"] for q in [y["page"], *WORK.PAGE.findall(y["text"])] if str(q).isdigit()] or [0]
            sections.append({"s": [f"{slug}-{k}" if inner else slug, key, sum(WORK.words(y["text"]) for y in x["main"] + x["notes"])],
                             "from": min(pages), "to": max(pages), "heads": [plain(y["text"]) for y in x["main"][k == 1:] if y["type"] == "heading"]})
        whole, total = sum(s["s"][2] for s in sections), 0
        count = max(1, -(-whole // PAGE))
        groups = [[] for _ in range(count)]
        for s in sections:
            groups[min(count - 1, int((total + s["s"][2] / 2) * count / whole))].append(s)
            total += s["s"][2]
        for k, q in enumerate((q for q in groups if q), 1):
            file = slug if k == 1 else f"{slug}-{k}"
            x = {"file": file, "key": file, "sub": 0, "vol": vol, "from": min(s["from"] for s in q), "to": max(s["to"] for s in q), "sections": [s["s"] for s in q]}
            layout.append(x)
            c["parts"].append({"key": file, "letter": "", "de": c["de"], "en": names.get(file, en if count == 1 else f"{en} ({k})"), "from": x["from"], "to": x["to"], "words": sum(s["s"][2] for s in q)})
            print(f"{vol} {file:26} pp. {x['from']}-{x['to']} {c['parts'][-1]['words']:6} {[s['s'][2] for s in q]} | {' / '.join(h for s in q for h in s['heads'])[:230]}")
    last = {v: max(x["to"] for x in layout if x["vol"] == v) for v in OFFSET}
    print(f"{len(chapters)} chapters, {len(layout)} pages, {sum(len(x['sections']) for x in layout)} pieces, {sum(s[2] for x in layout for s in x['sections']):,} words")
    if "--dry" in sys.argv:
        return
    f.write_text(json.dumps(frozen) + "\n", "utf-8", newline="\n")
    images = {str(v): {str(p): p + o for p in range(1, last[v] + 1)} for v, o in OFFSET.items()}
    for name, text in (("plan", lines(chapters)), ("layout", lines(layout)), ("images", json.dumps(images) + "\n")):
        (ROOT / f"data/{name}.json").write_text(text, "utf-8", newline="\n")
    if not (ROOT / "data/page-starts.json").exists():
        (ROOT / "data/page-starts.json").write_text("[]\n", "utf-8", newline="\n")


if __name__ == "__main__":
    main()
