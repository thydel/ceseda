import json, os, subprocess, tempfile
from pathlib import Path
root=Path('tmp/resume-003-luna')
source=json.loads(Path('out/ceseda-text.json').read_text())[200:300]
byid={a['id']:a for a in source}
updated=[]
def patch(rows):
    for row in rows:
        article=byid[row['id']]
        note=article['local'].get('nota_texte') or ''
        summary=row['local']['resume']
        if 'ces dispositions entrent en vigueur le 1er mai 2021' in note.lower() and '1er mai 2021' not in summary:
            summary += ' Ces dispositions sont entrées en vigueur le 1er mai 2021.'
            updated.append(article['numero'])
        if 'premier jour du douzième mois suivant' in note and article['numero']=='L343-11' and 'douzième mois' not in summary:
            summary += ' Ces dispositions s’appliquent à la date fixée par décret, au plus tard le premier jour du douzième mois suivant la publication de la loi.'
            updated.append(article['numero'])
        row['local']['resume']=summary
    return rows
def write(path, rows):
    for row in rows:
        s=row['local']['resume']
        assert 0 < len(s.split()) < 120 and s.endswith('.') and not any(c in s for c in '<>\n\t'), (row['numero'],len(s.split()))
    fd,tmp=tempfile.mkstemp(dir=root)
    with os.fdopen(fd,'wb') as out:
        subprocess.run(['jq','.'],input=json.dumps(rows,ensure_ascii=False).encode(),stdout=out,check=True)
    Path(tmp).replace(path)
for path in sorted(root.glob('lot-*.json')):
    write(path,patch(json.loads(path.read_text())))
write(root/'resume.json',patch(json.loads((root/'resume.json').read_text())))
print('Updated effective-date notes:',len(set(updated)), ', '.join(dict.fromkeys(updated)))
