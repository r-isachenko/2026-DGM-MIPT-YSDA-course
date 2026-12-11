"""Build the notebook, slide-by-slide teaching script and coverage report."""
from pathlib import Path
import base64,json,re,hashlib,html
import nbformat
ROOT=Path(__file__).resolve().parents[1];D=json.loads((ROOT/'source/slides.json').read_text());slides=D['slides'];refs=D['refs']
repo='https://github.com/r-isachenko/2026-DGM-MIPT-YSDA-course'
def mathtext(x):return x.replace(r'\(', '$').replace(r'\)', '$').replace('<br>','\n\n')
cells=[];script=['# Семинар 13 · Финальный рекап курса','MIPT / YSDA · Осенний семестр 2026 · 55 слайдов','Заметки соответствуют номерам слайдов и ячеек notebook. В HTML нажмите **N**, чтобы открыть их рядом со слайдом. Конкретная дата занятия не назначена.\n','Это рекап пройденных семинаров 1–12. Сохранённые результаты переиспользованы; новых GPU-прогонов здесь нет. Аналитические графики помечены как иллюстрации.\n']
for i,s in enumerate(slides,1):
 parts=[f'# {i:02d} · '+s['title'].replace('\n',' — ')]
 if i==1:parts+=[f'[Course repository]({repo}) · [Download HTML]({repo}/raw/refs/heads/main/seminars/seminar13/seminar13.slides.html)\n\nDownload the HTML and open it locally; all figures and fonts are embedded.']
 if s['text']:parts.append(mathtext(s['text']))
 attachments={};names=s.get('figures') or ([s['figure']] if s.get('figure') else [])
 for j,name in enumerate(names):
  if name.endswith('.svg'):name=name[:-4]+'.png'
  p=ROOT/'assets'/name;mime='image/jpeg' if p.suffix=='.jpg' else 'image/png';data=base64.b64encode(p.read_bytes()).decode()
  attachments[name]={mime:data}
  label=s.get('figure_labels',[s.get('caption') or s['title']])[j]
  parts.append(f'![{label}](attachment:{name})')
 if s.get('steps'):parts.append('\n'.join(f'{j}. **{head}.** {mathtext(body)}' for j,(head,body) in enumerate(s['steps'],1)))
 if s.get('table'):
  rows=s['table'];parts.append('\n'.join(['| '+' | '.join(rows[0])+' |','| '+' | '.join(['---']*len(rows[0]))+' |']+['| '+' | '.join(row)+' |' for row in rows[1:]]))
 if s['eq']:parts.append('$$\n'+(r'\begin{gathered}'+r'\\[5pt]'.join(s['eq'])+r'\end{gathered}' if len(s['eq'])>1 else s['eq'][0])+'\n$$')
 if s.get('question'):parts.append('**Discuss:** '+s['question']+'\n\n<details><summary>Reveal observation</summary>\n\n'+s['observation']+'\n\n</details>')
 parts.append('**Takeaway:** '+mathtext(s['takeaway']))
 parts.append('Sources: '+' · '.join(f'[{refs[k][0]}]({refs[k][1]})' for k in s['refs']))
 c=nbformat.v4.new_markdown_cell('\n\n'.join(parts));c['id']=f'recap-{i:02d}';c['metadata']={'slideshow':{'slide_type':'slide'},'source_seminars':s['seminars'],'speaker_notes_ru':s['notes']+'\n\nПереход: '+s['transition']};
 if attachments:c['attachments']=attachments
 cells.append(c)
 script += [f'## Слайд {i:02d} · '+s['title'].replace('\n',' — '),s['notes']]
 if s.get('question'):script+=['**Вопрос аудитории:** '+s['question'],'**Ответ / наблюдение:** '+s['observation']]
 if s['transition']:script+=['**Переход:** '+s['transition']]
 script+=['**Источники:** '+' · '.join(f'[{refs[k][0]}]({refs[k][1]})' for k in s['refs']),'']
nb=nbformat.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'},'title':'Seminar 13 · Final course recap','course':'MIPT / YSDA · Autumn 2026'})
nbformat.validate(nb);nbformat.write(nb,ROOT/'seminar13.ipynb')
(ROOT/'seminar13_script.md').write_text('\n\n'.join(script).rstrip()+'\n')
coverage={str(n):[i for i,s in enumerate(slides,1) if n in s['seminars'] and i not in (1,2,55)] for n in range(1,13)}
assert all(coverage.values())
report=['# Source coverage','The twelve seminars were reviewed through 22 theory and practice notebooks. Duplicate VAE material in seminars 3 and 4 is consolidated. The recap covers the seminar sequence, not every separate lecture or every code cell.','| Seminar | Recap slides |','| --- | --- |']
report += [f'| {n} | '+', '.join(map(str,indices))+' |' for n,indices in coverage.items()]
report += ['\n## Scope and semantic checks','- Reviewed: objective signs, flow direction, score/noise scaling, Langevin factor of two, DDIM time indices, guidance conventions, source figure captions, training versus sampling, frozen versus trainable components.','- The selected MNIST comparison uses a 200-step schedule, as labeled in the saved output.','- Portraits are two saved seeds, not a measured truncation sweep. Gaussian KL, Langevin and solver plots are explicitly illustrative.','- Correct SDXL base and refiner attachments were selected by their original notebook names (xl.png and refiner.png).','- No lecture sources, PDFs, merged artifacts or other seminar artifacts are modified. No neighboring lecture Recap or Summary is affected.','- The README publication change exposes Seminar 13 only; other unpublished rows remain hidden.','- No new GPU experiment is run. Existing outputs are reused as teaching examples, not current model rankings.']
(ROOT/'source/COVERAGE.md').write_text('\n'.join(report)+'\n')
# Verify attachments and output freshness independently of visual layout.
for c in cells:
 for name in re.findall(r'attachment:([^\s)]+)',c['source']):assert name in c.get('attachments',{}),name
used=set(n for s in slides for n in (s.get('figures') or ([s['figure']] if s.get('figure') else [])))
manifest=json.loads((ROOT/'assets/sources.json').read_text())
for item in manifest:
 assert hashlib.sha256((ROOT/'assets'/item['file']).read_bytes()).hexdigest()==item['sha256']
report={'slides':len(slides),'notebook_cells':len(cells),'figures_on_slides':sum(bool(s.get('figure') or s.get('figures')) for s in slides),'semesters':'Autumn 2026','source_seminars':coverage,'attachment_references_valid':True,'source_image_hashes_valid':True}
(ROOT/'source/validation.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='source_seminars'}))
