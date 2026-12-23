# -*- coding: utf-8 -*-
"""Confere os ALTER do P1, P2 e M1 CONTRA O MAPPING DO CORPORATE.

    python valida_p1p2_pact45.py

Le-se o .xlsx da MOA, nao o gerador: a referencia existe no objecto certo, a
largura e a da notice, e os nomes que o mapping da sao os que se usaram.
"""
import glob
import io
import re
import sys

import openpyxl

import enc
import gen_p1p2_pact45 as G

MAPPING = 'chamados/SFG/Notice*Corporate*mapping_V3.xlsx'
erros = []


def mal(msg):
    erros.append(msg)
    print('  ERRO  %s' % msg)


def alters(caminho):
    t = io.open(caminho, encoding='cp1252').read().replace('\r\n', '\n')
    out = {}
    for m in re.finditer(r'ALTER TABLE (\S+) ADD\n\(\n(.*?)\n\);', t, re.S):
        ls = [re.sub(r'\s*--.*$', '', l).strip() for l in m.group(2).split('\n')]
        for i, l in enumerate(ls):
            if l.endswith(',') != (i < len(ls) - 1):
                mal('%s %s: virgula errada em "%s"' % (caminho, m.group(1), l))
        out[m.group(1)] = [tuple(l.rstrip(',').split()) for l in ls]
    return out


def main():
    ws = openpyxl.load_workbook(glob.glob(MAPPING)[0], data_only=True)['PACT Corp']
    nota = {}
    for r in ws.iter_rows(min_row=3, values_only=True):
        nota[str(r[4]).strip()] = r

    print('1) contra o mapping: referencia, largura e nome')
    for tab, (obj, cols) in G.TABELAS.items():
        for ref, col, w, _d, proposto in cols:
            r = nota.get('%s %s' % (obj, ref))
            if r is None:
                mal('%s %s nao existe na notice' % (obj, ref))
                continue
            if int(r[28]) != w:
                mal('%s %s: a notice da %s car., aqui %d' % (obj, ref, r[28], w))
            texto = '%s %s' % (r[11] or '', r[14] or '')
            if proposto == (col in texto):
                mal('%s %s: %s marcado proposto=%s e o mapping diz outra coisa'
                    % (obj, ref, col, proposto))
    n = sum(len(c) for _o, c in G.TABELAS.values())
    if n != 14:
        mal('sao %d campos e o SFG lista 14' % n)
    if not erros:
        print('   14 campos, larguras da notice, 3 nomes lidos e 11 propostos')

    print('2) os dois scripts')
    ddr, hcrr = alters(G.DDR_OUT), alters(G.HCRR_OUT)
    for tab, (_o, cols) in G.TABELAS.items():
        ref = [(c, 'VARCHAR2(%d)' % w) for _r, c, w, _d, _p in cols]
        if ddr.get(tab) != ref:
            mal('%s: %r' % (tab, ddr.get(tab)))
        for alvo in ('CRR.' + tab, 'CRR_2A.HIS_' + tab, 'CRR_10A.HIS_' + tab):
            if hcrr.get(alvo) != ref:
                mal('%s: %r' % (alvo, hcrr.get(alvo)))
    if not erros:
        print('   %d tabelas no DDR e %d no HCRR, as mesmas colunas'
              % (len(ddr), len(hcrr)))

    print('3) nenhuma destas colunas ja existe em producao')
    # O bloco de spool e a lista do INSERT dizem as colunas que a tabela tem.
    # Uma repetida dava ORA-01430, e as outras do mesmo ALTER nao entravam.
    pack = enc.le('pack_histo_crr_1472.sql')[0].upper()
    for tab, (_o, cols) in G.TABELAS.items():
        m = re.search(r'INSERT INTO CRR_2A\.HIS_%s\b.*?FROM CRR\.%s;'
                      % (tab, tab), pack, re.S)
        tem = set(re.findall(r'[A-Z][A-Z0-9_]+', m.group(0)))
        for _r, c, _w, _d, _p in cols:
            if c in tem:
                mal('%s ja tem a %s' % (tab, c))
    if not erros:
        print('   14 nomes livres')

    print('4) codificacao e fins de linha')
    for f in (G.DDR_OUT, G.HCRR_OUT):
        b = io.open(f, 'rb').read()
        b.decode('cp1252')
        if b.count(b'\r\n') != b.count(b'\n'):
            mal('%s tem fins de linha soltos' % f)
        else:
            print('   %-38s cp1252, CRLF' % f)
    print()
    print('erros: %d' % len(erros))
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
