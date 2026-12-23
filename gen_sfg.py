# -*- coding: utf-8 -*-
"""Gera a historizacao do SFG PACT 4.5 -- as tabelas novas e as colunas novas.

    python gen_sfg.py
    python valida_sfg.py

O QUE FAZ
---------
1. as tres tabelas de recepcao CRR.<T> das tabelas novas do FPCR;
2. as seis tabelas de historico (as tres x CRR_2A e CRR_10A);
3. os blocos de extraccao das tres no 030_spool_data.sql;
4. as tres procedures p_histo_* no pack_histo_crr.sql;
5. as colunas novas dos ALTER nas procedures que ja existem, para sete tabelas
   (SURETE_M3, BTR_TIERS, TIE_TIERS_C2, CREDIT_P3, ENG_CORP_P1, ENG_CORP_P2,
   SURETE_M1), nas duas listas de cada um dos dois INSERT -- 28 listas;
6. as colunas novas nos quatro blocos de spool que ja existem (BTR_TIERS,
   ENG_CORP_P1, ENG_CORP_P2, SURETE_M1), com o linesize corrigido.

Os nomes das colunas do P1, P2 e M1 vem do gen_p1p2_pact45.py: corre-se antes.

PARTE DO 1472, NAO DA PRODUCAO
------------------------------
As bases sao o 030_spool_data_1472.sql e o pack_histo_crr_1472.sql, nao os de
producao. Um package e um objecto inteiro: nao se instalam duas versoes dele.
Como o 1472 ja esta entregue e instala primeiro, esta entrega inclui-o. Se o
1472 for adiado, troca-se BASE_SPOOL/BASE_PACK pelos de producao e volta-se a
correr -- e so isso.

O QUE NAO ESTA AQUI, E PORQUE
-----------------------------
*  OS .ctl DO SQL*LOADER. O shell 745_CHARGEMENT_HISTO_9M_7ANS.sh mostra que
   cada tabela tem um $CTL/745_<TABELA>.ctl, mas nao ha nenhum .ctl no
   repositorio -- nem para as 180 tabelas que ja se carregam. Sem UM exemplo
   real, escrever um e adivinhar, e foi assim que o primeiro desenho do 1472
   correu mal. Pedir um a DSID.
*  OS BLOCOS DE SPOOL DA SURETE_M3, DA CREDIT_P3 E DA TIE_TIERS_C2. O
   pack_histo_crr historiza-as a partir de CRR.SURETE_M3, CRR.CREDIT_P3 e
   CRR.TIE_TIERS_C2, logo alguem escreve esses fluxos -- mas nao e nenhum dos
   spools que temos (030_spool_data.sql nem 030_spool_9M.sql). Falta o ficheiro.
*  AS COLUNAS DO CRR ADAPTE / MERCA. Saem do gen_merca_pact45.py. A
   A1_DEGRADE_GMBH nao tem historico no HCRR; pergunta C.2 a MOA.
"""
import io
import re
import sys

import enc

# ------------------------------------------------------------------ entrada
DDL_NOVAS = ['030_create_table_FPCR_CREDIT.sql',
             '030_create_table_RE_PLANPRODUIT_LIQUIDITE.sql',
             '030_create_table_RE_SEGMENT_CLI_LIQUIDITE.sql',
             # As 4 START do recouvrement entram pelo mesmo caminho: o SFG diz
             # "Toutes les nouvelles donnees creees sont a historiser dans
             # HCRR". So entra a versao do DDR -- o HCRR le do DDR, nao do BTR.
             '030_create_table_RS_RECOUVREMENT.sql']
ALTERS = ['030_alter_table_PACT45.sql', '030_alter_table_PACT45_P1P2.sql']

# Os tipos que se aceitam num DDL. O CHAR(n BYTE) e o VARCHAR2(n CHAR) sao os do
# formulario START; sem eles aqui a coluna era ignorada sem erro nenhum.
TIPO = (r'(VARCHAR2\(\d+(?: CHAR| BYTE)?\)|CHAR\(\d+(?: CHAR| BYTE)?\)'
        r'|NUMBER\([\d,]+\)|NUMBER|DATE)')

BASE_SPOOL = '030_spool_data_1472.sql'
BASE_PACK = 'pack_histo_crr_1472.sql'

# ------------------------------------------------------------------- saida
SPOOL_OUT = '030_spool_data_SFG.sql'
PACK_OUT = 'pack_histo_crr_SFG.sql'
DDL_CRR = '030_create_table_SFG_HCRR.sql'
DDL_HIS = '745_create_table_HIS_SFG.sql'

NL = '\r\n'
VERSAO = '2026-12-23a'
DATA = '17/12/2026'
HISTORICO = 'SFG PACT 4.5 - historisation FPCR'
REGUA = '-' * 78

# procedure por tabela. O Oracle nao passa dos 30 caracteres num identificador,
# e "p_histo_re_planproduit_liquidite" tem 32: por isso os dois nomes curtos.
PROCEDURES = {
    'FPCR_CREDIT': 'p_histo_fpcr_credit',
    'RE_PLANPRODUIT_LIQUIDITE': 'p_histo_re_planprod_liq',
    'RE_SEGMENT_CLI_LIQUIDITE': 'p_histo_re_segment_cli_liq',
    # As tres do recouvrement levam "_recouv" e nao "_recouvrement": o nome
    # inteiro, "p_histo_rs_statut_recouvrement", da exactamente 30 -- o limite
    # do Oracle. Ficar na risca nao se faz; corta-se de igual nas tres.
    'RS_DIFF_AMORTISS': 'p_histo_rs_diff_amortiss',
    'RS_PRES_RECOUVREMENT': 'p_histo_rs_pres_recouv',
    'RS_TYPE_RECOUVREMENT': 'p_histo_rs_type_recouv',
    'RS_STATUT_RECOUVREMENT': 'p_histo_rs_statut_recouv',
}
INDICES = {
    'FPCR_CREDIT': 'IX_HIS_FPCR_CREDIT_ARR',
    'RE_PLANPRODUIT_LIQUIDITE': 'IX_HIS_RE_PLANPROD_LIQ_ARR',
    'RE_SEGMENT_CLI_LIQUIDITE': 'IX_HIS_RE_SEGMENT_CLI_LIQ_ARR',
    'RS_DIFF_AMORTISS': 'IX_HIS_RS_DIFF_AMORTISS_ARR',
    'RS_PRES_RECOUVREMENT': 'IX_HIS_RS_PRES_RECOUV_ARR',
    'RS_TYPE_RECOUVREMENT': 'IX_HIS_RS_TYPE_RECOUV_ARR',
    'RS_STATUT_RECOUVREMENT': 'IX_HIS_RS_STATUT_RECOUV_ARR',
}
# As quatro que o ALTER toca E que o pack_histo_crr historiza. A
# SASNOTES.DDR_ENVOI_TIERS nao entra: nao ha HIS_DDR_ENVOI_TIERS.
HISTORIZADAS = ['SURETE_M3', 'BTR_TIERS', 'TIE_TIERS_C2', 'CREDIT_P3',
                'ENG_CORP_P1', 'ENG_CORP_P2', 'SURETE_M1']

# As que tem bloco no 030_spool_data.sql, e o nome do ficheiro que o bloco
# escreve: o do P1 e o do P2 nao tem o nome da tabela.
SPOOLS = {'BTR_TIERS': 'BTR_TIERS',
          'ENG_CORP_P1': 'ENG_ENCOURS_CORPORATE',
          'ENG_CORP_P2': 'ENG_ENCOURS_CORP_PNU',
          'SURETE_M1': 'SURETE_M1'}

MARCA = '-- SFG PACT 4.5'


# ------------------------------------------------------------------ leitura

def ls(t):
    return t.split('\r\n') if '\r\n' in t else t.split('\n')


def tabelas(caminho):
    """[(nome, [(coluna, tipo)])] de cada CREATE TABLE do ficheiro."""
    t, _ = enc.le(caminho)
    linhas = ls(t)
    out = []
    for i, l in enumerate(linhas):
        m = re.match(r'CREATE TABLE\s+([A-Za-z0-9_.]+)', l.strip(), re.I)
        if not m:
            continue
        cols = []
        for n in range(i + 1, len(linhas)):
            s = linhas[n].strip()
            if s.startswith(')'):
                break
            if s.startswith('CONSTRAINT'):
                continue
            c = re.match(r'([A-Z][A-Z0-9_]*)\s+'
                         + TIPO, s)
            if c:
                cols.append((c.group(1), c.group(2)))
        out.append((m.group(1), cols))
    return out


def alteracoes():
    """{tabela: [(coluna, tipo)]} a partir dos ALTER TABLE, sem o SASNOTES."""
    out = {}
    alvo = None
    for l in [x for f in ALTERS for x in ls(enc.le(f)[0])]:
        s = l.strip()
        if s.startswith('--'):
            continue
        m = re.match(r'ALTER TABLE\s+([A-Za-z0-9_.]+)\s+ADD', s, re.I)
        if m:
            alvo = m.group(1).upper()
            out.setdefault(alvo, [])
            continue
        if alvo:
            if s.startswith(');'):
                alvo = None
                continue
            c = re.match(r'([A-Z][A-Z0-9_]*)\s+'
                         + TIPO, s)
            if c:
                out[alvo].append((c.group(1), c.group(2)))
    return {k: v for k, v in out.items() if k in HISTORIZADAS}


# -------------------------------------------------------------- utilitarios

def larg(t):
    """Os mesmos octetos que o gen_hcrr.py conta."""
    if t.startswith(('VARCHAR2', 'CHAR')):
        return int(re.search(r'\((\d+)', t).group(1))
    if t == 'DATE':
        return 8                                 # YYYYMMDD, como a cadeia
    m = re.search(r'\(([\d,]+)\)', t)
    if not m:
        return 40
    p = m.group(1).split(',')
    ints, dec = int(p[0]), (int(p[1]) if len(p) > 1 else 0)
    return 1 + ints + (1 + dec if dec else 0)


def campo(nome, tipo):
    if tipo == 'DATE':
        return "to_char(%s, 'YYYYMMDD')" % nome
    return nome


def cabecalho(nome, objet, apl, origem):
    r = '-' * 80
    return [r,
            '-- CAL-Version : 1.0' + ' ' * 58 + '--',
            r, r,
            '-- Script        : %-60s--' % nome,
            '-- Objet         : %-60s--' % objet,
            '-- Type          : Script de creation de table Oracle' + ' ' * 10 + '--',
            r,
            '-- Domaine       : RINT' + ' ' * 55 + '--',
            '-- Application   : %-60s--' % apl,
            r,
            '-- Creation      : le %s par KLx Risque%s--' % (DATA, ' ' * 32),
            '-- Modifications' + ' ' * 62 + '--',
            '-- -------------' + ' ' * 62 + '--',
            '-- GENERE por gen_sfg.py a partir de %-42s--' % origem,
            '--   VERSAO %-65s--' % VERSAO,
            '--   NAO EDITAR A MAO: correr o gen_sfg.py outra vez.' + ' ' * 25 + '--',
            r, '']


def corpo_tabela(nome, cols, tablespace, indice=None):
    """CREATE TABLE sem constraints, com o tablespace e os GRANT comentados."""
    n = max(len(c) for c, _t in cols)
    L = ['CREATE TABLE %s' % nome, '(']
    for i, (c, t) in enumerate(cols):
        L.append('    %-*s %s%s' % (n, c, t, '' if i == len(cols) - 1 else ','))
    L += [')', 'LOGGING', 'NOCACHE', 'NOPARALLEL;', '',
          '-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.',
          '--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.',
          '--   TABLESPACE %s' % tablespace, '']
    if indice:
        L += ['CREATE INDEX %s ON %s (DT_ARRETE);' % (indice, nome), '']
    curto = nome.split('.')[-1]
    L += ['-- A CONFIRMAR COM A DSID: os roles do HCRR.',
          '--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a',
          '--   um role inexistente da ORA-01919 e para o script COM A TABELA',
          '--   JA CRIADA -- por isso nao se deixa activo as cegas.',
          '-- GRANT SELECT ON %s TO ROLE_DDR_CS;' % curto,
          '-- GRANT SELECT, INSERT, UPDATE, DELETE ON %s TO ROLE_DDR_BAT;' % curto,
          '-- GRANT DEBUG ON %s TO ROLE_DDR_DEBUG;' % curto,
          '']
    return L


# ------------------------------------------------------- as colunas de cada

def colunas_hcrr(nome, cols):
    """As colunas do lado HCRR. Sem DT_ARRETE na origem, acrescenta-se.

    E a convencao das tabelas de referencia da cadeia: o CRR.RS_DEF_METHODO tem
    DT_ARRETE e a RS_DEF_METHODO do DDR nao -- quem a poe e o spool, com o
    to_char(pack_utilitaire.f_calc_dt_arrete, 'YYYYMMDD') a abrir a linha.
    """
    if cols and cols[0][0] == 'DT_ARRETE':
        return list(cols)
    return [('DT_ARRETE', 'DATE')] + list(cols)


def arrete_do_spool(cols):
    """True se o DT_ARRETE tem de vir da funcao, por nao existir na tabela."""
    return not (cols and cols[0][0] == 'DT_ARRETE')


# ------------------------------------------------------------------ o spool

def bloco_spool(tab, cols):
    hc = colunas_hcrr(tab, cols)
    posto = arrete_do_spool(cols)
    linha = sum(larg(t) for _c, t in hc) + len(hc) - 1
    L = ['', '-' * 80,
         '-- %s : historisation de la %s dans HCRR' % (HISTORICO, tab),
         '--   %d colonnes, %d octets au maximum.' % (len(hc), linha),
         '--   GENERE por gen_sfg.py -- VERSAO %s' % VERSAO,
         '-' * 80,
         'SET linesize %d' % linha,
         'spool $SORTIE/030_FLUX_2M_%s.txt' % tab,
         '  select']
    for i, (c, t) in enumerate(hc):
        if i == 0 and posto:
            e = "to_char(pack_utilitaire.f_calc_dt_arrete, 'YYYYMMDD')"
        else:
            e = campo(c, t)
        L.append('  %s%s' % ("||'~'||" if i else '        ', e))
    L += ['  from %s;' % tab, 'spool off;']
    return L, linha


def patch_spool(linhas, tab, novas):
    """As colunas novas no bloco de spool da tabela, e o linesize a subir."""
    i = next((n for n, l in enumerate(linhas)
              if '030_FLUX_2M_%s.txt' % SPOOLS[tab] in l), None)
    if i is None:
        raise SystemExit('nao achei o bloco da %s em %s' % (tab, BASE_SPOOL))
    j = next(n for n in range(i, len(linhas))
             if linhas[n].strip().lower() == 'from %s;' % tab.lower())
    for c, t in reversed(novas):
        linhas.insert(j, "||'~'||%s %s" % (campo(c, t), MARCA))
    # O linesize: o SET mais proximo acima do spool.
    #
    # NAO SE REESCREVE A LINHA DE PRODUCAO, ACRESCENTA-SE UMA.
    # O SQL*Plus fica com o ultimo SET linesize que le, por isso basta por o
    # novo a seguir ao velho. Reescrever a linha dava uma linha a menos no diff
    # contra producao e tirava a prova do ponto 4 do valida_sfg.py -- "nada
    # removido nem alterado" -- que e o que garante que nao se mexeu em mais
    # nada num ficheiro de 1 MB que nao e nosso.
    k = next(n for n in range(i, 0, -1)
             if re.match(r'SET linesize\s+\d+', linhas[n].strip(), re.I))
    velho = int(re.search(r'(\d+)', linhas[k]).group(1))
    novo = velho + sum(1 + larg(t) for _c, t in novas)
    linhas.insert(k + 1,
                  'SET linesize %d %s (%d + %d colonnes)'
                  % (novo, MARCA, velho, len(novas)))
    return velho, novo


def escreve_spool(novas_tabs, alt):
    t, cod = enc.le(BASE_SPOOL)
    for tab in novas_tabs:
        if '030_FLUX_2M_%s.txt' % tab in t:
            raise SystemExit('%s ja extrai a %s' % (BASE_SPOOL, tab))
    linhas = ls(t)
    mexidos = {tab: patch_spool(linhas, tab, alt[tab]) for tab in SPOOLS}
    # os blocos novos entram antes do ultimo "spool off;"
    fim = max(n for n, l in enumerate(linhas) if l.strip() == 'spool off;')
    bloco = []
    larguras = {}
    for tab, cols in novas_tabs.items():
        b, w = bloco_spool(tab, cols)
        bloco += b
        larguras[tab] = w
    linhas[fim + 1:fim + 1] = bloco
    saida = marca(NL.join(linhas))
    io.open(SPOOL_OUT, 'w', encoding=cod, newline='').write(saida)
    return cod, larguras, mexidos


def marca(t):
    """A linha de historico no cabecalho, a seguir as Modifications."""
    alvo = '-- Modifications :'
    i = t.find(alvo)
    if i < 0:
        raise SystemExit('nao achei "%s" no cabecalho' % alvo)
    j = t.find(REGUA, i)
    if j < 0:
        raise SystemExit('nao achei a regua a seguir as Modifications')
    j = t.find(NL, j) + len(NL)
    l = '-- %s KLx_Risq : %s' % (DATA, HISTORICO)
    l = l + ' ' * max(1, 78 - len(l)) + '--'
    return t[:j] + l + NL + t[j:]


# --------------------------------------------------------------- o package

def bloco_procedure(tab, cols):
    """O esqueleto medido nas 180: o CRR_10A recebe o que SAI do CRR_2A."""
    proc = PROCEDURES[tab]
    his = 'HIS_' + tab
    hc = colunas_hcrr(tab, cols)
    r = '-' * 54
    L = ['', r,
         '-- nom : procedure %-34s--' % proc,
         '-- but : historisation de la table %-19s--' % tab.lower(),
         '-- auteur : %-42s--' % HISTORICO,
         '-- entree : /' + ' ' * 40 + '--',
         '-- retour : /' + ' ' * 40 + '--',
         '--   GENERE por gen_sfg.py -- ne pas editer a la main  --',
         r,
         'PROCEDURE %s IS' % proc,
         '    l_position varchar2(20);',
         '',
         'BEGIN',
         '    --rejeu',
         '    DELETE CRR_2A.%s WHERE DT_ARRETE = g_dt_arrete;' % his,
         '    COMMIT;',
         '',
         "    -- purge de la table d'historique 5 ans",
         "    l_position := 'purge 5 ans';",
         '    DELETE FROM CRR_10A.%s' % his,
         '     WHERE DT_ARRETE < add_months(g_dt_arrete, -g_nb_mois_purge_7ans);',
         '    COMMIT;']
    n = max(len(c) for c, _t in hc)
    for esq, fonte in (('CRR_2A', None), ('CRR_10A', 'CRR_2A.%s' % his)):
        L.append('')
        L += ["    -- historisation de l'arrete en cours"
              if fonte is None else
              "    -- historisation de l'arrete sur 5 ans",
              "    l_position := 'histo 2 ans';"
              if fonte is None else
              "    l_position := 'histo 5 ans';"]
        L.append('    INSERT INTO %s.%s' % (esq, his))
        L.append('    (')
        for i, (c, _t) in enumerate(hc):
            L.append('        %-*s%s' % (n, c, '' if i == len(hc) - 1 else ','))
        L.append('    )')
        L.append('    SELECT')
        for i, (c, _t) in enumerate(hc):
            L.append('        %-*s%s' % (n, c, '' if i == len(hc) - 1 else ','))
        if fonte is None:
            L.append('    FROM CRR.%s;' % tab)
        else:
            L.append('    FROM %s' % fonte)
            L.append('     WHERE DT_ARRETE'
                     ' < add_months(g_dt_arrete, -g_nb_mois_purge_2ans);')
        L.append('    COMMIT;')
    L += ['',
          "    -- purge de la table d'historique 2 ans",
          "    l_position := 'purge 2 ans';",
          '    DELETE FROM CRR_2A.%s' % his,
          '     WHERE DT_ARRETE < add_months(g_dt_arrete, -g_nb_mois_purge_2ans);',
          '    COMMIT;',
          '',
          'EXCEPTION',
          '    WHEN OTHERS THEN',
          '        ROLLBACK;',
          '        pack_utilitaire_7ans.DB_TRAITE_ERREUR(SQLERRM,',
          "            'proc %s:'||l_position, 50074);" % proc,
          'END %s;' % proc,
          '']
    return L


def patch_procedure(linhas, tab, novas):
    """As colunas novas nas quatro listas (INSERT e SELECT, 2A e 10A).

    Nao se reescreve nenhuma linha que ja la esteja: so se acrescentam linhas,
    com a indentacao da linha de cima, para o diff ficar legivel.

    Procura-se pelo INSERT na HIS_<tabela>, nao pelo nome da procedure: a
    ENG_CORP_P1 e a ENG_CORP_P2 estao na p_histo_eng_encours_corporate e a
    SURETE_M1 na p_histo_surete_pers, cada uma com outras tabelas ao lado.
    """
    j = len(linhas)
    pontos = []
    n = 0
    while n < j:
        if re.match(r'\s*INSERT INTO\s+CRR_(2A|10A)\.HIS_%s\b' % tab,
                    linhas[n], re.I):
            # o ")" que fecha a lista do INSERT
            fecha = next(k for k in range(n + 1, j) if linhas[k].strip() == ')')
            # o "from" que fecha a lista do SELECT
            de = next(k for k in range(fecha + 1, j)
                      if re.match(r'\s*from\s', linhas[k], re.I))
            pontos += [fecha, de]
            n = de
        n += 1
    if len(pontos) != 4:
        raise SystemExit('%s: achei %d pontos de insercao, esperava 4'
                         % (tab, len(pontos)))
    for p in sorted(pontos, reverse=True):
        base = linhas[p - 1]
        ind = re.match(r'\s*', base).group(0)
        for c, _t in reversed(novas):
            linhas.insert(p, '%s,%s %s' % (ind, c, MARCA))
    return len(pontos)


FIM = 'END pack_histo_crr;'


def escreve_pack(novas_tabs, alt):
    t, cod = enc.le(BASE_PACK)
    for tab, proc in PROCEDURES.items():
        if proc in t:
            raise SystemExit('%s ja tem a %s' % (BASE_PACK, proc))
    linhas = ls(t)

    # 1. as colunas novas nas procedures que ja existem
    feitos = {}
    for tab in HISTORIZADAS:
        feitos[tab] = patch_procedure(linhas, tab, alt[tab])

    # 2. as procedures novas, de tras para a frente
    t2 = NL.join(linhas)
    a = t2.find(FIM)
    b = t2.find(FIM, a + 1)
    if a < 0 or b < 0 or t2.find(FIM, b + 1) >= 0:
        raise SystemExit('esperava o "%s" exactamente 2 vezes' % FIM)
    corpo = ''
    decl = ''
    for tab, cols in novas_tabs.items():
        corpo += NL.join(bloco_procedure(tab, cols)) + NL
        decl += ('    PROCEDURE %s; %s' % (PROCEDURES[tab], MARCA)) + NL
    ib = t2.rfind(NL, 0, b) + len(NL)
    t2 = t2[:ib] + corpo + t2[ib:]
    ia = t2.rfind(NL, 0, a) + len(NL)
    t2 = t2[:ia] + decl + t2[ia:]

    io.open(PACK_OUT, 'w', encoding=cod, newline='').write(marca(t2))
    return cod, feitos


# ------------------------------------------------------------------- tabelas

def escreve_ddl(novas_tabs):
    L = cabecalho(DDL_CRR,
                  'Tables de reception des tables nouvelles du FPCR',
                  '745  - Historisation mensuelle du CRR',
                  ', '.join(f.replace('030_create_table_', '')
                            for f in DDL_NOVAS))
    L += ['-- Ou le SQL*Loader charge les fichiers 030_FLUX_2M_<T>.txt.',
          '-- Sans contraintes: le loader tourne avec errors=0 et une contrainte',
          '-- arreterait la chaine sur une ligne.', '']
    for tab, cols in novas_tabs.items():
        L += corpo_tabela(tab, colunas_hcrr(tab, cols), 'CRR_DATA')
    io.open(DDL_CRR, 'w', encoding='cp1252', newline='').write(NL.join(L) + NL)

    L = cabecalho(DDL_HIS,
                  "Tables d'historique 2 ans et 10 ans des tables du FPCR",
                  '745  - Historisation mensuelle du CRR',
                  ', '.join(f.replace('030_create_table_', '')
                            for f in DDL_NOVAS))
    for tab, cols in novas_tabs.items():
        for esq in ('CRR_2A', 'CRR_10A'):
            L += corpo_tabela('%s.HIS_%s' % (esq, tab),
                              colunas_hcrr(tab, cols),
                              '%s_DATA' % esq,
                              INDICES[tab] if esq == 'CRR_2A'
                              else INDICES[tab].replace('IX_', 'IX10_'))
    io.open(DDL_HIS, 'w', encoding='cp1252', newline='').write(NL.join(L) + NL)


# ---------------------------------------------------------------------- main

def main():
    novas = {}
    for f in DDL_NOVAS:
        for nome, cols in tabelas(f):
            novas[nome] = cols
    alt = alteracoes()

    print('tabelas novas:')
    for tab, cols in novas.items():
        print('   %-26s %2d colunas -> %2d no HCRR  (%s)'
              % (tab, len(cols), len(colunas_hcrr(tab, cols)),
                 PROCEDURES[tab]))
    print('colunas novas em tabelas que ja existem:')
    for tab in HISTORIZADAS:
        print('   %-26s %d: %s'
              % (tab, len(alt[tab]), ', '.join(c for c, _t in alt[tab])))

    escreve_ddl(novas)
    print('   %-44s %d tabelas de recepcao' % (DDL_CRR, len(novas)))
    print('   %-44s %d tabelas de historico' % (DDL_HIS, 2 * len(novas)))

    cod, larguras, mexidos = escreve_spool(novas, alt)
    print('   %-44s (de %s, %s)' % (SPOOL_OUT, BASE_SPOOL, cod))
    for tab, w in larguras.items():
        print('      %-26s linesize %d' % (tab, w))
    for tab, (velho, novo) in mexidos.items():
        print('      %-26s linesize %d -> %d' % (tab, velho, novo))

    cod, feitos = escreve_pack(novas, alt)
    print('   %-44s (de %s, %s)' % (PACK_OUT, BASE_PACK, cod))
    print('      %d procedures novas, %d listas acrescentadas nas antigas'
          % (len(novas), sum(feitos.values())))
    return 0


if __name__ == '__main__':
    sys.exit(main())
