import json

path = r"d:\session\data\theory\algebra.json"
with open(path, encoding="utf-8") as f:
    d = json.load(f)

marker = "\n\n<b>Пояснения к § "
count = 0
for obj in d:
    n = obj.get("ticketNumber")
    if obj.get("subjectId") == "algebra" and 1 <= n <= 12:
        c = obj["content"]
        idx = c.find(marker)
        if idx != -1:
            obj["content"] = c[:idx].rstrip() + "\n"
            count += 1

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print("stripped tickets:", count)
