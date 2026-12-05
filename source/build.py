from pathlib import Path
import json
root=Path(__file__).parent
courses=json.loads((root/'curriculum.json').read_text(encoding='utf-8'))
assert len(courses)==7
data=json.dumps(courses,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
template=(root/'template.html').read_text(encoding='utf-8')
(root.parent/'site'/'index.html').write_text(template.replace('__DATA__',data),encoding='utf-8')
