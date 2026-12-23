# -*- coding: utf-8 -*-
"""Confere as colunas do MERCA e o fluxo ADAPTE preenchido.

    python valida_merca_pact45.py

O QUE ISTO TEM DE PROVAR
------------------------
O fluxo ADAPTE e posicional: cada campo tem uma largura fixa e a CASA conta as
posicoes. Se uma expressao nova mudar a largura de um campo, TODOS os campos a
seguir deslizam -- e o ficheiro continua a sair sem erro nenhum. Oracle nao se
queixa, o batch acaba bem, e o erro aparece do outro lado.

Por isso o ponto 3 soma as larguras dos RPAD campo a campo e exige o mesmo
total antes e depois.

E o ponto 2 exige que os blocos 01 e 02 fiquem INTOCADOS: o SFG responde por
escrito que estes dados nao se alimentam para as outras fontes.
"""
import io
import re
import sys

import gen_merca_pact45 as G

erros = []


def mal(msg):
    erros.append(msg)
    print('  ERRO  %s' % msg)


def le(caminho):
    cod = G.detecta(caminho)
    return io.open(caminho, encoding=cod, newline='').read().split('\n'), cod


def blocos(linhas):
    """[(inicio, fim)] dos tres blocos select ... FROM."""
    out = []
    ini = None
    for i, l in enumerate(linhas):
        if re.match(r'^\s*RPAD\(TRANSLATE\( to_char\(C_ENR\.DT_ARRETE', l):
            ini = i
        elif l.startswith('FROM') and ini is not None:
            out.append((ini, i))
            ini = None
    return out


def larguras(linhas, a, b):
    """A largura de cada RPAD do bloco, por ordem."""
    out = []
    for l in linhas[a:b]:
        for m in re.finditer(r'RPAD\(.*?,\s*(\d+)\s*(?:,\s*\'[^\']*\'\s*)?\)'
                             r'(?:\|\||\s+as\b|\s*$)', l):
            out.append(int(m.group(1)))
    return out


def main():
    orig, cod_o = le(G.BASE)
    novo, cod_n = le(G.SPOOL_OUT)

    print('1) o bloco do MERCA e o unico que mudou')
    dif = [i for i in range(max(len(orig), len(novo)))
           if (orig[i] if i < len(orig) else None)
           != (novo[i] if i < len(novo) else None)]
    if len(orig) != len(novo):
        mal('o ficheiro mudou de numero de linhas: %d -> %d'
            % (len(orig), len(novo)))
    bl = blocos(orig)
    if len(bl) != 3:
        mal('esperava 3 blocos, achei %d' % len(bl))
    else:
        merca = [k for k, (a, b) in enumerate(bl)
                 if any("RPAD( 'A_MERCA'" in l for l in orig[a - 6:a + 6])]
        if merca != [2]:
            mal('o bloco do MERCA devia ser o 3o, e e o %r' % merca)
        a, b = bl[2]
        fora = [i + 1 for i in dif if not (a <= i < b)]
        if fora:
            mal('mudaram %d linhas fora do bloco do MERCA: %s'
                % (len(fora), fora[:5]))
        else:
            print('   %d linhas alteradas, todas entre a %d e a %d'
                  % (len(dif), a + 1, b + 1))

    print('2) os blocos 01 e 02 ficaram intocados')
    if len(bl) == 3:
        for k in (0, 1):
            a, b = bl[k]
            if orig[a:b] != novo[a:b]:
                mal('o bloco %02d mudou' % (k + 1))
            else:
                print('   bloco %02d (linhas %d-%d) igual, %d campos NOVO '
                      'continuam vazios'
                      % (k + 1, a + 1, b + 1,
                         sum(1 for l in orig[a:b] if 'NOVO' in l)))

    print('3) a linha do fluxo nao mudou de tamanho')
    for k, (a, b) in enumerate(bl):
        lo, ln = larguras(orig, a, b), larguras(novo, a, b)
        if lo != ln:
            qual = [(i, x, y) for i, (x, y) in enumerate(zip(lo, ln)) if x != y]
            mal('bloco %02d: a largura mudou no campo %r' % (k + 1, qual[:3]))
        else:
            print('   bloco %02d  %3d campos, %5d octetos  (igual)'
                  % (k + 1, len(lo), sum(lo)))

    print('4) os 8 campos ficaram preenchidos, e so esses')
    a, b = bl[2]
    for a1, col, _t, _w, _m, _x, _d in G.CAMPOS:
        linha = [l for l in novo[a:b] if l.rstrip().endswith(
            '%s%s' % (a1, ' ' * 0)) or ('-- %s ' % a1) in l]
        achou = [l for l in novo[a:b] if re.search(r'--\s%s\s' % re.escape(a1), l)]
        if not achou:
            mal('nao achei a linha do %s' % a1)
            continue
        if 'C_ENR.%s' % col not in achou[0]:
            mal('a linha do %s nao le a C_ENR.%s' % (a1, col))
        elif G.MARCA not in achou[0]:
            mal('a linha do %s nao tem a marca %s' % (a1, G.MARCA))
    sobra = [l.strip()[:60] for l in novo[a:b]
             if 'NOVO' in l and "RPAD(' '" not in l]
    if sobra:
        mal('ha linhas marcadas NOVO que deixaram de ser vazias: %r' % sobra)
    if not erros:
        print('   %d campos lidos da %s, os outros %d NOVO continuam vazios'
              % (len(G.CAMPOS), G.TABELA,
                 sum(1 for l in novo[a:b] if 'NOVO' in l)))

    print('5) o ALTER cria exactamente esses 8')
    t = io.open(G.DDL_OUT, encoding='cp1252').read()
    m = re.search(r'ALTER TABLE (\w+) ADD\s*\r?\n\((.*?)\n\);', t, re.S)
    if not m:
        mal('nao achei o ALTER TABLE')
    else:
        if m.group(1) != G.TABELA:
            mal('o ALTER e na %s, devia ser na %s' % (m.group(1), G.TABELA))
        cols = re.findall(r'^\s{4}([A-Z][A-Z0-9_]*)\s', m.group(2), re.M)
        esp = [c for _a, c, _t, _w, _m, _x, _d in G.CAMPOS]
        if cols != esp:
            mal('o ALTER tem %r e devia ter %r' % (cols, esp))
        else:
            print('   ALTER TABLE %s ADD, %d colunas, pela ordem do fluxo'
                  % (G.TABELA, len(cols)))

    print('6) codificacao e fins de linha')
    if cod_n != cod_o:
        mal('o spool gerado esta em %s e a origem em %s' % (cod_n, cod_o))
    else:
        # Conta-se octeto a octeto, nao linha a linha: uma unica linha que
        # perca o \r deixa o ficheiro de producao com fins de linha
        # misturados, e nada no resto do validador da por isso.
        bo = io.open(G.BASE, 'rb').read()
        bn = io.open(G.SPOOL_OUT, 'rb').read()
        if (bo.count(b'\r\n'), bo.count(b'\n')) != (bn.count(b'\r\n'),
                                                    bn.count(b'\n')):
            mal('os fins de linha mudaram: a origem tem %d CRLF em %d linhas '
                'e o gerado tem %d CRLF em %d'
                % (bo.count(b'\r\n'), bo.count(b'\n'),
                   bn.count(b'\r\n'), bn.count(b'\n')))
        else:
            print('   %-42s %s, %d CRLF, como a origem'
                  % (G.SPOOL_OUT, cod_n, bn.count(b'\r\n')))
    raw = io.open(G.DDL_OUT, 'rb').read()
    if raw.count(b'\r\n') != raw.count(b'\n'):
        mal('%s tem fins de linha soltos' % G.DDL_OUT)
    else:
        print('   %-42s cp1252, CRLF' % G.DDL_OUT)

    print('7) o campo do ficheiro MERCA e a tabela, contra a notice')
    # O SFG da o mesmo campo para duas datas. Quem desempata e a notice com
    # mapeamento: sem este ponto o comentario do A1 31 saiu errado uma vez.
    import glob
    import openpyxl
    xls = glob.glob('chamados/SFG/Notice*Adapt*mapping V2.xlsx')[0]
    ws = openpyxl.load_workbook(xls, data_only=True)['A1 Alimentation Adapt\u00e9e']
    nota = {}
    for r in ws.iter_rows(min_row=3, values_only=True):
        nota[str(r[4]).strip()] = (str(r[11] or ''), str(r[12] or ''), r[27])
    for a1, col, _t, larg, mf, letra, _d in G.CAMPOS:
        tab, rg, comp = nota[a1]
        if int(comp) != larg:
            mal('%s: a notice da %s car. e aqui sao %d' % (a1, comp, larg))
        if mf and (G.TABELA not in tab or ': %s\n' % mf not in rg
                   or 'Colonne %s ' % letra not in rg):
            mal('%s: a notice diz %r / %r, aqui %s' % (a1, tab, rg[-40:], mf))
    if not erros:
        print('   8 larguras, 6 campos MERCA e 6 colunas iguais aos da notice V2')

    print('8) o A1 500 vai a tabela de referencia, com as colunas que ela tem')
    ref = io.open('030_create_table_%s.sql' % G.REFERENCIA,
                  encoding='cp1252').read()
    linha = [l for l in novo[a:b] if re.search(r'--\sA1 500\s', l)][0]
    for c in ('CD_TYPE_RISQUE', 'CD_PROD_LIQ'):
        # o lookbehind: 'C_ENR.X' tambem contem 'R.X'
        if not re.search(r'(?<!\w)R\.%s\b' % c, linha) or not re.search(r'^\s+%s\s' % c, ref, re.M):
            mal('A1 500: a %s nao bate com a %s' % (c, G.REFERENCIA))
    if 'PRIMARY KEY (CD_TYPE_RISQUE)' not in ref:
        mal('%s sem chave no tipo de risco: a sub-consulta podia dar ORA-01427'
            % G.REFERENCIA)
    if linha.count('(') != linha.count(')'):
        mal('A1 500: parenteses por fechar')
    if not erros:
        print('   %s, um valor por tipo de risco' % G.REFERENCIA)

    print()
    print('erros: %d' % len(erros))
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
