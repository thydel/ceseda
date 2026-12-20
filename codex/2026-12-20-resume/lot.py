"""Codex, adapté du pilote. Depuis le projet :
python3 codex/2026-12-20-resume/lot.py DOSSIER DEBUT FIN MODE [a b]
Bornes à partir de zéro, fin exclue. Modes debut, lire a b, lot a b
(numéro|résumé sur chaque ligne de stdin), verifier. a et b sont
relatifs au dossier. Les notes identiques sont numérotées par tâche."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

base = Path(sys.argv[1])
start, stop = map(int,sys.argv[2:4])
assert __debug__ and base.is_dir()

source = Path('out/ceseda-text.json')
corpus = json.loads(source.read_text())
assert 0 <= start < stop <= len(corpus)
articles = corpus[start:stop]
notes = sorted({x['local']['nota_texte'] or '' for x in articles})
def next_id(i):
    return corpus[start+i]['id'] if start+i < len(corpus) else None

mode = sys.argv[4]


def validate(rows, expected):
    assert len(rows) == len(expected)
    for row, article in zip(rows, expected):
        summary = row['local']['resume']
        assert row == dict(id=article['id'], numero=article['numero'],
                           local=dict(resume=summary))
        assert isinstance(summary, str) and summary.strip() == summary
        assert 0 < len(summary.split()) < 120 and summary.endswith('.'), row
        assert not any(c in summary for c in '<>\n\t')
    assert len({r['id'] for r in rows}) == len(rows)


def save(path, rows, expected):
    validate(rows, expected)
    with tempfile.NamedTemporaryFile(dir=base, delete=False) as tmp:
        subprocess.run(['jq', '.'], input=json.dumps(rows).encode(),
                       stdout=tmp, check=True)
    file = Path(tmp.name)
    assert json.loads(file.read_text()) == rows
    if path.exists():
        assert path.read_bytes() == file.read_bytes()
        file.unlink()
    else:
        file.chmod(0o644)
        file.replace(path)


if mode == 'debut':
    assert len(corpus) == len({x['id'] for x in corpus}) == 2498
    print(articles[0]['numero'], articles[-1]['numero'], next_id(len(articles)))
    print(sum(len(x['local']['texte'])+len(x['local']['nota_texte'] or '') for x in articles))
    for i, note in enumerate(notes):
        print(i, note)
    assert subprocess.check_output(['git','hash-object',source,'src/ceseda-prompt.yaml'],
        text=True).split() == ['394b6764479dbef9fe9db095e82d73ea4ed82aea',
                               '0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155']
    for path in sorted(base.glob('lot-*.json'), key=lambda p: int(p.stem.split('-')[1])):
        _, first, last = path.stem.split('-')
        validate(json.loads(path.read_text()), articles[int(first)-1:int(last)])
        print(path.name, next_id(int(last)))
elif mode == 'verifier':
    rows = []
    for path in sorted(base.glob('lot-*.json'), key=lambda p: int(p.stem.split('-')[1])):
        rows.extend(json.loads(path.read_text()))
    save(base/'resume.json', rows, articles)
    validate(json.loads((base/'resume.json').read_text()), articles)
    ids = {x['id'] for x in rows}
    old = json.loads(Path('out/resume-partiel.json').read_text())
    print(len(ids), max(len(x['local']['resume'].split()) for x in rows),
          len(old), ids.intersection(x['id'] for x in old))
else:
    a,b = map(int,sys.argv[5:])
    assert 0 <= a < b <= len(articles)
    subset = articles[a:b]
    if mode == 'lire':
        prev = None
        for x in subset:
            if x['chemin'] != prev:
                prev = x['chemin']
                print('/'.join(prev))
            print(x['numero'], notes.index(x['local']['nota_texte'] or ''), x['local']['texte'])
    elif mode == 'lot':
        rows = []
        for line in sys.stdin:
            n,s = line.strip().split('|',1)
            rows.append(dict(id=subset[len(rows)]['id'],numero=n,local=dict(resume=s)))
        save(base/f'lot-{a+1:03}-{b:03}.json', rows, subset)
        print(b,next_id(b))
