"""Add or replace one issue in log.json, keeping the file's layout. Run from the repo root, after build.py.
Usage: python3 tools/update_log.py content.json "case subject" "case type" "method" "wild card subject" "wild card type"
The words come from the planned story, or from the bold words in the Chinese section.
The news headlines are the <h2> titles of The World Today. The One Thing is never logged."""
import json, os, re, sys
if len(sys.argv) != 7: sys.exit(__doc__)
path, subject, kind, method, wild, wild_kind = sys.argv[1:]
data = json.load(open(path, encoding="utf-8"))
D, S = data["date"], data["sections"]
plain = lambda t: re.sub(r"<[^>]+>", "", t).replace("&amp;", "&").strip()
plan = f"stories/{D}.json"
words = json.load(open(plan, encoding="utf-8"))["words"] if os.path.exists(plan) else list(dict.fromkeys(plain(w) for w in re.findall(r"<b[^>]*>(.*?)</b>", S[0]["html"])))
news = next(s for s in S if "The World Today" in s["title"])
log = json.load(open("log.json", encoding="utf-8"))
log[D] = {"words": words, "news": [plain(h) for h in re.findall(r"<h2>(.*?)</h2>", news["html"])],
          "owner_story": {"subject": subject, "type": kind, "method": method},
          "wild_card": {"subject": wild, "type": wild_kind}}
def dump(log):
    """Two-space JSON, with each list of strings on one line."""
    text = json.dumps(dict(sorted(log.items())), ensure_ascii=False, indent=2)
    return re.sub(r"\[\n\s+(\".*?\")\n\s+\]", lambda m: "[" + re.sub(r",\n\s+", ", ", m[1]) + "]", text, flags=re.S) + "\n"
if __name__ == "__main__":
    out = dump(log); assert json.loads(out) == log
    open("log.json", "w", encoding="utf-8").write(out)
    print("logged", D, len(words), "words,", len(log[D]["news"]), "headlines")
