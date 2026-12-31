"""Builds docs/ from data/entries: German beside English, with Bacher's notes after the text of the chapter.

  py -3.13 scripts/build_site.py

The builder is the kit's (oskit.german; its docstring lists the files of data/). Here is only what is Bacher's own: the notes are numbered
anew on each page of the print (^{7_4}) = p. 7, note 4: the address keeps both numbers, the page shows "4"), the places named by pages, not by
paragraphs, and the links to the other volumes and to the reader of Die Agada der Tannaiten (data/tannaiten-pages.json: page of the print -> address)."""
import html
import json
import re
import sys
from pathlib import Path

from oskit import german, toc

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
GERMAN = "Die Agada der palästinensischen Amoräer"
ENGLISH = "The Aggadah of the Amoraim of the Land of Israel"
ITEM = "https://archive.org/details/dieagadaderpalas{vol:02d}bach"
VOLUMES = {1: "From the completion of the Mishnah to the death of Yoḥanan, 220 to 279 CE", 2: "The disciples of Yoḥanan", 3: "The last Amoraim of the Land of Israel"}
TANNAITEN = "https://openseforim.org/bacher-tannaiten/"
ITKIN = ('Igor Mendel Itkin (ed.), <i>Wilhelm Bacher – digital transcriptions</i>, version 1.0.1 (2026), '
         '<a href="https://github.com/mitkin89/bacher-works">github.com/mitkin89/bacher-works</a>, CC BY 4.0')


# "vol. I, p. 85" behind one of these names is a volume of another work, not of this one (list of all the places: data/pieces/w/main/vol1.py)
OTHERS = re.compile(r"(?:\b(?:Levy|Kohut|Brüll|Weiss|Weiß|Halevy|Frankel|Grätz|Graetz|Zunz|Steinschneider|Epstein|Friedmann|Buber|Krauss|Löw|Perles|Dalman|Neubauer|ha-Midras[c]?h|Jellinek|Jahrbücher|Bet[h]? Talmud"
                    r"|Beiträge|Alterthumskunde|Aruch|Arukh|Wörterbuch|Zeitschrift|Psalmen|Bibliographie|Religionsgeschichte|Mischna|Abhandlungen|ha-Takkanot\]|Lehnwörter|Schriften|Geschichte|Hebraica|Yalkut"
                    r"|ve-Dorshav|on the passage|Ibid\.)[^.;]{0,12}, |Rabbinowicz(?: on [^(]{1,25})? \()$")
OWN = re.compile(r"(?:Die Agada der Tannaiten|Tannaiten)[^.;]{0,12}, $")
# a volume with no title in front is one of this work only after a plain "see", "cf." or "above" (owner, 31-Dec-2026: "Dikdukei Soferim, vol. I, p. 39" was a link)
PLAIN = re.compile(r"(?:^|[\s(\[])(?:[Ss]ee(?: also)?|[Cc]f\.(?: also)?|[Cc]ompare|[Aa]bove,?|[Oo]n|[Ii]n) $")
BABYLONIAN = re.compile(r"babylonischen Amoräer[^.;]{0,12}, $")


class Roman(int):
    """A page of a preface: V. As a number it is smaller than every page with a scan."""
    def __new__(cls, name: str):
        self = super().__new__(cls, -1)
        self.name = name
        return self

    def __format__(self, spec: str) -> str:
        return self.name

    __str__ = lambda self: self.name                           # noqa: E731


class Bacher(german.Reader):
    SLUG, AUTHOR, GERMAN, SHORT = "bacher-pal-amoraeer", "Wilhelm Bacher", GERMAN, f"Bacher, {GERMAN}"
    ITEM, SOURCE = ITEM, ITKIN
    ABBREVIATIONS = """The short names under which Bacher cites {n} works, with the full titles, and the number of places. In the German text,
point at a short name to see its title."""
    HOME = f"""<header class="home">
<h1>{ENGLISH}</h1>
<p class="title-he src" lang="de">{GERMAN}</p>
<p class="sub">Wilhelm Bacher · three volumes (Strassburg, 1892–1899)</p>
</header>
<article>
<p>Bacher collects the aggadah of the Amoraim, the sages of the Talmud, who taught in the Land of Israel: their interpretations of the Bible, sayings, parables and debates.
He goes sage by sage, from the disciples of Judah the Prince in the early third century to Tanḥuma in the late fourth. His notes give the sources and compare
their versions. The German text stands beside an English translation. The work continues his <a href="/bacher-tannaiten/"><i>Die Agada der Tannaiten</i></a>.</p>
{{about}}{{contents}}
<p class="source-attrib">Scans: Internet Archive, <a href="{ITEM.format(vol=1)}">vol. I</a> (1892), <a href="{ITEM.format(vol=2)}">vol. II</a> (1896),
<a href="{ITEM.format(vol=3)}">vol. III</a> (1899). German text: {ITKIN}.</p>
</article>
"""

    def data(self, name: str):
        """The digital text explains every "Frankel" as his Darkhe ha-Mischna; a leaf (110 a) is one of his Mevo ha-Yerushalmi (Darkhe has page numbers)."""
        t = (self.root / "data" / name).read_text("utf-8")
        t = re.sub(r'<abbr t=\\"Z\. Frankel, Darkhe[^"]*\\">((?:(?!</abbr>).)*</abbr>,? \d+ ?[ab]\b)', r'<abbr t=\\"Z. Frankel, Mewo ha-Jeruschalmi (Introductio in Talmud Hierosolymitanum), Breslau 1870\\">\1', t)
        return json.loads(t)

    def convert(self, t: str, lang: str, vol: int, before: str = "", second=None) -> str:
        t = self.here(t, lang, vol)
        t = re.sub(r" ?\[p\. ([IVX]+)\]", r' <span class="pg">p.&nbsp;\1</span>' if lang == "de" else "", t)          # the prefaces: no scan
        if lang == "en":
            t = re.sub(r"\bvol\. (I{1,3}), pp?\. (\d+)", self.volume, t)
        return super().convert(t, lang, vol, before, second)

    def volume(self, m) -> str:
        """vol. II, p. 85: a page of this work, or of Die Agada der Tannaiten when its title stands before; no link behind the title of another work."""
        before = re.sub(r"<[^>]+>", "", m.string[max(0, m.start() - 400):m.start()])
        vol = len(m[1])
        if OWN.search(before):
            if not hasattr(self, "tannaiten"):
                self.tannaiten = json.loads((self.root / "data/tannaiten-pages.json").read_text("utf-8"))
            place = self.tannaiten.get(str(vol), {}).get(m[2])
            return f'<a class="xref" href="{TANNAITEN}{place}">{m[0]}</a>' if place else m[0]
        if OTHERS.search(before) or BABYLONIAN.search(before) or not PLAIN.search(before):
            return m[0]
        if not hasattr(self, "places"):                        # (volume, printed page) -> address of the row where the page begins
            self.places = {}
            for p in self.pages:
                n = 0
                for s in p["slugs"]:
                    para, words = None, 0                      # the rows as the kit makes them: a row ends with its paragraph, or when it has ROW words
                    for x in self.data(f"entries/{s}/de.json")["main"]:
                        if x["para"] != para or words >= self.ROW:
                            n, words = n + 1, 0
                        para, words = x["para"], words + len(german.plain(x["text"]).split())
                        for q in [str(x["page"]), *re.findall(r"\[p\. (\d+)\]", x["text"])]:
                            self.places.setdefault((p["vol"], q), f"{p['file']}#u{n}")
        place = self.places.get((vol, m[2]))
        return f'<a class="xref" href="{place}">{m[0]}</a>' if place else m[0]

    def prepare(self, p: dict, slug: str, de: dict, en: dict) -> None:
        for x in de["main"] + de["notes"]:
            if not isinstance(x["page"], int):
                x["page"] = Roman(x["page"])
        super().prepare(p, slug, de, en)

    def here(self, t: str, lang: str, vol: int) -> str:
        """The cross-references to notes of the same volume: a link when the page is on the site."""
        def one(m) -> str:
            file = next((p["file"] for p in self.pages if p["vol"] == vol and f"^{{{m[1]}}})" in self.calls_of(p)), None)
            return f'<a class="xref" href="{file}#{lang}-n{m[1]}">{m[2]}</a>' if file else m[2]
        return re.sub(r'<a r="here:(\w+)">(.*?)</a>', one, t)

    def calls_of(self, p: dict) -> set:
        if "calls" not in p:
            p["calls"] = {x["marker"] for s in p["slugs"] for x in self.data(f"entries/{s}/de.json")["notes"]}
        return p["calls"]

    def where(self, p: dict, about: str) -> str:
        c = p["chapter"]
        pages = f"pp. {p['from']}–{p['to']}" if p["to"] > p["from"] else f"p. {p['to']}"
        if not p["to"]:
            return f"Volume {'I' * c['vol']}"                 # a preface
        name = "" if not c["n"] else f", chapter {c['n']}" + (f", {c['en']}" if c["en"] != p["en"] else "")
        return f"Volume {'I' * c['vol']}{name} · {pages}"

    def write(self, name: str, head: str, body: str) -> None:
        body = re.sub(r'<p class="contents"></p>\n', "", body)
        body = self.here(body, "en", next((p["vol"] for p in self.pages if p["file"] == name), 1))    # in the translator's notes
        body = re.sub(r'<a r="([^"]*)">(.*?)</a>', lambda m: f'<a class="ref sef" href="{html.escape(self.sefaria(m[1]))}">{m[2]}</a>', body)
        body = re.sub(r">\w+_(\w+)</a>", r">\1</a>", body)                                       # the number of a note as it is printed
        body = re.sub(r"note (\d+)_(\w+)(, p\. \d+)?", r"note \2, p. \1", body)
        body = re.sub(r'id="u(\d+)" data-label="§ \d+, (p\. \w+)"', r'id="u\1" data-label="row \1, \2"', body)
        super().write(name, head, body)

    def label(self, p: dict) -> str:
        return f"Vol. {'I' * p['vol']}, ch. {p['chapter']['n']}" if p["chapter"]["n"] else f"Vol. {'I' * p['vol']}, {p['en']}"

    def index(self) -> None:
        """The contents: a group for each volume, a line for each page; no German titles (owner, 30-Dec-2026)."""
        groups = []
        for vol in sorted({c["vol"] for c in self.plan}):
            items = []
            for c, q in ((c, q) for c in self.plan if c["vol"] == vol for q in c["parts"]):
                p = next(p for p in self.layout if p["key"] == q["key"])
                count = "" if not p["to"] else f"pp. {p['from']}–{p['to']}" if p["to"] > p["from"] else f"p. {p['to']}"
                items.append({"href": p["file"] if p["done"] else "", "n": c["n"], "title": f'{" · ".join(q.get("all", [q["en"]]))} <span class="cnt">{count}</span>'})
            groups.append({"title": f"Volume {'I' * vol}", "desc": VOLUMES[vol], "open": any(p["done"] for p in self.layout if p["vol"] == vol), "sections": [{"label": None, "items": items}]})
        done, whole = len(self.pages), len(self.layout)
        note = "" if done == whole else f"{done} of {whole} sections are translated. About {self.percent()}% of the work is done, counted in words."
        contents = re.sub(r'<a href="">(.*?)</a>', r'<span class="todo">\1</span>', toc.render(groups, extras=("Lists", self.LISTS), note=note))
        about = '<p class="about-link"><a href="background.html">Background for the reader →</a></p>\n' if (self.root / "BACKGROUND.md").exists() else ""
        self.write("index.html", f"{self.AUTHOR}, {self.GERMAN}: German and English", self.HOME.format(about=about, contents=contents))

    def work(self) -> dict:
        first = next((p for p in self.pages if p["chapter"]["n"]), self.pages[0])
        return {
            "schema": 1, "slug": self.SLUG, "order": 74, "kind": "translation", "source_lang": "de",
            "title": f"Wilhelm Bacher, *{GERMAN}*", "short_title": f"*{GERMAN}*", "author": "Wilhelm Bacher (1850–1913)",
            "status_label": self.status("Complete · three volumes"),
            "start": first["file"], "start_label": first["en"],
            "summary": "The aggadah of the Amoraim of the Land of Israel, sage by sage (Strassburg, 1892–1899): the German text with its notes and an English translation.",
            "base_edition": {"label": "Strassburg: vol. I, 1892; vol. II, 1896; vol. III, 1899; scan: Internet Archive", "scan_url": ITEM.format(vol=1), "scan_rights": {"name": "public domain"}},
            "method": "German text from Igor Mendel Itkin (ed.), Wilhelm Bacher – digital transcriptions (version 1.0.1, 2026, CC BY 4.0), "
                      "compared with the scan and corrected; English translation with AI models.",
            "cite": f"Wilhelm Bacher, *{GERMAN}*, German text with English translation, ed. Ezra Brand. Open Seforim",
            "url": f"https://openseforim.org/{self.SLUG}/", "repo": f"https://github.com/openseforim/{self.SLUG}",
            "licence": {"name": "CC BY-SA 4.0 (texts and translations); code: MIT", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}


if __name__ == "__main__":
    Bacher(ROOT).main()
