# -*- coding: utf-8 -*-
"""Gera os ALTER TABLE dos 14 campos novos do P1, P2 e M1 -- SFG PACT 4.5 E02.

    python gen_p1p2_pact45.py
    python gen_sfg.py              (leva as colunas ao spool e ao historico)
    python valida_p1p2_pact45.py

DE ONDE VEM CADA COISA
----------------------
O SFG deixa o COLUMN_NAME em branco nas 14 linhas. O mapping do Corporate
(V45.01 - mapping_V3, coluna "Cible DDR") da as tabelas e dois nomes:

    22.222  IND_DIFF_AMORT      M1 500  CD_PROD_LIQ

Os outros sao PROPOSTA NOSSA, a partir do codigo tecnico da Notice V45.02, e vao
marcados A CONFIRMAR. Se a MOA mudar um nome, muda-se aqui e correm-se os tres
comandos acima.

*  "Table M1 DDR" e a SURETE_M1: e a que os spools de producao leem para o M1.
*  O P2 607 diz "Table Eng_Corp_P1" no mapping. E copia do P1: um campo do P2
   vai na ENG_CORP_P2.

PORQUE E UM SCRIPT A PARTE DO 030_alter_table_PACT45.sql
--------------------------------------------------------
O outro ja foi entregue. Acrescentar-lhe colunas obrigava a corre-lo outra vez,
e um ADD de uma coluna que ja existe da ORA-01430.

O QUE NAO ESTA AQUI
-------------------
A ALIMENTACAO. O 24.22.1, o 607, o 620 e o M1 500 enche-os o gen_alim_pact45.py;
o 22.222, o 600, o 601 e o 602 ficam a NULL, a espera da MOA.
"""
import io
import sys

NL = '\r\n'
DATA = '23/12/2026'
VERSAO = '2026-12-23b'
DDR_OUT = '030_alter_table_PACT45_P1P2.sql'
HCRR_OUT = '745_alter_table_PACT45_P1P2.sql'

_COMUNS = [
    ('600', 'IND_PRES_RECOUV', 1, 'Indicateur Presence de recouvrement', True),
    ('601', 'CD_TYP_RECOUV', 1,
     "Type de recouvrement a l'amiable ou contentieux", True),
    ('602', 'CD_STAT_RECOUV', 1, 'Statut de recouvrement', True),
    ('607', 'IND_MULTI_FIN', 1,
     'Indicateur de multi financement par plusieurs entites', True),
    ('620', 'IND_EXP_FINC', 1,
     'Indicateur Exposition financee en devise locale', True),
]
_DIFF = ('22.222', 'IND_DIFF_AMORT', 1, "Indicateur differe d'amortissement",
         False)

# {tabela: (objeto, [(ref, coluna, largura, dado, nome proposto por nos?)])}
TABELAS = {
    'ENG_CORP_P1': ('P1', [
        _DIFF,
        ('24.22.1', 'IND_DERIV_COUV', 1, 'Indicateur derive en couverture',
         True)] + _COMUNS),
    'ENG_CORP_P2': ('P2', [_DIFF] + _COMUNS),
    'SURETE_M1': ('M1', [
        ('500', 'CD_PROD_LIQ', 12, 'Plan Produit Liquidite', False)]),
}


def cabecalho(nome, objet, apl):
    r = '-' * 80

    def l(t):
        return '-- ' + t + ' ' * max(1, 75 - len(t)) + '--'

    return [r, '-- CAL-Version : 1.0' + ' ' * 57 + '--', r, r,
            l('Script        : %s' % nome),
            l('Objet         : %s' % objet),
            l(''),
            l('Type          : Script de modification de tables Oracle'),
            r,
            l('Domaine       : RINT'),
            l('Application   : %s' % apl),
            r,
            l('Creation      : le %s par KLx Risque' % DATA),
            l(''),
            l('Modifications'),
            l('-------------'),
            l('%s CUNHAVI : SFG PACT 4.5 - ajout colonnes P1, P2 et M1' % DATA),
            l(''),
            l('GENERE por gen_p1p2_pact45.py -- VERSAO %s' % VERSAO),
            l('NAO EDITAR A MAO: correr o gerador outra vez.'),
            r,
            '-- NOME A CONFIRMAR = proposta nossa, a espera da MOA (pergunta A.1).',
            '-- Correr ANTES do pack_alim_tab_envoi_crrv4.sql, que alimenta 24.22.1, 607,',
            '-- 620 e M1 500. As de 22.222, 600, 601 e 602 ficam a NULL por agora.',
            r, '']


def alter(alvo, objeto, cols):
    n = max(len(c) for _r, c, _w, _d, _p in cols)
    L = ['-- %s' % alvo, 'ALTER TABLE %s ADD' % alvo, '(']
    for i, (ref, col, w, _d, proposto) in enumerate(cols):
        tipo = 'VARCHAR2(%d)%s' % (w, ',' if i < len(cols) - 1 else '')
        L.append('    %-*s %-13s -- %s %s%s'
                 % (n, col, tipo, objeto, ref,
                    '  NOME A CONFIRMAR' if proposto else ''))
    L += [');', '']
    for ref, col, _w, dado, _p in cols:
        L.append("COMMENT ON COLUMN %s.%s IS '%s %s - %s';"
                 % (alvo, col, objeto, ref, dado.replace("'", "''")))
    L.append('')
    return L


def grava(nome, L):
    io.open(nome, 'w', encoding='cp1252', newline='').write(NL.join(L) + NL)
    print('   %-38s %d ALTER TABLE' % (nome, NL.join(L).count('ALTER TABLE ')))


def main():
    L = cabecalho(DDR_OUT, 'Colonnes nouvelles PACT 4.5 (exigence E02 P1, P2, M1)',
                  '030  - Declarations Des Risques')
    for tab, (obj, cols) in TABELAS.items():
        L += alter(tab, obj, cols)
    grava(DDR_OUT, L + ['COMMIT;'])

    L = cabecalho(HCRR_OUT, 'Colonnes nouvelles P1, P2, M1 - historisation',
                  '745  - Historisation mensuelle du CRR')
    for tab, (obj, cols) in TABELAS.items():
        for alvo in ('CRR.' + tab, 'CRR_2A.HIS_' + tab, 'CRR_10A.HIS_' + tab):
            L += alter(alvo, obj, cols)
    grava(HCRR_OUT, L + ['COMMIT;'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
