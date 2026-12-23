# -*- coding: utf-8 -*-
"""Alimenta o P1 24.22.1, P1/P2 607, P1/P2 620 e M1 500 -- SFG PACT 4.5.

    python gen_alim_pact45.py
    python valida_alim_pact45.py

    pack_alim_tab_envoi_crrv4_1224.sql    -> pack_alim_tab_envoi_crrv4_SFG.sql
    030_spool_Extract_CRRCORP_1222.sql    -> 030_spool_Extract_CRRCORP_SFG.sql

AS REGRAS (mapping do Corporate, coluna "Regle de gestion")
-----------------------------------------------------------
    P1 24.22.1, P1/P2 607, P1/P2 620    'N' fixo
    M1 500    o tipo de risco do engagement (ENG_CORP_P1, ENG_CORP_P2,
              CREDIT_P3) traduzido pela RE_PLANPRODUIT_LIQUIDITE

PORQUE HA UM NVL(..., 'N') A LER UMA COLUNA QUE JA E 'N'
-------------------------------------------------------
As linhas com FLAG_HN = 'O' (variantes 4 a 8 do P1) nao sao inseridas por este
package: vem do script hors NAT02, que nao esta no repositorio. Nessas a coluna
fica a NULL, e o 620 e obrigatorio.

PORQUE O M1 500 E UM MERGE
--------------------------
Uma subconsulta por linha do M1 lia a ENG_CORP_P1 tantas vezes quantas as
garantias. O MERGE le cada tabela uma vez. O P1 ganha ao P2 e o P2 ao P3; um
tipo de risco sem valor no SFG (SIG201, TRE100, TRE401, TRE504) fica em branco.

So se acrescentam linhas ao package, todas com a marca. No spool trocam-se tres
linhas, com a mesma largura. O script para se nao achar o que espera.
"""
import re
import sys

import enc

PACK_IN = 'pack_alim_tab_envoi_crrv4_1224.sql'
PACK_OUT = 'pack_alim_tab_envoi_crrv4_SFG.sql'
SPOOL_IN = '030_spool_Extract_CRRCORP_1222.sql'
SPOOL_OUT = '030_spool_Extract_CRRCORP_SFG.sql'
NL = '\r\n'
MARCA = '-- SFG PACT 4.5'
VERSAO = '2026-12-23a'

_N = "'N'"
# tabela: (quantos INSERT ha, [(coluna, expressao, referencia)])
INSERTS = {
    'ENG_CORP_P1': (2, [('IND_DERIV_COUV', _N, 'P1 24.22.1'),
                        ('IND_MULTI_FIN', _N, 'P1 607'),
                        ('IND_EXP_FINC', _N, 'P1 620')]),
    'ENG_CORP_P2': (1, [('IND_MULTI_FIN', _N, 'P2 607'),
                        ('IND_EXP_FINC', _N, 'P2 620')]),
    'ENG_CORP_P1_BIS': (8, [
        ('P1_24_22_1', "NVL(C_ENR.IND_DERIV_COUV, 'N')", 'P1 24.22.1'),
        ('P1_607', "NVL(C_ENR.IND_MULTI_FIN, 'N')", 'P1 607'),
        ('P1_620', "NVL(C_ENR.IND_EXP_FINC, 'N')", 'P1 620')]),
}

# Entra depois do ultimo UPDATE da p_alim_surete_M1.
ANCORA_M1 = ('where M1.MNT_INIT_SURETE_SING_CTRT is NULL;')
MERGE_M1 = """
\t\t -- M1 500 : plan produit liquidite, d'apres le type de risque de l'engagement
\t\t W_TABLE := 'SURETE_M1(8)';
\t\t MERGE INTO SURETE_M1 M1
\t\t USING (
\t\t\t SELECT E.ID_ENGAGEMENT,
\t\t\t        MIN(R.CD_PROD_LIQ) KEEP (DENSE_RANK FIRST ORDER BY E.RANG) CD_PROD_LIQ
\t\t\t   FROM (SELECT ID_ENGAGEMENT, CD_TYPE_RISQUE, 1 RANG FROM ENG_CORP_P1
\t\t\t          UNION ALL
\t\t\t         SELECT ID_ENGAGEMENT, CD_TYPE_RISQUE, 2 RANG FROM ENG_CORP_P2
\t\t\t          UNION ALL
\t\t\t         SELECT ID_ENGAGEMENT, CD_TYPE_RISQUE, 3 RANG FROM CREDIT_P3) E,
\t\t\t        RE_PLANPRODUIT_LIQUIDITE R
\t\t\t  WHERE R.CD_TYPE_RISQUE (+) = E.CD_TYPE_RISQUE
\t\t\t  GROUP BY E.ID_ENGAGEMENT
\t\t ) S
\t\t ON (M1.ID_ENGAGEMENT = S.ID_ENGAGEMENT)
\t\t WHEN MATCHED THEN UPDATE SET M1.CD_PROD_LIQ = S.CD_PROD_LIQ;"""

# (linha de hoje, expressao nova). A largura e a mesma.
SPOOL = [
    ("       RPAD(' ', 1)||';'||   -- P2 607       NOVO",
     "       RPAD(NVL(C_ENR.IND_MULTI_FIN,'N'), 1)||';'||   -- P2 607       NOVO"),
    ("       RPAD(' ', 1)||';'||   -- P2 620       NOVO",
     "       RPAD(NVL(C_ENR.IND_EXP_FINC,'N'), 1)||';'||   -- P2 620       NOVO"),
    ("       RPAD(' ', 12)||';'||   -- M1 500       NOVO",
     "       RPAD(TRANSLATE(NVL(C_ENR.CD_PROD_LIQ,' '), ';', '.'), 12)||';'||"
     "   -- M1 500       NOVO"),
]
CAB_SPOOL = '-- GERADO por gen_spool_1222.py e gen_spool_paves.py -- nao editar a mao.'


def mascara(t):
    """O texto com comentarios e cadeias em branco, nas mesmas posicoes."""
    def branco(m):
        return re.sub(r'[^\r\n]', ' ', m.group(0))
    return re.sub(r"--[^\r\n]*|/\*.*?\*/|'(?:[^']|'')*'", branco, t, flags=re.S)


def nivel0(m, i, padrao):
    """A primeira posicao >= i onde `padrao` aparece fora de parenteses."""
    d = 0
    for x in re.finditer(r'[()]|' + padrao, m[i:], re.I):
        c = x.group(0)
        if c == '(':
            d += 1
        elif c == ')':
            d -= 1
        elif d == 0:
            return i + x.start()
    raise SystemExit('nao achei %s' % padrao)


def fecha(m, i):
    """A posicao do ')' que fecha o '(' da posicao i."""
    d = 0
    for x in re.finditer(r'[()]', m[i:]):
        d += 1 if x.group(0) == '(' else -1
        if d == 0:
            return i + x.start()
    raise SystemExit('parentese por fechar')


def pontos(m, tabela):
    """[(posicao do ')' da lista, posicao do FROM)] de cada INSERT na tabela."""
    out = []
    for x in re.finditer(r'\bINSERT\s+INTO\s+(?:DDREX\.)?%s\s*\(' % tabela, m,
                         re.I):
        a = fecha(m, x.end() - 1)
        out.append((a, nivel0(m, a + 1, r'\bFROM\b')))
    return out


def inicio_linha(t, p):
    i = t.rfind(NL, 0, p) + len(NL)
    if t[i:p].strip():
        raise SystemExit('esperava so espacos antes de: %r' % t[i:p + 20])
    return i


def package():
    t, cod = enc.le(PACK_IN)
    if MARCA in t:
        raise SystemExit('%s ja tem a marca' % PACK_IN)
    m = mascara(t)
    ins = []
    for tab, (n, cols) in INSERTS.items():
        ps = pontos(m, tab)
        if len(ps) != n:
            raise SystemExit('%s: esperava %d INSERT, achei %d'
                             % (tab, n, len(ps)))
        for a, f in ps:
            for p, texto in ((a, '%s'), (f, None)):
                ls = []
                for col, expr, ref in cols:
                    s = col if texto else '%s AS %s' % (expr, col)
                    ls.append('        ,%s  %s - %s' % (s, MARCA, ref))
                ins.append((inicio_linha(t, p), NL.join(ls) + NL))
    if t.count(ANCORA_M1) != 1:
        raise SystemExit('ancora do M1: %d vezes' % t.count(ANCORA_M1))
    p = t.index(ANCORA_M1) + len(ANCORA_M1)
    p = t.index(NL, p) + len(NL)
    merge = NL.join(('%s  %s' % (x, MARCA)) for x in MERGE_M1.split('\n')) + NL
    ins.append((p, merge))
    for p, s in sorted(ins, reverse=True):
        t = t[:p] + s + t[p:]
    enc.escreve(PACK_OUT, t, cod)
    print('   %-40s %d insercoes (%s)' % (PACK_OUT, len(ins), cod))


def spool():
    t, cod = enc.le(SPOOL_IN)
    for de, para in SPOOL:
        if t.count(de + NL) != 1:
            raise SystemExit('%d vezes no spool: %s' % (t.count(de + NL), de))
        t = t.replace(de + NL, para + NL)
    if t.count(CAB_SPOOL) != 1:
        raise SystemExit('cabecalho do spool')
    t = t.replace(CAB_SPOOL, CAB_SPOOL + NL + NL.join([
        '--',
        '-- SFG PACT 4.5, VERSAO %s (gen_alim_pact45.py): o P2 607, o P2 620 e'
        % VERSAO,
        '--                o M1 500 passam a ler a coluna. Mesma largura.']))
    enc.escreve(SPOOL_OUT, t, cod)
    print('   %-40s %d linhas trocadas (%s)' % (SPOOL_OUT, len(SPOOL), cod))


if __name__ == '__main__':
    package()
    spool()
    sys.exit(0)
