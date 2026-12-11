"""Refresh only the cards block of the latest README, preserving other edits."""
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import json
import re
import xml.etree.ElementTree as ET

root = Path('profile')
readme = Path('README.md')
text = readme.read_text(encoding='utf-8')
for name in ('stats', 'top-langs', 'streak'):
    digest = hashlib.sha256((root / f'{name}.svg').read_bytes()).hexdigest()[:12]
    text = re.sub(rf'\./profile/{name}\.svg(?:\?v=[a-f0-9]+)?', f'./profile/{name}.svg?v={digest}', text)
stats = ET.parse(root / 'stats.svg').getroot()
description = ' '.join(stats.itertext())
commit = re.search(r'Total Commits[^:]*:\s*(\d+)', description)
streak = ET.parse(root / 'streak.svg').getroot()
total = next((node.text for node in streak.iter() if node.tag.endswith('}text') and node.get('class') == 'stat'), None)
assert commit and total and total.isdigit(), 'Unexpected provider format; preserve README'
stamp = datetime.fromisoformat(json.loads((root / 'updated.json').read_text(encoding='utf-8'))['generatedAt']).astimezone(ZoneInfo('America/Sao_Paulo')).strftime('%d/%m/%Y às %H:%M')
note = f'<sub>Última geração: {stamp} (Brasília). {commit[1]} contribuições por commits no ano; {total} contribuições no calendário. São medidas diferentes. O streak segue os dias registrados pelo GitHub.</sub>'
text, count = re.subn(r'(?s)(<!-- profile-cards-status:start -->).*?(<!-- profile-cards-status:end -->)', lambda m: m[1]+'\n'+note+'\n'+m[2], text)
assert count == 1, 'Missing status marker'
readme.write_text(text, encoding='utf-8')
