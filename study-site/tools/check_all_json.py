# -*- coding: utf-8 -*-
import json, os, glob

DATA = r'd:\session\study-site\data'
files = glob.glob(DATA + '/*.json') + glob.glob(DATA + '/theory/*.json')

all_ok = True
for path in sorted(files):
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
        name = os.path.relpath(path, DATA)
        count = len(data) if isinstance(data, list) else '(object)'
        print(f'OK  {name}  ({count} items)')
    except Exception as e:
        print(f'ERR {os.path.relpath(path, DATA)}: {e}')
        all_ok = False

print()
print('All OK!' if all_ok else 'ERRORS FOUND!')
