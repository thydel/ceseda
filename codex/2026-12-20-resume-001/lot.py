"""Codex, resume-001. Depuis le projet : lot.py lire 0 10, lot.py lot 0 10
(une ligne par numéro et synthèse sur stdin), puis lot.py verifier."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

base = Path(__file__).resolve().parent
source = Path('out/ceseda-text.json')
corpus = json.loads(source.read_text())
articles = corpus[:100]
mode = sys.argv[1]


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
    assert [corpus[i]['numero'] for i in (0,99,100)] == ['L110-1','L251-5','L251-6']
    assert subprocess.check_output(['git','hash-object',source,'src/ceseda-prompt.yaml'],
        text=True).split() == ['394b6764479dbef9fe9db095e82d73ea4ed82aea',
                               '0c5fdbeeb888fa5f69f9bfe591dfe1fe78c4d155']
    for path in sorted(base.glob('lot-*.json')):
        _, first, last = path.stem.split('-')
        validate(json.loads(path.read_text()), articles[int(first)-1:int(last)])
        print(path.name, corpus[int(last)]['id'])
elif mode == 'verifier':
    rows = []
    for path in sorted(base.glob('lot-*.json')):
        rows.extend(json.loads(path.read_text()))
    save(base/'resume.json', rows, articles)
    validate(json.loads((base/'resume.json').read_text()), articles)
    ids = {x['id'] for x in rows}
    old = json.loads(Path('out/resume-partiel.json').read_text())
    print(len(ids), max(len(x['local']['resume'].split()) for x in rows),
          len(old), ids.intersection(x['id'] for x in old))
else:
    a,b = map(int,sys.argv[2:])
    assert 0 <= a < b <= 100
    subset = articles[a:b]
    if mode == 'lire':
        prev = None
        for x in subset:
            if x['chemin'] != prev:
                prev = x['chemin']
                print('/'.join(prev))
            print(x['numero'], x['local']['texte'], x['local']['nota_texte'] or '')
    elif mode == 'lot':
        rows = []
        for line in sys.stdin:
            n,s = line.strip().split(' ',1)
            rows.append(dict(id=subset[len(rows)]['id'],numero=n,local=dict(resume=s)))
        save(base/f'lot-{a+1:03}-{b:03}.json', rows, subset)
        print(b,corpus[b]['id'])
