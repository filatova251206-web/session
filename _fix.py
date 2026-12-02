import json

p = r'd:\session\study-site\data\algebra-tasks.json'
add_p = r'd:\session\study-site\data\_add.json'

s = open(p, encoding='utf-8').read()
marker = '  {\n    "id": "alt-9-2",'
i = s.index(marker)
prefix = s[:i].rstrip()
assert prefix.endswith('},'), repr(prefix[-30:])
prefix = prefix[:-1] + '\n]'
data = json.loads(prefix)
add = json.loads(open(add_p, encoding='utf-8').read())
data.extend(add)
open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

print('total', len(data))
print('tickets', sorted({t['ticketNumber'] for t in data}))
print('levels', sorted({t['level'] for t in data}))
print('ids_unique', len({t['id'] for t in data}) == len(data))
print('fields_ok', all(t.get('answer') and t.get('solution') and len(t.get('similar', [])) == 2 for t in data))
