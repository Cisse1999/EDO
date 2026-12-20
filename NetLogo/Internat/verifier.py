"""Contrôles des exports BehaviorSpace, avec ou sans les six lignes de métadonnées."""
from pathlib import Path
import csv
from statistics import mean
from collections import defaultdict

def lire(nom, nombre):
    lignes = Path(__file__).with_name(nom+'.csv').read_text(encoding='utf-8-sig').splitlines()
    debut = next(i for i, l in enumerate(lignes) if '[run number]' in l)
    groupes = defaultdict(list)
    for ligne in csv.DictReader(lignes[debut:]):
        groupes[ligne['[run number]']].append(ligne)
    assert len(groupes) == nombre
    for serie in groupes.values():
        assert len(serie) == 31
        deficit = pic = 0
        for jour, ligne in enumerate(serie):
            a = {k:int(v) for k,v in ligne.items() if v.isdigit()}
            assert a['jour'] == jour
            assert sum(a[k] for k in ('nb-s','nb-i','nb-r','nb-v')) == 763
            assert a['nb-i']+a['nb-r'] == a['cumul']
            cap = 5 if ligne.get('scenario') == 'Lits limites' else a.get('lits',20)
            assert a['nb-h'] == min(cap,a['demande'])
            assert a['manque'] == a['demande']-a['nb-h']
            deficit += a['manque']
            pic = max(pic,a['nb-i'])
            assert a['deficit']==deficit and a['pic']==pic
            if a.get('initiaux')==0: assert a['cumul']==0
            if float(ligne.get('beta',1.8))==0: assert a['cumul']==a['initiaux']
    return list(groupes.values())

if __name__ == '__main__':
    lire('limites',16)
    lire('demonstration',1)
    groupes = defaultdict(list)
    for serie in lire('comparaison',120):
        groupes[serie[-1]['scenario']].append(serie[-1])
    assert len(groupes)==6
    for nom, rows in groupes.items():
        assert {int(r['graine']) for r in rows} == set(range(1,21))
        print(nom, *(mean(int(r[k]) for r in rows) for k in ['pic','cumul','deficit']),sum(r['fin-vague']=='-1' for r in rows))
