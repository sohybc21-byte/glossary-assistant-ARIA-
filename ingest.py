import json, re, glob
from pypdf import PdfReader

entries = {}
pattern = re.compile(r"^([A-Z][^:]{0,150}):\s+(.*)")

for path in sorted(glob.glob("glossaries/*.pdf")):
    course = path.split("\\")[-1].split("/")[-1]
    current = None
    for page in PdfReader(path).pages:
        for line in (page.extract_text() or "").splitlines():
            line = line.strip()
            if not line:
                continue
            m = pattern.match(line)
            if m:
                current = m.group(1).strip()
                entries.setdefault(current, {"definition": "", "source": course})
                entries[current]["definition"] = m.group(2).strip()
            elif current and len(line) > 1:
                entries[current]["definition"] += " " + line

data = [{"term": t, **v} for t, v in entries.items()]
with open("glossary.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print(len(data), "terms saved")