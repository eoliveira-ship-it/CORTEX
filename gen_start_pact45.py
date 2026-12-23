# -*- coding: utf-8 -*-
"""Gera as tabelas START do recouvrement e a do HISTC -- SFG PACT 4.5 V3.0.

    python gen_start_pact45.py
    python valida_start_pact45.py

O SFG manda criar quatro tabelas START "dans BTR et DDR", com o conteudo todo
listado no documento, mais uma tabela no HISTC do BTR para guardar o estado de
recouvrement do mes anterior.

AS QUATRO SAEM DOIS SCRIPTS, NAO UM
-----------------------------------
A mesma tabela nas duas bases nao da o mesmo script: o DDR tem modelo no
repositorio (030_create_table_BTR_OPE_PARTENAIRE_POOL.sql: TABLESPACE DDR_DATA,
roles ROLE_DDR_*) e o BTR nao tem nenhum. No script do BTR o tablespace e os
GRANT vao comentados -- um GRANT a um role que nao existe da ORA-01919 e para o
script COM AS TABELAS JA CRIADAS.

O QUE SE CORRIGIU DO DOCUMENTO, E PORQUE
----------------------------------------
Em duas das quatro (RS_DIFF_AMORTISS e RS_PRES_RECOUVREMENT) os cabecalhos do
SFG nao batem com os dados que estao por baixo.
Cada correccao esta marcada com -- SFG: no script gerado.

  1. CIDE_PRES_RECOUVREMENT -> CODE_PRES_RECOUVREMENT
     Gralha evidente: as outras tres dizem CODE_.
  2. LIB_MODE_CALC_INTERETS_FR -> LIB_DIFF_AMORTISS_EN
     O nome vem doutra tabela (modo de calculo de juros nao tem nada que ver
     com diferimento de amortizacao) e os dados por baixo sao ingles.
  3. RS_PRES_RECOUVREMENT: o cabecalho poe _EN na 2a coluna e nada na 3a, mas
     os dados tem o frances na 2a e o ingles na 3a. Seguiram-se OS DADOS.
  4. Os valores ingleses da RS_PRES_RECOUVREMENT vem no .docx com espacos
     inquebravel (U+00A0) no meio. Escrevem-se com espaco normal: um NBSP
     dentro de um valor de referencia nunca casaria num WHERE.

Nenhuma destas toca nos VALORES -- so nos nomes das colunas e num caracter de
espaco. Os codigos, os libelles e as linhas sao os do documento, letra a letra.
"""
import io
import re
import sys

NL = '\r\n'
DATA = '23/12/2026'
VERSAO = '2026-12-23b'

# Os tipos do formulario START (Formulaire START_CORTEX_PACT4.5_BTR_DDR.xls, aba
# "Desc technique"). O SFG nao os da. A aba so descreve duas das quatro tabelas,
# STATUT e TYPE; as outras duas seguem o mesmo molde.
CODIGO = 'CHAR(1 BYTE)'
LIBELLE = 'VARCHAR2(50 CHAR)'

DDR_OUT = '030_create_table_RS_RECOUVREMENT.sql'
BTR_OUT = 'BTR_create_table_RS_RECOUVREMENT.sql'
HISTC_OUT = 'BTR_create_table_HISTC_STATUT_RECOUV.sql'

# (tabela, codigo START, comentario, [(coluna, tipo, nota)], [linhas])
START = [
    ('RS_DIFF_AMORTISS', 'RB 0990 Z8IDDIAM',
     "P1/P2 22.222 - Indicateur differe d'amortissement",
     [('CODE_DIFF_AMORTISS', CODIGO, None),
      ('LIB_DIFF_AMORTISS_FR', LIBELLE, None),
      ('LIB_DIFF_AMORTISS_EN', LIBELLE,
       'SFG: o cabecalho diz LIB_MODE_CALC_INTERETS_FR, doutra tabela')],
     [('N', "ABSENCE D'UN DIFFERE D'AMORTISSEMENT", 'NO DEPRECIATION DEFERRAL'),
      ('Y', "PRESENCE D'UN DIFFERE D'AMORTISSEMENT",
       'PRESENCE OF DEPRECIATION DEFERRAL')]),

    ('RS_PRES_RECOUVREMENT', 'RB 0990 KVIDPRRC',
     'P1/P2 600 - Indicateur Presence de recouvrement',
     [('CODE_PRES_RECOUVREMENT', CODIGO,
       'SFG: o cabecalho diz CIDE_PRES_RECOUVREMENT'),
      ('LIB_PRES_RECOUVREMENT_FR', LIBELLE,
       'SFG: o cabecalho troca o _EN e o _FR; seguem-se os dados'),
      ('LIB_PRES_RECOUVREMENT_EN', LIBELLE, None)],
     [('Y', 'PRESENCE D UN RECOUVREMENT', 'PRESENCE OF A RECOVERY'),
      ('N', 'ABSENCE DE RECOUVREMENT', 'LACK OF A RECOVERY')]),

    ('RS_TYPE_RECOUVREMENT', 'RB 0990 KVTYRECO',
     "P1/P2 601 - Type de recouvrement a l'amiable ou contentieux",
     [('CODE_TYPE_REC', CODIGO, None),
      ('LIB_TYPE_REC_FR', LIBELLE, None),
      ('LIB_TYPE_REC_EN', LIBELLE, None)],
     [('1', 'RECOUVREMENT A L AMIABLE', 'AMICABLE RECOVERY'),
      ('2', 'CONTENTIEUX', 'LITIGATION')]),

    ('RS_STATUT_RECOUVREMENT', 'RB 0990 KVSTAREC',
     'P1 602 - Statut de recouvrement',
     [('CODE_STATUT_REC', CODIGO, None),
      ('LIB_STATUT_REC_FR', LIBELLE, None),
      ('LIB_STATUT_REC_EN', LIBELLE, None)],
     [('1', 'EN COURS', 'IN PROGRESS'),
      ('2', 'CLOTURE', 'FENCE'),
      ('3', 'EN SUSPENS', 'OUTSTANDING')]),
]

# A do HISTC. O SFG da duas colunas -- CODE_STATUT_REC e LIB_STATUT_REC_FR --
# e com essas duas a regra que a tabela serve NAO SE CONSEGUE ESCREVER: diz
# "pour chaque operation" e "par rapport a la valeur du mois precedent", e nao
# ha nem operacao nem mes. As tres primeiras sao acrescentadas por isso, e vao
# marcadas uma a uma. A LIB_STATUT_REC_FR fica porque o SFG a pede, mas e
# desnormalizada: ja esta na RS_STATUT_RECOUVREMENT.
HISTC_TAB = 'HISTC.OPE_STATUT_RECOUV'
HISTC_COLS = [
    ('DT_ARRETE', 'DATE', 'ACRESCENTADA: sem o mes nao ha "mois precedent"'),
    ('ID_OPERATION', 'VARCHAR2(15)', 'ACRESCENTADA: sem ela nao ha "chaque operation"'),
    ('CD_SYS_INT', 'VARCHAR2(5)',
     'ACRESCENTADA: a ID_OPERATION so e unica com o sistema de origem'),
    ('CODE_STATUT_REC', CODIGO, 'a unica do SFG que carrega valor'),
    ('LIB_STATUT_REC_FR', LIBELLE,
     'o SFG pede-a, mas repete a RS_STATUT_RECOUVREMENT'),
]


def q(s):
    return "'" + s.replace("'", "''") + "'"


def cabecalho(nome, objet, apl):
    r = '-' * 80

    def l(t):
        return '-- ' + t + ' ' * max(1, 75 - len(t)) + '--'

    return [r,
            '-- CAL-Version : 1.0' + ' ' * 57 + '--',
            r, r,
            l('Script        : %s' % nome),
            l('Objet         : %s' % objet),
            l(''),
            l('Type          : Script de creation de table Oracle'),
            r,
            l('Domaine       : RINT'),
            l('Application   : %s' % apl),
            r,
            l('Creation      : le %s par KLx Risque' % DATA),
            l(''),
            l('Modifications'),
            l('-------------'),
            l('%s CUNHAVI : SFG PACT 4.5 V3.0 - tables START recouvrement' % DATA),
            l(''),
            l('GENERE por gen_start_pact45.py -- VERSAO %s' % VERSAO),
            l('NAO EDITAR A MAO: correr o gerador outra vez.'),
            r, '']


def bloco(tab, codigo, objet, cols, linhas, base):
    """Uma tabela: CREATE, COMMENT, INSERT. O base diz 'DDR' ou 'BTR'."""
    n = max(len(c) for c, _t, _n in cols)
    L = ['-' * 80,
         '-- %s   (table START %s)' % (tab, codigo),
         '--   %s' % objet,
         '-' * 80,
         'CREATE TABLE %s' % tab,
         '(']
    for (c, t, nota) in cols:
        # A VIRGULA VAI EM TODAS, A ULTIMA INCLUIDA: a seguir vem sempre a
        # linha do CONSTRAINT. Sem ela da ORA-00907 na primeira tabela e o
        # script para -- com as outras tres por criar.
        linha = '    %-*s %s,' % (n, c, t)
        if nota:
            linha = '%-52s -- %s' % (linha, nota)
        L.append(linha)
    L += ['    CONSTRAINT PK_%s PRIMARY KEY (%s)' % (tab[:27], cols[0][0]),
          ')']
    if base == 'DDR':
        L += ['TABLESPACE DDR_DATA']
    else:
        L += ['-- A CONFIRMAR: o tablespace do esquema no BTR.',
              '--   Descomentar e por o nome certo, ANTES do ponto e virgula.',
              '--   TABLESPACE BTR_DATA']
    L += ['LOGGING', 'NOCACHE', 'NOPARALLEL;', '']
    L.append("COMMENT ON TABLE %s IS %s;" % (tab, q('%s (START %s)' % (objet, codigo))))
    L.append('')
    for c, _t, _n in cols:
        pass
    for c, lib_fr, lib_en in linhas:
        L.append('INSERT INTO %s (%s) VALUES (%s, %s, %s);'
                 % (tab, ', '.join(x for x, _t, _n in cols),
                    q(c), q(lib_fr), q(lib_en)))
    L.append('COMMIT;')
    L.append('')
    if base == 'DDR':
        L += ['CREATE OR REPLACE PUBLIC SYNONYM %s FOR %s;' % (tab, tab),
              'GRANT SELECT ON %s TO public;' % tab,
              'GRANT SELECT ON %s TO SASNOTES;' % tab,
              'GRANT SELECT ON %s TO ROLE_DDR_CS;' % tab,
              'GRANT SELECT, INSERT, UPDATE, DELETE ON %s TO ROLE_DDR_BAT;' % tab,
              'GRANT DEBUG ON %s TO ROLE_DDR_DEBUG;' % tab,
              'COMMIT;', '']
    else:
        L += ['-- A CONFIRMAR: os roles do BTR. Os nomes abaixo sao os do DDR,',
              '--   do unico modelo que temos. Um GRANT a um role inexistente',
              '--   da ORA-01919 e para o script COM A TABELA JA CRIADA.',
              '-- CREATE OR REPLACE PUBLIC SYNONYM %s FOR %s;' % (tab, tab),
              '-- GRANT SELECT ON %s TO public;' % tab,
              '-- GRANT SELECT, INSERT, UPDATE, DELETE ON %s TO ROLE_BTR_BAT;' % tab,
              '']
    return L


def grava(nome, linhas):
    io.open(nome, 'w', encoding='cp1252', newline='').write(NL.join(linhas) + NL)
    b = io.open(nome, 'rb').read()
    assert b.count(b'\r\n') == b.count(b'\n'), nome
    print('   %-46s %3d linhas, %d INSERT'
          % (nome, len(linhas), NL.join(linhas).count('INSERT INTO ')))


def main():
    for alvo, base, apl in ((DDR_OUT, 'DDR', '030  - Declarations Des Risques'),
                            (BTR_OUT, 'BTR', 'BTR  - Base des Transactions Risques')):
        L = cabecalho(alvo,
                      'Tables START du recouvrement - SFG PACT 4.5 V3.0',
                      apl)
        if base == 'BTR':
            L += ['-- As mesmas quatro tabelas do 030_create_table_RS_RECOUVREMENT.sql,',
                  '-- para a outra base. O SFG diz "a creer dans BTR et DDR".',
                  '']
        for tab, codigo, objet, cols, linhas in START:
            L += bloco(tab, codigo, objet, cols, linhas, base)
        grava(alvo, L)

    # a do HISTC
    L = cabecalho(HISTC_OUT,
                  'Statut de recouvrement du mois precedent, par operation',
                  'BTR  - Base des Transactions Risques')
    L += ['-- A REGRA QUE ESTA TABELA SERVE',
          '--   "Statut de recouvrement": para as operacoes KSP, se o',
          '--   CD_STATUT_RECOUV e IMP0 e o CODE_STATUT_REC de M-1 era nulo,',
          '--   entao nulo; se em M-1 era 1 ou 2, entao 2. Dai ser precisa uma',
          '--   leitura do mes anterior, operacao a operacao.',
          '--',
          '-- O QUE O SFG DA, E O QUE FALTA',
          '--   O SFG lista duas colunas: CODE_STATUT_REC e LIB_STATUT_REC_FR.',
          '--   Com essas duas a regra nao se escreve -- nao ha operacao nem',
          '--   mes. As tres primeiras colunas sao acrescentadas por isso e vao',
          '--   marcadas uma a uma. O NOME DA TABELA tambem e proposta nossa: o',
          '--   SFG diz so "une table dans HISTC de BTR".',
          '-' * 80,
          '']
    n = max(len(c) for c, _t, _n in HISTC_COLS)
    L += ['CREATE TABLE %s' % HISTC_TAB, '(']
    for i, (c, t, nota) in enumerate(HISTC_COLS):
        linha = '    %-*s %s,' % (n, c, t)
        L.append('%-52s -- %s' % (linha, nota))
    L += ['    CONSTRAINT PK_OPE_STATUT_RECOUV PRIMARY KEY',
          '        (DT_ARRETE, ID_OPERATION, CD_SYS_INT)',
          ')',
          '-- A CONFIRMAR: o tablespace do esquema HISTC no BTR.',
          '--   TABLESPACE HISTC_DATA',
          'LOGGING', 'NOCACHE', 'NOPARALLEL;', '',
          'CREATE INDEX IX_OPE_STATUT_RECOUV_ARR ON %s (DT_ARRETE);' % HISTC_TAB,
          '',
          "COMMENT ON TABLE %s IS %s;"
          % (HISTC_TAB, q('Statut de recouvrement du mois precedent, par '
                          'operation (SFG PACT 4.5)')),
          "COMMENT ON COLUMN %s.DT_ARRETE IS %s;"
          % (HISTC_TAB, q("Arrete auquel le statut se rapporte")),
          "COMMENT ON COLUMN %s.ID_OPERATION IS %s;"
          % (HISTC_TAB, q('Operation (BTR.OPE_OPERATION)')),
          "COMMENT ON COLUMN %s.CD_SYS_INT IS %s;"
          % (HISTC_TAB, q("Systeme d'origine de l'operation")),
          "COMMENT ON COLUMN %s.CODE_STATUT_REC IS %s;"
          % (HISTC_TAB, q('P1 602 - Statut de recouvrement '
                          '(RS_STATUT_RECOUVREMENT)')),
          "COMMENT ON COLUMN %s.LIB_STATUT_REC_FR IS %s;"
          % (HISTC_TAB, q('Libelle du statut, repris de '
                          'RS_STATUT_RECOUVREMENT')),
          '',
          '-- A CONFIRMAR: os roles do BTR (ver o BTR_create_table_RS_*.sql).',
          '-- GRANT SELECT, INSERT, UPDATE, DELETE ON %s TO ROLE_BTR_BAT;'
          % HISTC_TAB,
          '']
    grava(HISTC_OUT, L)

    print('   %d tabelas START x 2 bases, mais a do HISTC' % len(START))
    return 0


if __name__ == '__main__':
    sys.exit(main())
