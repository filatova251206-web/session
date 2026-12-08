import json

theory_legacy = r"d:\session\data\theory.json"
math_path = r"d:\session\data\theory\math.json"

with open(theory_legacy, encoding="utf-8") as f:
    legacy = json.load(f)

old = {}
for o in legacy:
    if o.get("subjectId") == "math" and 1 <= o.get("ticketNumber", 0) <= 5:
        old[o["ticketNumber"]] = o["content"]

with open(math_path, encoding="utf-8") as f:
    data = json.load(f)

count = 0
for obj in data:
    n = obj.get("ticketNumber")
    if obj.get("subjectId") == "math" and n in old:
        obj["content"] = obj["content"].rstrip() + "\n\n" + old[n].strip()
        count += 1

with open(math_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("updated:", count)
