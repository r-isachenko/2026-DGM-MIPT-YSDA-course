"""Write slides.json and the self-contained notebook (theory cells + practice)."""
from pathlib import Path
import json, base64, io, contextlib, ast, sys, os
from content import SLIDES, REFS
from practice import CELLS

ROOT = Path(__file__).resolve().parents[1]
(ROOT / 'source/slides.json').write_text(json.dumps(dict(slides=SLIDES, refs=REFS), ensure_ascii=False, indent=2))


def attachment(name):
    p = ROOT / 'assets' / name
    if p.stat().st_size > 400_000:
        from PIL import Image
        im = Image.open(p).convert('RGB')
        im.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format='JPEG', quality=91, optimize=True)
        return {'image/jpeg': base64.b64encode(buf.getvalue()).decode()}
    return {'image/png': base64.b64encode(p.read_bytes()).decode()}


def md_cell(s, i):
    title = s['title'].replace('\n', ' ')
    text = ('# ' if i == 0 else '## ') + title + '\n\n'
    if s['text']:
        text += s['text'].replace('<br>', '\n\n') + '\n\n'
    attachments = {}
    shown = ([(s['figure'], s.get('caption', ''))] if s.get('figure') else []) + list(zip(s.get('figures') or [], s.get('figure_labels') or []))
    shown += [(s['strip'], '')] if s.get('strip') else []
    shown += [(n, 'Additional figure: ' + label) for n, label in s.get('extras', [])]
    for name, label in shown:
        if name.endswith(('.mp4', '.webm', '.gif')):
            text += f'[▶ {label or title}](assets/{name})\n\n'
            continue
        key = name.replace('/', '_')
        attachments[key] = attachment(name)
        text += f'![{label or title}](attachment:{key})\n\n'
        if label:
            text += f'*{label}*\n\n'
    for name, body in s.get('steps', []) or []:
        text += f'- **{name}.** {body}\n'
    if s.get('steps'):
        text += '\n'
    for name, rows in s.get('columns', []) or []:
        text += '### ' + name + '\n\n' + '\n'.join(f'**{a}:** {b}  ' for a, b in rows) + '\n\n'
    if s.get('table'):
        rows = s['table']
        text += '| ' + ' | '.join(rows[0]) + ' |\n| ' + ' | '.join(['---'] * len(rows[0])) + ' |\n'
        text += '\n'.join('| ' + ' | '.join(r) + ' |' for r in rows[1:]) + '\n\n'
    for label, note, eq in s.get('derivation', []) or []:
        text += f'**{label}.** {note}\n\n$$\n{eq}\n$$\n\n'
    for eq in s['eq']:
        text += '$$\n' + eq + '\n$$\n\n'
    if s.get('question'):
        text += '**Discuss:** ' + s['question'] + '\n\n**Observation:** ' + s['observation'] + '\n\n'
    if s.get('details'):
        text += '*' + s['details'] + '*\n\n'
    if s['takeaway']:
        text += '**Takeaway:** ' + s['takeaway'].replace('<br>', ' · ') + '\n\n'
    if s['refs']:
        text += 'Sources: ' + ' · '.join(f'[{REFS[k][0]}]({REFS[k][1]})' for k in s['refs']) + '\n'
    notes = s['notes'] + ('\n\nПереход: ' + s['transition'] if s.get('transition') else '')
    cell = dict(cell_type='markdown', source=text.splitlines(True),
                metadata={'slideshow': {'slide_type': 'slide'}, 'speaker_notes': notes})
    if attachments:
        cell['attachments'] = attachments
    return cell


def make_notebook():
    cells = [md_cell(s, i) for i, s in enumerate(SLIDES)] + CELLS
    ns, count = {}, 0
    cwd = os.getcwd()
    os.chdir(ROOT / 'source')
    try:
        for c in cells:
            if c['cell_type'] != 'code':
                continue
            src = ''.join(c['source'])
            ast.parse(src)
            if 'cpu' in c['metadata'].get('tags', []):
                count += 1
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    exec(compile(src, '<cpu-lab>', 'exec'), ns)
                c['execution_count'] = count
                c['outputs'] = [dict(output_type='stream', name='stdout', text=buf.getvalue().splitlines(True))]
    finally:
        os.chdir(cwd)
    for j, c in enumerate(cells):
        c['id'] = f's12-{j:03d}'
    nb = dict(cells=cells, nbformat=4, nbformat_minor=5,
              metadata={'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                        'language_info': {'name': 'python', 'version': '3.11'},
                        'colab': {'name': 'seminar12.ipynb', 'provenance': []},
                        'seminar': {'number': 12, 'date': '2026-12-10', 'course': 'MIPT / YSDA 2026', 'gpu_experiments_executed': False}})
    (ROOT / 'seminar12.ipynb').write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n')
    print(f'Notebook: {len(cells)} cells, {count} CPU cells executed')


if __name__ == '__main__':
    if '--notebook' in sys.argv:
        make_notebook()
    print(f'Slide content: {len(SLIDES)} slides')
