#!/usr/bin/env python3
"""Change every spelling of the family surname to "Itoo" in data/tree.json.

Usage (from the repository folder):
    python3 tools/rename_surname.py data/tree.json            # dry run: shows what would change, writes nothing
    python3 tools/rename_surname.py data/tree.json --apply    # makes a backup copy, then writes the change

Only whole words are changed (so "Banoo" is never touched). Capital letters are kept:
Yetoo -> Itoo, YETOO -> ITOO. Looks in name, bio, place, job and diedPlace.
Words that look similar but are NOT in the list are printed for you to check, and are not changed.
"""
import json, re, sys, shutil, datetime, collections

VARIANTS = ["yetoo", "yatoo", "eatoo"]            # add more here if you find another spelling
FIELDS = ["name", "bio", "place", "job", "diedPlace"]
WORD = re.compile(r"[A-Za-z]+")
LOOKALIKE = re.compile(r"^(?:[a-z]{0,2})?[iyea]{1,2}t+oo?$", re.I)   # e.g. Etoo, Yitoo, Itto

def fix_case(old):
    return "ITOO" if old.isupper() and len(old) > 1 else "Itoo" if old[0].isupper() else "itoo"

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    path, apply = sys.argv[1], "--apply" in sys.argv[2:]
    raw = open(path, encoding="utf-8", newline="").read()   # newline="" keeps Windows line endings as they are
    eol = "\r\n" if "\r\n" in raw else "\n"
    raw = raw.replace("\r\n", "\n")
    data = json.loads(raw)
    people = data["people"] if isinstance(data, dict) else data
    changes, seen, unknown = [], collections.Counter(), collections.Counter()
    for p in people:
        for f in FIELDS:
            v = p.get(f)
            if not isinstance(v, str): continue
            def sub(m):
                w = m.group(0)
                if w.lower() in VARIANTS:
                    seen[w] += 1; return fix_case(w)
                if w.lower() != "itoo" and LOOKALIKE.match(w):
                    unknown[w] += 1
                return w
            new = WORD.sub(sub, v)
            if new != v:
                changes.append((p.get("id"), f, v if f == "name" else v[:60] + "…", new if f == "name" else ""))
                p[f] = new
    print(f"{len(people)} people read.")
    print("Spellings changed:", dict(seen) or "none")
    print("Fields changed:", len(changes), "| names changed:", sum(1 for c in changes if c[1] == "name"))
    for c in changes[:15]:
        if c[1] == "name": print(f"  {c[0]}: {c[2]}  ->  {c[3]}")
    if len(changes) > 15: print("  …")
    if unknown: print("CHECK THESE (look similar, not changed):", dict(unknown))
    if not apply:
        print("\nDry run only. Nothing was written. Add --apply to save."); return
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    shutil.copy(path, f"{path}.before-surname-{stamp}.bak")
    out = json.dumps(data, ensure_ascii=False, indent=1) if not raw.lstrip().startswith("{\n\"app\"") else None
    if out is None:   # keep the site's own layout: header lines, then one person per line
        head = raw[:raw.index('"people":[')]
        out = head + '"people":[\n' + ",\n".join(json.dumps(p, ensure_ascii=False, separators=(",", ":")) for p in people) + "\n]\n}\n"
    open(path, "w", encoding="utf-8", newline="").write(out.replace("\n", eol))
    json.loads(open(path, encoding="utf-8").read())    # prove the file is still valid
    print(f"Saved. Backup: {path}.before-surname-{stamp}.bak")

main()
