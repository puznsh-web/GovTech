"""Compare a local level profile with the municipality's own site and report what changed.

It never edits data. A person reads the report, opens the pages and updates the profile.
News headlines are listed as leads only.

    python3 directory/scripts/check_profile.py [--pages DIR] [--no-news]

--pages DIR reads saved copies (team1.html, team2.html, ..., elected.html, news.xml) instead of the network.
Exit code: 0 nothing changed, 1 something to look at, 2 a page could not be read.
"""
import argparse, json, os, re, sys, unicodedata, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE = os.path.join(HERE, "..", "data", "profiles", "chitwan", "khairahani", "details-with-sources.json")
SITE = "https://khairahanimun.gov.np"
NEWS = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": '"खैरहनी नगरपालिका" when:35d', "hl": "ne", "gl": "NP", "ceid": "NP:ne"})
LEAD = re.compile("प्रमुख|मेयर|अधिकृत|निर्वाच|सरुवा|राजीनामा|निधन|कार्यवाहक")


def norm(s):
    s = unicodedata.normalize("NFC", s or "")
    return re.sub(r"\s+", " ", re.sub("[\u200b-\u200d\ufeff]", "", s)).strip()


class Rows(HTMLParser):
    """Table rows as lists of cell texts."""
    def __init__(self):
        super().__init__()
        self.rows, self.row, self.cell, self.skip = [], None, None, 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)
        elif tag in ("td", "th") and self.cell is not None:
            self.row.append(norm(" ".join(self.cell)))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            if self.row:
                self.rows.append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.cell is not None and not self.skip:
            self.cell.append(data)


def table(html, name_col, post_col):
    """{name: post} from the table whose header holds both columns."""
    p, out, at = Rows(), {}, None
    p.feed(html)
    for r in p.rows:
        if name_col in r and post_col in r:
            at = (r.index(name_col), r.index(post_col))
        elif at and len(r) > max(at) and r[at[0]]:
            out[r[at[0]]] = r[at[1]]
    return out


def reader(folder):
    def read(url, name):
        if folder:
            path = os.path.join(folder, name)
            return open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        req = urllib.request.Request(url, headers={"User-Agent": "GovTechNepal-directory-check"})
        with urllib.request.urlopen(req, timeout=60) as f:
            return f.read().decode("utf-8", "replace")
    return read


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--pages")
    a.add_argument("--no-news", action="store_true")
    a = a.parse_args()
    read = reader(a.pages)
    d = json.load(open(PROFILE, encoding="utf-8"))
    lead, changes, failed = d["leadership"], [], []

    staff = {}
    try:
        for n in range(1, 21):
            got = table(read(SITE + "/our-team/?page=%d" % n, "team%d.html" % n), "नाम", "पदनाम")
            if not got or set(got) <= set(staff):  # past the last page
                break
            staff.update(got)
    except Exception as e:
        failed.append("staff page: %s" % e)
        staff = {}
    if staff:
        for p in lead["appointed"]:
            now = [n for n, post in staff.items() if norm(p["post"]) in post]
            if norm(p["name"]) not in now:
                changes.append("%s: profile says %s, site says %s" % (p["post"], p["name"], ", ".join(now) or "nobody"))
        old = d["office"]["staff_listed_on_site"]
        if len(staff) != old:
            changes.append("Staff names on the site: %d, profile says %d" % (len(staff), old))
    elif not failed:
        failed.append("staff page: no table found")

    try:
        elected = table(read(SITE + "/elected-representatives-list/", "elected.html"), "नाम", "पदनाम")
    except Exception as e:
        elected = {}
        failed.append("elected page: %s" % e)
    if elected:
        known = {norm(p["name"]): norm(p["post"]) for p in lead["elected"]}
        for n in known.keys() - elected.keys():
            changes.append("%s %s is no longer on the elected list" % (known[n], n))
        for n in elected.keys() - known.keys():
            changes.append("New on the elected list: %s, %s" % (elected[n], n))
        for n in known.keys() & elected.keys():
            if known[n] != elected[n]:
                changes.append("%s: profile says %s, site says %s" % (n, known[n], elected[n]))
    elif not any(f.startswith("elected") for f in failed):
        failed.append("elected page: no table found")

    leads = []
    if not a.no_news:
        try:
            for i in ET.fromstring(read(NEWS, "news.xml") or "<rss/>").iter("item"):
                t = norm(i.findtext("title"))
                if "खैरहनी" in t and LEAD.search(t):
                    leads.append("- %s (%s) %s" % (t.replace("@", ""), i.findtext("pubDate") or "", i.findtext("link") or ""))
        except Exception as e:
            failed.append("news: %s" % e)

    print("# Khairahani check\n")
    print("## Changed on the municipality's site\n\n" + ("\n".join("- " + c for c in sorted(changes)) or "Nothing."))
    print("\n## Could not be read\n\n" + ("\n".join("- " + f for f in failed) or "Nothing."))
    print("\n## News to look at (not confirmed)\n\n" + ("\n".join(leads[:15]) or "Nothing."))
    print("\nElected term ends: %s. Check the profile against an official page before changing it." % lead["term_ends_bs"])
    return 1 if changes else 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
