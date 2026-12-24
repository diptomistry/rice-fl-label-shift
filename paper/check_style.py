#!/usr/bin/env python3
"""Style check for main.tex: dashes, long sentences, banned words, abstract and highlight limits.

Usage: python3 check_style.py [main.tex]
"""
import re
import sys
from pathlib import Path

src = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("main.tex")).read_text()
bib = Path(__file__).with_name("refs.bib").read_text()

# 1. dashes anywhere (source, comments included)
for name, text in (("main.tex", src), ("refs.bib", bib)):
    print(f"{name}: em dash {text.count(chr(0x2014))}, en dash {text.count(chr(0x2013))}, '--' {text.count('--')}")

# strip comments, then LaTeX markup
body = re.sub(r"(?<!\\)%.*", "", src)
body = body.split(r"\begin{document}", 1)[1]
for env in ("tikzpicture", "tabularx", "tabular"):
    body = re.sub(r"\\begin\{%s\}.*?\\end\{%s\}" % (env, env), " ", body, flags=re.S)
body = re.sub(r"\\(section|subsection|paragraph|item|begin|end|caption|textbf)\*?(\{[^}]*\})?", lambda m: " \u00a7 " + (m.group(2) or "") + " \u00a7 " if m.group(1) in ("section", "subsection", "paragraph", "textbf") else " \u00a7 ", body)
t = re.sub(r"\\(cite[pt]?|ref|label|includegraphics|bibliography|bibliographystyle|setlength|usetikzlibrary)\*?(\[[^\]]*\])?\{[^}]*\}", "X", body)
t = re.sub(r"\$[^$]*\$", "N", t)
t = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", t)
t = t.replace("{", " ").replace("}", " ").replace("~", " ").replace("\\&", "and")
t = re.sub(r"\\.", " ", t)

# 2. sentences over 30 words (sentences end with . ? ! followed by space/newline and a capital or end)
text = re.sub(r"\s+", " ", t)
sents = [x for part in text.split("\u00a7") for x in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", part) if len(x.split()) > 2]
long = [(len(s.split()), s.strip()) for s in sents if len(s.split()) > 30]
print(f"\nSentences: {len(sents)}; over 30 words: {len(long)}; 21 to 30 words: {sum(21 <= len(s.split()) <= 30 for s in sents)}")
for n, s in long:
    print(f"  [{n}] {s[:220]}")

# 3. banned words
banned = ["novel", "groundbreaking", "comprehensive", "robust", "delve", "leverage", "pivotal", "crucial", "furthermore",
          "moreover", "notably", "it is worth noting", "utilise", "utilize", "demonstrate", "facilitate", "approximately",
          "owing to"]
hits = {w: len(re.findall(r"\b" + w, text, flags=re.I)) for w in banned}
print("\nBanned words:", {w: n for w, n in hits.items() if n} or "none")

# 4. abstract and highlights
ab = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", src, re.S).group(1)
ab = re.sub(r"(?<!\\)%.*", "", ab)
print("\nAbstract words:", len(re.sub(r"\\[a-zA-Z]+", " ", ab).split()))
hl = re.search(r"\\begin\{highlights\}(.*?)\\end\{highlights\}", src, re.S).group(1)
for h in re.findall(r"\\item\s+(.*)", hl):
    print(f"Highlight {len(h.strip())} chars: {h.strip()}")
