# -*- coding: utf-8 -*-
import re, os, json, glob

DATA = r'd:\session\study-site\data'

def find_bad_escapes(raw):
    """Найти одиночные backslash перед символами, не разрешёнными в JSON."""
    bad = []
    i = 0
    while i < len(raw):
        if raw[i] == '\\':
            if i + 1 < len(raw):
                nxt = raw[i + 1]
                if nxt not in ('"', '\\', '/', 'b', 'f', 'n', 'r', 't', 'u'):
                    bad.append((i, nxt))
                i += 2
            else:
                bad.append((i, ''))
                i += 1
        else:
            i += 1
    return bad

def fix_bad_escapes(raw):
    """Заменить одиночный \X (невалидный) на \\X."""
    result = []
    i = 0
    while i < len(raw):
        if raw[i] == '\\':
            if i + 1 < len(raw):
                nxt = raw[i + 1]
                if nxt not in ('"', '\\', '/', 'b', 'f', 'n', 'r', 't', 'u'):
                    # невалидный escape — удваиваем backslash
                    result.append('\\\\')
                    i += 1  # nxt будет добавлен на след��ющей итерации
                else:
                    result.append('\\')
                    i += 1
            else:
                result.append('\\\\')
                i += 1
        else:
            result.append(raw[i])
            i += 1
    return ''.join(result)

files = glob.glob(DATA + '/*.json') + glob.glob(DATA + '/theory/*.json')

for path in files:
    with open(path, encoding='utf-8-sig') as f:
        raw = f.read()

    bad = find_bad_escapes(raw)
    if bad:
        print(f'FIXING {os.path.basename(path)}: {len(bad)} bad escape(s)')
        for pos, ch in bad[:5]:
            print(f'  pos {pos}: \\{ch!r}  context: {raw[max(0,pos-20):pos+20]!r}')
        fixed = fix_bad_escapes(raw)
        # Проверяем что теперь парсится
        try:
            json.loads(fixed)
        except Exception as e:
            print(f'  Still broken after fix: {e}')
            continue
        with open(path, 'w', encoding='utf-8') as f:
            f.write(fixed)
        print(f'  Saved OK')
    else:
        # Просто перезаписываем без BOM если был
        try:
            json.loads(raw)
            if raw.startswith('\ufeff'):
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(raw.lstrip('\ufeff'))
                print(f'BOM removed: {os.path.basename(path)}')
            else:
                print(f'OK: {os.path.basename(path)}')
        except Exception as e:
            print(f'ERROR {os.path.basename(path)}: {e}')

print('\nFinal check:')
for path in files:
    try:
        with open(path, encoding='utf-8') as f:
            json.load(f)
        print(f'  PASS {os.path.basename(path)}')
    except Exception as e:
        print(f'  FAIL {os.path.basename(path)}: {e}')
