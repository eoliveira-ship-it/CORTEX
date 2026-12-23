# -*- coding: utf-8 -*-
"""Gera as colunas do MERCA e preenche-as no fluxo ADAPTE -- SFG PACT 4.5 V3.0.

    python gen_merca_pact45.py
    python valida_merca_pact45.py

QUAL E A "TABLE D'INTEGRATION DU FICHIER MERCA"
----------------------------------------------
O SFG nao lhe da o nome, mas a notice com mapeamento (Notice PACTV4.5_Adapte_
Adapted_V45-mapping V2.xlsx, coluna "Table DDR") da: A1_DEGRADE_GMBH. O spool
confirma -- o 030_spool_Extract_CRRADAP_vPACT.sql tem tres blocos, e o codigo de
origem no campo 0.3 distingue-os --

    bloco 01   A_BTR / ACORE    FROM A1_CRRV4_DEGRADE
    bloco 02   A_BTR / ACORE    FROM A1_DEGRADE_AUTO
    bloco 03   A_MERCA          FROM A1_DEGRADE_GMBH     <-- este

So o 03 poe 'A_MERCA'. Logo a tabela e a A1_DEGRADE_GMBH. (O nome diz GMBH e o
fluxo diz MERCA; e assim que esta em producao, nao se mexe.)

SO SE PREENCHE O BLOCO 03
-------------------------
Os oito campos estao nos TRES blocos, todos como RPAD(' ', n) marcados NOVO.
Preenche-se so o do MERCA, porque o SFG responde a pergunta em texto:

    "Ces donnees ne seront pas alimentees pour les autres sources ?
     Reponse metier: Ces donnees ne seront pas alimentees pour les autres
     sources."

AS LARGURAS JA ESTAVAM CERTAS
-----------------------------
Os oito RPAD vazios ja tinham exactamente a largura que o SFG pede (1, 6, 2, 20,
12, 8, 8, 8). O RPAD mantem a largura seja qual for o valor, por isso a linha do
fluxo NAO MUDA DE TAMANHO -- e o valida_merca_pact45.py prova-o.

A DT_MATURITE VEM DO MATURITYDATE, E NAO DO QUE O SFG DIZ
--------------------------------------------------------
O SFG da CONTRACTVALUEDATE, coluna BC, para o A1 30 E para o A1 31. A notice com
mapeamento da MATURITYDATE para o A1 31, coluna BB (V2 de 23/12). Segue-se a
notice.

O A1 523 SAI SEMPRE 'N'
-----------------------
O SFG e a V2 da notice dizem os dois 'N'. O que falta saber e se e precisa a
coluna: o SFG lista-a, a notice nao lhe da nome. Fica criada ate a MOA responder.

O A1 500 SAI DO TIPO DE RISCO
-----------------------------
A V2 da notice manda traduzir o tipo de risco pela RE_PLANPRODUIT_LIQUIDITE. Aqui
o tipo de risco e o da propria linha MERCA (RISKTYPE, A1 2.0). Se a coluna
CD_PROD_LIQ vier preenchida na tabela, vale ela; se nao, a tabela de referencia.
Os quatro tipos sem valor (SIG201, TRE100, TRE401, TRE504) saem em branco. E uma
sub-consulta e nao um JOIN: um tipo de risco desconhecido nao pode tirar a linha
do fluxo. A chave da tabela garante no maximo um valor.

DOIS NOMES SAO DERIVADOS, NAO LIDOS
-----------------------------------
O SFG deixa o COLUMN_NAME em branco em dois dos oito. Vao marcados A CONFIRMAR:

  A1 523  IND_TIERS_CONNU  -- IND_ e o prefixo que o proprio SFG usa noutro
                              indicador (IND_DIFFAMORT, no P3C)
  A1 500  CD_PROD_LIQ      -- e o nome que o proprio SFG da a ESTA data no
                              FPCR 500, ja entregue na FPCR_CREDIT e na
                              RE_PLANPRODUIT_LIQUIDITE
"""
import io
import re
import sys

NL = '\r\n'
DATA = '23/12/2026'
VERSAO = '2026-12-23c'
REFERENCIA = 'RE_PLANPRODUIT_LIQUIDITE'

TABELA = 'A1_DEGRADE_GMBH'
BASE = '030_spool_Extract_CRRADAP_vPACT.sql'
SPOOL_OUT = '030_spool_Extract_CRRADAP_SFG.sql'
DDL_OUT = '030_alter_table_MERCA.sql'
MARCA = 'SFG PACT 4.5'

# (codigo A1, coluna, tipo oracle, largura no fluxo, campo MERCA, coluna xls,
#  derivado?)
CAMPOS = [
    ('A1 523', 'IND_TIERS_CONNU', 'VARCHAR2(1)', 1, None, None, True),
    ('A1 2.0', 'CD_TYPE_RISQUE', 'VARCHAR2(6)', 6, 'RISKTYPE', 'AY', False),
    ('A1 86.2', 'REF_ID_TIERS_CORP', 'VARCHAR2(2)', 2,
     'REFERENCEOFNATIONALID', 'BA', False),
    ('A1 86.3', 'ID_TIERS_CORP', 'VARCHAR2(20)', 20, 'NATIONALID', 'AZ', False),
    ('A1 500', 'CD_PROD_LIQ', 'VARCHAR2(12)', 12, None, None, True),
    ('A1 29', 'DT_ENGAGEMENT', 'DATE', 8, 'COMMITMENTDATE', 'BD', False),
    ('A1 30', 'DT_VAL_PRIS_EFF', 'DATE', 8, 'CONTRACTVALUEDATE', 'BC', False),
    ('A1 31', 'DT_MATURITE', 'DATE', 8, 'MATURITYDATE', 'BB', False),
]

# O SFG diz, para o A1 523, "mettre N par defaut".
DEFEITO = {'IND_TIERS_CONNU': "'N'"}


def detecta(caminho):
    b = io.open(caminho, 'rb').read()
    for cod in ('cp1252', 'utf-8'):
        try:
            b.decode(cod)
            return cod
        except UnicodeDecodeError:
            pass
    raise SystemExit('nao sei a codificacao de %s' % caminho)


def ddl():
    r = '-' * 80

    def l(t):
        return '-- ' + t + ' ' * max(1, 75 - len(t)) + '--'

    L = [r, '-- CAL-Version : 1.0' + ' ' * 57 + '--', r, r,
         l('Script        : %s' % DDL_OUT),
         l("Objet         : Colonnes MERCA du flux CRR ADAPTE - SFG PACT 4.5"),
         l(''),
         l('Type          : Script ALTER TABLE Oracle'),
         r,
         l('Domaine       : RINT'),
         l('Application   : 030  - Declarations Des Risques'),
         r,
         l('Creation      : le %s par KLx Risque' % DATA),
         l(''),
         l('Modifications'),
         l('-------------'),
         l('%s CUNHAVI : SFG PACT 4.5 V3.0 - 8 colonnes MERCA' % DATA),
         l(''),
         l('GENERE por gen_merca_pact45.py -- VERSAO %s' % VERSAO),
         l('NAO EDITAR A MAO: correr o gerador outra vez.'),
         r, '',
         '-- A %s e a tabela de integracao do ficheiro MERCA: e a unica dos' % TABELA,
         "-- tres blocos do fluxo ADAPTE que poe 'A_MERCA' no campo 0.3.",
         '--',
         '-- As larguras batem com os RPAD que ja estao no spool, vazios.',
         '-' * 80, '']
    n = max(len(c) for _a, c, _t, _w, _m, _x, _d in CAMPOS)
    L.append('ALTER TABLE %s ADD' % TABELA)
    L.append('(')
    for i, (a1, col, tipo, larg, mf, xls, deriv) in enumerate(CAMPOS):
        virg = ',' if i < len(CAMPOS) - 1 else ''
        nota = '%s, %d car.' % (a1, larg)
        if deriv:
            nota += ' -- NOME A CONFIRMAR: o SFG deixa-o em branco'
        L.append('    %-*s %-12s%s   -- %s' % (n, col, tipo, virg, nota))
    L.append(');')
    L.append('')
    for a1, col, _t, _w, mf, xls, deriv in CAMPOS:
        if mf:
            txt = '%s - do campo %s do ficheiro MERCA' % (a1, mf)
            if xls:
                txt += ' (coluna %s)' % xls
        else:
            txt = '%s' % a1
        L.append("COMMENT ON COLUMN %s.%s IS '%s';" % (TABELA, col, txt))
    L += ['COMMIT;', '',
          '-- A CONFIRMAR COM A MOA',
          '--   1. A1 31: o SFG diz CONTRACTVALUEDATE (coluna BC), o mesmo do',
          '--      A1 30. A notice com mapeamento V2 diz MATURITYDATE, coluna BB.',
          '--      Seguiu-se a notice.',
          '--   2. Os nomes IND_TIERS_CONNU e CD_PROD_LIQ sao derivados: o SFG',
          '--      deixa o COLUMN_NAME em branco nesses dois.',
          '--   3. A1 500: sem valor na tabela, o spool vai buscar a',
          '--      %s pelo CD_TYPE_RISQUE. A' % REFERENCIA,
          '--      notice V2 da a regra mas chama-lhe provisoria.',
          '--   4. A1 523: sai sempre N. Falta confirmar se a coluna e precisa.',
          '']
    return L


def expressao(col, tipo, larg):
    """Segue o padrao do proprio ficheiro, que ja usa TRANSLATE e NVL."""
    if tipo == 'DATE':
        return ("RPAD(TRANSLATE( NVL(to_char(C_ENR.%s, 'YYYYMMDD'), ' '), "
                "';', '.'), %d )" % (col, larg))
    if col == 'CD_PROD_LIQ':
        return ("RPAD(TRANSLATE( COALESCE(C_ENR.CD_PROD_LIQ, "
                "(SELECT R.CD_PROD_LIQ FROM %s R "
                "WHERE R.CD_TYPE_RISQUE = C_ENR.CD_TYPE_RISQUE), ' '), "
                "';', '.'), %d )" % (REFERENCIA, larg))
    d = DEFEITO.get(col, "' '")
    return ("RPAD(TRANSLATE( NVL(C_ENR.%s, %s), ';', '.'), %d )"
            % (col, d, larg))


def main():
    cod = detecta(BASE)
    linhas = io.open(BASE, encoding=cod, newline='').read().split('\n')

    # onde comeca o bloco do MERCA, e onde acaba
    ini = [i for i, l in enumerate(linhas) if "RPAD( 'A_MERCA'" in l]
    if len(ini) != 1:
        raise SystemExit('esperava 1 bloco A_MERCA, achei %d' % len(ini))
    ini = ini[0]
    fim = next(i for i, l in enumerate(linhas)
               if i > ini and l.startswith('FROM'))
    print('   bloco do MERCA: linhas %d a %d' % (ini + 1, fim + 1))

    por_a1 = {a1: (c, t, w) for a1, c, t, w, _m, _x, _d in CAMPOS}
    feitos = []
    for i in range(ini, fim):
        m = re.match(r"^(\s*)RPAD\(' ', (\d+)\)\|\|';'\|\|(\s*)-- (A1 [\d.]+)"
                     r"(\s+)NOVO\s*$", linhas[i])
        if not m:
            continue
        a1 = m.group(4)
        if a1 not in por_a1:
            continue
        col, tipo, larg = por_a1[a1]
        if int(m.group(2)) != larg:
            raise SystemExit('%s: o spool tem %s car. e o SFG pede %d'
                             % (a1, m.group(2), larg))
        # O \r VOLTA A POR-SE A MAO. A origem e CRLF, mas lemos com split('\n'),
        # o que deixa o '\r' no fim de cada elemento -- e o \s*$ do regex acima
        # come-o. Sem isto as 8 linhas reescritas ficavam em LF e o ficheiro de
        # producao saia com fins de linha misturados. O ponto 6 do
        # valida_merca_pact45.py conta-os.
        cr = '\r' if linhas[i].endswith('\r') else ''
        linhas[i] = ("%s%s||';'||%s-- %s%s%s%s"
                     % (m.group(1), expressao(col, tipo, larg), m.group(3),
                        a1, m.group(5), MARCA, cr))
        feitos.append((a1, col))

    if len(feitos) != len(CAMPOS):
        raise SystemExit('preenchi %d dos %d campos' % (len(feitos), len(CAMPOS)))

    io.open(SPOOL_OUT, 'w', encoding=cod, newline='').write('\n'.join(linhas))
    for a1, col in feitos:
        print('      %-9s -> %s' % (a1, col))

    L = ddl()
    io.open(DDL_OUT, 'w', encoding='cp1252', newline='').write(NL.join(L) + NL)
    print('   %-42s %d linhas, %d colunas' % (DDL_OUT, len(L), len(CAMPOS)))
    print('   %-42s (%s, como a origem)' % (SPOOL_OUT, cod))
    return 0


if __name__ == '__main__':
    sys.exit(main())
