# -*- coding: utf-8 -*-
"""Fix invalid escape sequences in algebra.json (single backslash before LaTeX commands)."""
import re, os

path = r'd:\session\study-site\data\theory\algebra.json'

with open(path, encoding='utf-8-sig') as f:
    raw = f.read()

print(f'Read {len(raw)} chars')

# Find all single backslashes that are NOT followed by a valid JSON escape char.
# Valid after backslash: " \ / b f n r t u
# Everything else (like \t in \times, \s in \sum, etc.) is invalid.
# We need to double them: \ -> \\

valid_after = set('"\\\/bfnrtu')

result = []
i = 0
fixes = 0
while i < len(raw):
    ch = raw[i]
    if ch == '\\':
        if i + 1 < len(raw):
            nxt = raw[i + 1]
            if nxt in valid_after:
                # valid escape — keep as-is
                result.append('\\')
                result.append(nxt)
                i += 2
            else:
                # invalid escape — double the backslash
                result.append('\\\\')
                fixes += 1
                i += 1  # nxt will be processed next iteration
        else:
            result.append('\\\\')
            fixes += 1
            i += 1
    else:
        result.append(ch)
        i += 1

fixed = ''.join(result)
print(f'Fixed {fixes} invalid escapes')

# Validate
import json
try:
    data = json.loads(fixed)
    print(f'Valid JSON, {len(data)} entries')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(fixed)
    print('Saved.')
except Exception as e:
    print(f'Still invalid: {e}')
    # Show context around error
    # Try to find position
    import re as re2
    m2 = re2.search(r'char (\d+)', str(e))
    if m2:
        pos = int(m2.group(1))
        print(f'Context: {fixed[max(0,pos-30):pos+30]!r}')
