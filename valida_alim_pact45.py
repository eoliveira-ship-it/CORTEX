# -*- coding: utf-8 -*-
"""Confere a alimentacao do P1 24.22.1, P1/P2 607, 620 e M1 500.

    python valida_alim_pact45.py [package] [spool]

Conta colunas e expressoes de cada INSERT por um caminho proprio (nao usa as
funcoes do gerador): uma a mais de um lado da ORA-00913 / ORA-00947, e trocar a
ordem das duas nao da erro nenhum.
"""
import re
import sys

import enc
import gen_p1p2_pact45 as COLS

PACK = sys.argv[1] if len(sys.argv) > 1 else 'pack_alim_tab_envoi_crrv4_SFG.sql'
SPOOL = sys.argv[2] if len(sys.argv) > 2 else '030_spool_Extract_CRRCORP_SFG.sql'
PACK_BASE = 'pack_alim_tab_envoi_crrv4_1224.sql'
SPOOL_BASE = '030_spool_Extract_CRRCORP_1222.sql'
MARCA = '-- SFG PACT 4.5'
erros = []

ESPERA = {
    'ENG_CORP_P1': (2, {'IND_DERIV_COUV': "'N'", 'IND_MULTI_FIN': "'N'",
                        'IND_EXP_FINC': "'N'"}),
    'ENG_CORP_P2': (1, {'IND_MULTI_FIN': "'N'", 'IND_EXP_FINC': "'N'"}),
    'SURETE_M1': (1, {}),
    'ENG_CORP_P1_BIS': (8, {
        'P1_24_22_1': "NVL(C_ENR.IND_DERIV_COUV, 'N')",
        'P1_607': "NVL(C_ENR.IND_MULTI_FIN, 'N')",
        'P1_620': "NVL(C_ENR.IND_EXP_FINC, 'N')"}),
}


def mal(msg):
    erros.append(msg)
    print('  ERRO  %s' % msg)


def limpa(t):
    """Tira os comentarios, sem tocar no que esta entre plicas."""
    return re.sub(r"('(?:[^']|'')*')|--[^\n]*|/\*.*?\*/",
                  lambda m: m.group(1) or ' ', t, flags=re.S)


def itens(s, i, fim):
    """Itens separados por virgula a partir de i, ate `fim` fora de parenteses."""
    out, cur, d, q = [], '', 0, False
    while True:
        c = s[i]
        if c == "'":
            q = not q
        if not q:
            if d == 0 and (c == fim if len(fim) == 1 else
                           re.match(r'%s\b' % fim, s[i:i + 9], re.I)
                           and not re.match(r'\w', s[i - 1])):
                return out + [cur.strip()], i
            d += (c == '(') - (c == ')')
            if c == ',' and d == 0:
                out.append(cur.strip())
                cur = ''
                i += 1
                continue
        cur += c
        i += 1


def main():
    bruto, cod = enc.le(PACK)
    base, cod_base = enc.le(PACK_BASE)
    t = limpa(bruto.replace('\r\n', '\n'))

    print('1) cada INSERT: colunas = expressoes, e os campos novos no par certo')
    for tab, (n, novos) in ESPERA.items():
        ms = list(re.finditer(r'\bINSERT\s+INTO\s+(?:DDREX\.)?%s\s*\(' % tab, t,
                              re.I))
        if len(ms) != n:
            mal('%s: %d INSERT, esperava %d' % (tab, len(ms), n))
        for k, m in enumerate(ms, 1):
            cols, i = itens(t, m.end(), ')')
            cols = [c.upper() for c in cols]
            s = re.compile(r'\s*SELECT\s+(DISTINCT\s+)?', re.I).match(t, i + 1)
            exprs, _ = itens(t, s.end(), 'FROM')
            if len(cols) != len(exprs):
                mal('%s #%d: %d colunas e %d expressoes'
                    % (tab, k, len(cols), len(exprs)))
            if len(set(cols)) != len(cols):
                mal('%s #%d: coluna repetida' % (tab, k))
            par = dict(zip(cols, exprs))
            for c, e in novos.items():
                lido = re.sub(r'\s+AS\s+\w+$', '', par.get(c, 'FALTA'))
                if lido != e:
                    mal('%s #%d: %s recebe %s' % (tab, k, c, lido))
        if not erros:
            print('   %-16s %d INSERT, %d campos novos em cada'
                  % (tab, n, len(novos)))

    print('2) o M1 500')
    a = t.upper().index('PROCEDURE P_ALIM_SURETE_M1 IS')
    proc = re.sub(r'\s+', ' ', t[a:t.upper().index('END P_ALIM_SURETE_M1', a)])
    mg = re.search(r'MERGE INTO SURETE_M1 M1 USING \((.*)\) S ON \(M1\.ID_ENGAGE'
                   r'MENT = S\.ID_ENGAGEMENT\) WHEN MATCHED THEN UPDATE SET '
                   r'M1\.CD_PROD_LIQ = S\.CD_PROD_LIQ;', proc)
    if not mg:
        mal('nao ha o MERGE do CD_PROD_LIQ na p_alim_surete_M1')
    else:
        u = mg.group(1)
        if re.findall(r'(\d) RANG FROM (\w+)', u) != [
                ('1', 'ENG_CORP_P1'), ('2', 'ENG_CORP_P2'), ('3', 'CREDIT_P3')]:
            mal('as tres tabelas do mapping nao estao na ordem')
        if 'R.CD_TYPE_RISQUE (+) = E.CD_TYPE_RISQUE' not in u:
            mal('a juncao a RE_PLANPRODUIT_LIQUIDITE mudou')
        # sem isto havia duas linhas por engagement: ORA-30926
        if not u.strip().endswith('GROUP BY E.ID_ENGAGEMENT'):
            mal('falta o GROUP BY: o MERGE dava ORA-30926')
        if proc.index('MERGE INTO SURETE_M1') < proc.index('INSERT INTO SURETE_M1'):
            mal('o MERGE corre antes do INSERT')
        if proc.index('MERGE INTO SURETE_M1') > proc.index('EXCEPTION'):
            mal('o MERGE ficou dentro do EXCEPTION')
        if u.count('(') != u.count(')'):
            mal('parenteses do MERGE')
    if not erros:
        print('   depois do INSERT, uma linha por engagement, P1 > P2 > P3')

    print('3) as colunas existem nos ALTER e na tabela _BIS')
    for tab in ('ENG_CORP_P1', 'ENG_CORP_P2', 'SURETE_M1'):
        tem = {c for _r, c, _w, _d, _p in COLS.TABELAS[tab][1]}
        usa = set(ESPERA[tab][1]) or {'CD_PROD_LIQ'}
        if usa - tem:
            mal('%s: %s nao esta no ALTER' % (tab, usa - tem))
    bis = enc.le('ENG_CORP_P1_BIS.sql')[0]
    for c in ESPERA['ENG_CORP_P1_BIS'][1]:
        if not re.search(r'^\s+%s\s+VARCHAR2\(1\)' % c, bis, re.M):
            mal('a _BIS nao tem a %s' % c)

    print('4) sem as linhas marcadas, o package e o do 1224')
    resto = ''.join(x for x in bruto.splitlines(True) if MARCA not in x)
    if resto != base or cod != cod_base:
        mal('ha diferencas fora das linhas marcadas')
    if re.search(r'(?<!\r)\n', bruto):
        mal('fim de linha sem CR')

    print('5) o spool: tres campos trocados, mesma largura')
    s, cs = enc.le(SPOOL)
    b, cb = enc.le(SPOOL_BASE)
    if cs != cb or re.search(r'(?<!\r)\n', s):
        mal('codificacao ou fim de linha do spool')
    corpo = lambda x: x[x.index('\r\nselect'):].split('\r\n')  # noqa: E731
    s1, b1 = corpo(s), corpo(b)
    dif = [(x, y) for x, y in zip(b1, s1) if x != y]
    if len(s1) != len(b1) or len(dif) != 3:
        mal('o spool muda %d linhas, esperava 3' % len(dif))
    lidos = {}
    for x, y in dif:
        w = [re.search(r", (\d+)\)\|\|';'\|\|   -- (\S+ \S+) ", z).groups()
             for z in (x, y)]
        if w[0] != w[1]:
            mal('largura ou campo mudou: %s -> %s' % (x.strip(), y.strip()))
        lidos[w[1][1]] = re.search(r'C_ENR\.(\w+)', y).group(1)
    if lidos != {'P2 607': 'IND_MULTI_FIN', 'P2 620': 'IND_EXP_FINC',
                 'M1 500': 'CD_PROD_LIQ'}:
        mal('campos lidos: %r' % lidos)
    # cada coluna tem de estar no bloco da tabela que a tem
    txt = '\n'.join(s1)
    for col, tab in (('IND_MULTI_FIN', 'ENG_CORP_P2'),
                     ('IND_EXP_FINC', 'ENG_CORP_P2'), ('CD_PROD_LIQ', 'SURETE_M1')):
        p = txt.find('C_ENR.' + col)
        m = re.compile(r'\n\s*from\s+(\w+)', re.I).search(txt, max(p, 0))
        if p < 0 or m.group(1).upper() != tab:
            mal('%s lida do bloco errado' % col)
    for c in ('P1_24_22_1', 'P1_607', 'P1_620'):
        if len(re.findall(r'NVL\(%s,' % c, txt)) != 6:
            mal('%s nao e lido nos 6 blocos do P1' % c)

    print('\nerros: %d' % len(erros))
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
