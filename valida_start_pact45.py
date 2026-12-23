# -*- coding: utf-8 -*-
"""Confere as tabelas START do recouvrement CONTRA O .docx do SFG.

    python valida_start_pact45.py

Nao se comparam os scripts com o gen_start_pact45.py -- isso so provava que o
gerador concorda consigo proprio. Abre-se o .docx, leem-se as tabelas de
conteudo do documento, e compara-se linha a linha com os INSERT gerados.

Um libelle mal copiado nao da erro nenhum: o INSERT passa, a tabela fica com
"CONTENTIEU" em vez de "CONTENTIEUX", e o unico sitio onde isso aparece e num
relatorio para a CASA daqui a uns meses.
"""
import io
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

import gen_start_pact45 as G

DOCX = 'chamados/SFG CORTEX PACT 4.5-SFG V3.0.docx'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

erros = []


def mal(msg):
    erros.append(msg)
    print('  ERRO  %s' % msg)


def limpa(s):
    """O .docx traz espacos inquebraveis (U+00A0) dentro dos valores."""
    return re.sub(r'\s+', ' ', s.replace(u'\u00a0', ' ')).strip()


def do_docx():
    """{tabela: (codigo, [(codigo, lib_fr, lib_en)])} lido do documento."""
    z = zipfile.ZipFile(DOCX)
    raiz = ET.fromstring(z.read('word/document.xml'))
    out = {}
    for tbl in raiz.iter(W + 'tbl'):
        linhas = []
        for tr in tbl.findall(W + 'tr'):
            linhas.append([limpa(''.join(t.text or '' for t in tc.iter(W + 't')))
                           for tc in tr.findall(W + 'tc')])
        nome = codigo = None
        for l in linhas:
            if len(l) >= 2 and l[1].startswith('RB 0990'):
                codigo = l[1]
            if len(l) >= 2 and l[1].startswith('RS_'):
                nome = l[1]
        if not (nome and codigo):
            continue
        # as linhas de dados: a seguir a do cabecalho CODE.../CIDE...
        dados, visto = [], False
        for l in linhas:
            if len(l) == 3 and re.match(r'(CODE|CIDE)_', l[0]):
                visto = True
                continue
            if visto and len(l) == 3 and l[0] and all(l):
                dados.append(tuple(l))
        out[nome] = (codigo, dados)
    return out


def do_sql(caminho):
    """{tabela: [(valores do INSERT)]} dos scripts gerados."""
    t = io.open(caminho, encoding='cp1252').read()
    out = {}
    for m in re.finditer(r"INSERT INTO (\w+) \([^)]*\) VALUES \((.*?)\);", t):
        vals = [v.strip()[1:-1].replace("''", "'")
                for v in re.findall(r"'(?:[^']|'')*'", m.group(2))]
        out.setdefault(m.group(1), []).append(tuple(vals))
    return out


def colunas(caminho, tabela):
    t = io.open(caminho, encoding='cp1252').read()
    m = re.search(r'CREATE TABLE %s\s*\r?\n\(\r?\n(.*?)^\)' % re.escape(tabela),
                  t, re.S | re.M)
    if not m:
        return []
    cols = []
    for l in m.group(1).split('\n'):
        s = l.strip()
        if s.startswith('CONSTRAINT'):
            continue
        c = re.match(r'([A-Z][A-Z0-9_]*)\s+(VARCHAR2\([^)]*\)|CHAR\([^)]*\)'
                     r'|DATE|NUMBER\S*)', s)
        if c:
            cols.append((c.group(1), c.group(2)))
    return cols


def main():
    doc = do_docx()
    print('1) o que o .docx diz')
    for nome, (codigo, dados) in sorted(doc.items()):
        print('   %-24s %-18s %d linhas' % (nome, codigo, len(dados)))
    if len(doc) != len(G.START):
        mal('achei %d tabelas START no .docx, o gerador tem %d'
            % (len(doc), len(G.START)))

    print('2) os valores dos scripts, contra o .docx')
    for alvo in (G.DDR_OUT, G.BTR_OUT):
        sql = do_sql(alvo)
        for nome, (_codigo, dados) in sorted(doc.items()):
            tem = sql.get(nome)
            if tem is None:
                mal('%s nao tem a %s' % (alvo, nome))
                continue
            if len(tem) != len(dados):
                mal('%s %s: %d INSERT, o .docx tem %d linhas'
                    % (alvo, nome, len(tem), len(dados)))
                continue
            dif = [(i, a, b) for i, (a, b) in enumerate(zip(dados, tem), 1)
                   if a != b]
            if dif:
                i, a, b = dif[0]
                mal('%s %s linha %d: o .docx diz %r e o script diz %r'
                    % (alvo, nome, i, a, b))
            else:
                print('   %-40s %-24s %d linhas iguais'
                      % (alvo, nome, len(tem)))

    print('3) as duas bases levam exactamente a mesma coisa')
    a, b = do_sql(G.DDR_OUT), do_sql(G.BTR_OUT)
    if a != b:
        mal('o DDR e o BTR nao levam os mesmos dados')
    else:
        print('   %d tabelas, dados identicos nos dois scripts' % len(a))

    print('4) a tabela do HISTC')
    cols = colunas(G.HISTC_OUT, G.HISTC_TAB)
    nomes = [c for c, _t in cols]
    # as duas que o SFG lista tem de la estar
    for c in ('CODE_STATUT_REC', 'LIB_STATUT_REC_FR'):
        if c not in nomes:
            mal('a tabela do HISTC nao tem a %s, que o SFG lista' % c)
    # e as tres que a regra exige
    for c in ('DT_ARRETE', 'ID_OPERATION', 'CD_SYS_INT'):
        if c not in nomes:
            mal('a tabela do HISTC nao tem a %s, e sem ela a regra do mes '
                'anterior nao se escreve' % c)
    if not erros:
        print('   %s   %d colunas: %s'
              % (G.HISTC_TAB, len(cols), ', '.join(nomes)))

    print('5) sintaxe dos CREATE TABLE')
    # A linha antes do CONSTRAINT tem de acabar em virgula. Sem ela e
    # ORA-00907, e o script para a meio, com umas tabelas criadas e outras
    # nao. Nada nos pontos 1 a 4 apanha isto: os valores estao todos certos.
    for f in (G.DDR_OUT, G.BTR_OUT, G.HISTC_OUT):
        linhas = io.open(f, encoding='cp1252').read().split('\n')
        mau = 0
        for i, l in enumerate(linhas):
            if not l.strip().startswith('CONSTRAINT'):
                continue
            ant = re.sub(r'\s*--.*$', '', linhas[i - 1]).rstrip()
            if not ant.endswith(','):
                mal('%s linha %d: falta a virgula antes do CONSTRAINT (%s)'
                    % (f, i, ant.strip()))
                mau += 1
        if not mau:
            print('   %-46s virgulas certas' % f)

    print('6) os tipos do formulario START, e os textos cabem neles')
    for f in (G.DDR_OUT, G.BTR_OUT):
        sql = do_sql(f)
        for nome, _cod, _obj, _c, _l in G.START:
            tipos = [t for _n, t in colunas(f, nome)]
            if tipos != ['CHAR(1 BYTE)', 'VARCHAR2(50 CHAR)',
                         'VARCHAR2(50 CHAR)']:
                mal('%s %s: tipos %r' % (f, nome, tipos))
            for v in sql.get(nome, []):
                if len(v[0]) != 1 or max(len(v[1]), len(v[2])) > 50:
                    mal('%s %s: %r nao cabe' % (f, nome, v))
    if not erros:
        print('   CHAR(1 BYTE) e VARCHAR2(50 CHAR) nas 4 tabelas, nas 2 bases')

    print('7) codificacao e fins de linha')
    for f in (G.DDR_OUT, G.BTR_OUT, G.HISTC_OUT):
        raw = io.open(f, 'rb').read()
        if raw.count(b'\r\n') != raw.count(b'\n'):
            mal('%s tem fins de linha soltos' % f)
            continue
        try:
            raw.decode('cp1252')
        except UnicodeDecodeError:
            mal('%s nao e cp1252' % f)
            continue
        if b'\xa0' in raw:
            mal('%s tem um espaco inquebravel (U+00A0) dentro de um valor' % f)
            continue
        print('   %-46s cp1252, CRLF, sem NBSP' % f)

    print()
    print('erros: %d' % len(erros))
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
