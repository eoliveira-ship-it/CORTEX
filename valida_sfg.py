# -*- coding: utf-8 -*-
"""Confere os quatro ficheiros do SFG PACT 4.5, sem base de dados.

    python valida_sfg.py

O que se verifica:

  1. cada tabela nova aparece com as MESMAS colunas, pela MESMA ordem, nos sete
     sitios: o bloco do spool, a tabela de recepcao, as duas de historico, e as
     duas listas (INSERT e SELECT) de cada um dos dois INSERT da procedure;
  2. os tipos batem entre a tabela do DDR, a de recepcao e as duas HIS_;
  3. no spool: um '~' entre campos, nenhum no fim, e o linesize e a soma exacta;
  4. o esqueleto das procedures novas e o das outras 180: o CRR_10A recebe o que
     SAI do CRR_2A, e o CRR_2A purga-se a seguir;
  5. as sete tabelas que ja se historizavam ganharam as colunas do ALTER nas
     QUATRO listas de cada uma -- 28 listas;
  6. os quatro blocos de spool que ja existiam ganharam os campos NO FIM e o
     linesize subiu o que tinha de subir;
  7. nada se removeu nem se alterou nas duas bases.

PORQUE E QUE O PONTO 5 NAO E DECORATIVO
---------------------------------------
Uma coluna que entra na lista do INSERT e falta na do SELECT da ORA-00913 logo na
compilacao -- essa apanha-se. Mas uma coluna que entra nas duas listas do CRR_2A
e falta nas duas do CRR_10A compila sem uma queixa: o historico dos 10 anos fica
sem o campo, e so se descobre daqui a dois anos, quando o primeiro arrete
envelhecer.
"""
import io
import re
import sys

import enc

import gen_sfg as G

erros = []
TETO = 8


def mal(msg):
    erros.append(msg)
    if len(erros) <= TETO:
        print('  ERRO  %s' % msg)
    elif len(erros) == TETO + 1:
        print('  ERRO  ... (ver o total no fim)')


def ls(caminho):
    t, _ = enc.le(caminho)
    return t.split('\r\n') if '\r\n' in t else t.split('\n')


def tabelas(caminho):
    linhas = ls(caminho)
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
            c = re.match(r'([A-Z][A-Z0-9_]*)\s+'
                         + G.TIPO, s)
            if c:
                cols.append((c.group(1), c.group(2)))
        out.append((m.group(1), cols))
    return out


def do_spool(tab):
    """([campos], separadores, linesize) do bloco de uma tabela."""
    linhas = ls(G.SPOOL_OUT)
    i = next(n for n, l in enumerate(linhas)
             if '030_FLUX_2M_%s.txt' % G.SPOOLS.get(tab, tab) in l)
    lin = int(re.search(r'linesize\s+(\d+)',
                        next(linhas[n] for n in range(i, 0, -1)
                             if re.match(r'SET linesize', linhas[n].strip(), re.I))
                        ).group(1))
    campos, seps = [], 0
    for n in range(i + 1, len(linhas)):
        s = re.sub(r'\s*--.*$', '', linhas[n].strip())
        if re.match(r'from\s', s, re.I):
            break
        seps += s.count("'~'")
        if 'f_calc_dt_arrete' in s:
            campos.append('DT_ARRETE')
            continue
        if 'to_char(' in s:
            campos.append(re.search(r'to_char\(([A-Z][A-Z0-9_]*)', s).group(1))
            continue
        c = re.search(r'([A-Z][A-Z0-9_]*)\s*$', s.replace("||'~'||", ' '))
        if c:
            campos.append(c.group(1))
    return campos, seps, lin


def procedure(ficheiro, proc):
    """As linhas do corpo de uma procedure."""
    linhas = ls(ficheiro)
    i = next((n for n, l in enumerate(linhas)
              if l.strip().upper().startswith('PROCEDURE %s IS' % proc.upper())),
             None)
    if i is None:
        return None
    j = next(n for n in range(i, len(linhas))
             if linhas[n].strip().upper().startswith('END %s;' % proc.upper()))
    return linhas[i:j + 1]


def listas(corpo):
    """[(destino, [INSERT], [SELECT])] de cada INSERT da procedure."""
    out = []
    n = 0
    while n < len(corpo):
        m = re.match(r'\s*INSERT INTO\s+([A-Za-z0-9_.]+)', corpo[n], re.I)
        if not m:
            n += 1
            continue
        ins, sel, onde = [], [], None
        for k in range(n + 1, len(corpo)):
            s = corpo[k].strip()
            if s == ')':
                onde = sel
                continue
            if re.match(r'from\s', s, re.I):
                n = k
                break
            c = re.match(r',?\s*([A-Z][A-Z0-9_]*)\s*,?\s*(--.*)?$', s)
            if c and c.group(1) not in ('SELECT', 'FROM'):
                (ins if onde is None else onde).append(c.group(1))
        out.append((m.group(1), ins, sel))
        n += 1
    return out


def esqueleto(corpo, tab, proc):
    his = 'HIS_' + tab
    junto = ' '.join(l.strip() for l in corpo)
    corpo_s = [l.strip() for l in corpo]
    return [
        ('o CRR_2A le a tabela de recepcao',
         'FROM CRR.%s;' % tab in corpo_s),
        ('o CRR_10A le o CRR_2A, nao a recepcao',
         'FROM CRR_2A.%s' % his in corpo_s),
        ('o CRR_10A so leva o que passou dos 2 anos',
         junto.count('WHERE DT_ARRETE < add_months(g_dt_arrete,'
                     ' -g_nb_mois_purge_2ans);') == 2),
        ('a purga dos 7 anos esta no CRR_10A',
         'DELETE FROM CRR_10A.%s' % his in corpo_s),
        ('a purga dos 2 anos esta no CRR_2A',
         'DELETE FROM CRR_2A.%s' % his in corpo_s),
        ('o erro sai com o 50074, como os outros',
         '50074' in junto),
    ]


def so_acrescentos(origem, nosso):
    a, b = ls(origem), ls(nosso)
    i = 0
    for l in a:
        while i < len(b) and b[i] != l:
            i += 1
        if i >= len(b):
            return None, 'a linha "%s" da origem nao esta no gerado' % l[:60]
        i += 1
    oa = sum(1 for c in io.open(origem, 'rb').read() if c > 127)
    ob = sum(1 for c in io.open(nosso, 'rb').read() if c > 127)
    if oa != ob:
        return None, ('%s tem %d octetos acentuados e o gerado tem %d: '
                      'a codificacao mudou' % (origem, oa, ob))
    return len(b) - len(a), None


def main():
    novas = {}
    for f in G.DDL_NOVAS:
        for nome, cols in tabelas(f):
            novas[nome] = cols
    alt = G.alteracoes()

    rec = dict(tabelas(G.DDL_CRR))
    his = dict(tabelas(G.DDL_HIS))

    print('1) as tabelas novas, campo a campo nos sete sitios')
    for tab, cols in novas.items():
        ref = [c for c, _t in G.colunas_hcrr(tab, cols)]
        campos, seps, lin = do_spool(tab)
        corpo = procedure(G.PACK_OUT, G.PROCEDURES[tab])
        if corpo is None:
            mal('nao achei a %s em %s' % (G.PROCEDURES[tab], G.PACK_OUT))
            continue
        sitios = [('%s (spool)' % tab, campos),
                  ('CRR.%s' % tab, [c for c, _t in rec.get(tab, [])])]
        for esq in ('CRR_2A', 'CRR_10A'):
            k = '%s.HIS_%s' % (esq, tab)
            sitios.append((k, [c for c, _t in his.get(k, [])]))
        for dest, ins, sel in listas(corpo):
            sitios.append(('%s INSERT' % dest, ins))
            sitios.append(('%s SELECT' % dest, sel))
        if len(sitios) != 8:
            mal('%s: %d listas, esperava 8' % (tab, len(sitios)))
        bem = True
        for nome, lista in sitios:
            if lista != ref:
                bem = False
                if len(lista) != len(ref):
                    mal('%s: %d campos, esperava %d'
                        % (nome, len(lista), len(ref)))
                else:
                    f = [(i, a, b) for i, (a, b)
                         in enumerate(zip(ref, lista), 1) if a != b]
                    mal('%s: o campo %d e %s, esperava %s'
                        % (nome, f[0][0], f[0][2], f[0][1]))
        # 2) os tipos
        esp = dict(G.colunas_hcrr(tab, cols))
        for nome, lista in ([('CRR.%s' % tab, rec.get(tab, []))] +
                            [('%s.HIS_%s' % (e, tab),
                              his.get('%s.HIS_%s' % (e, tab), []))
                             for e in ('CRR_2A', 'CRR_10A')]):
            dif = [(c, t, esp.get(c)) for c, t in lista if esp.get(c) != t]
            if dif:
                bem = False
                mal('%s: %s e %s e a origem diz %s'
                    % (nome, dif[0][0], dif[0][1], dif[0][2]))
        # 3) o fluxo
        largo = sum(G.larg(esp[c]) for c in ref) + len(ref) - 1
        if seps != len(ref) - 1:
            bem = False
            mal('%s: %d separadores para %d campos' % (tab, seps, len(ref)))
        if lin != largo:
            bem = False
            mal('%s: linesize %d e a linha pode chegar a %d' % (tab, lin, largo))
        if lin > 4000:
            bem = False
            mal('%s: linesize %d passa o limite de 4000' % (tab, lin))
        # 4) o esqueleto
        for texto, ok in esqueleto(corpo, tab, G.PROCEDURES[tab]):
            if not ok:
                bem = False
                mal('%s: o esqueleto falha em %s' % (tab, texto))
        if bem:
            print('   %-26s %2d campos iguais nos 8 sitios, linesize %d, '
                  'esqueleto certo' % (tab, len(ref), lin))

    print('2) as colunas novas nas tabelas que ja se historizavam')
    corpo_todo = ls(G.PACK_OUT)
    for tab in G.HISTORIZADAS:
        novas_c = [c for c, _t in alt[tab]]
        n_ok = 0
        for dest, ins, sel in listas(corpo_todo):
            if not re.match(r'CRR_(2A|10A)\.HIS_%s$' % tab, dest, re.I):
                continue
            for lista, qual in ((ins, 'INSERT'), (sel, 'SELECT')):
                if lista[-len(novas_c):] != novas_c:
                    mal('%s %s: acaba em %s, esperava %s'
                        % (dest, qual, lista[-len(novas_c):], novas_c))
                else:
                    n_ok += 1
        if n_ok == 4:
            print('   %-26s %s nas 4 listas (2A e 10A, INSERT e SELECT)'
                  % (tab, ', '.join(novas_c)))
        elif n_ok != 4 and not erros:
            mal('%s: %d listas certas, esperava 4' % (tab, n_ok))

    print('3) os blocos de spool que ja existiam')
    linhas_base = ls(G.BASE_SPOOL)
    for tab, fich in G.SPOOLS.items():
        campos, _seps, lin = do_spool(tab)
        i = next(n for n, l in enumerate(linhas_base)
                 if '030_FLUX_2M_%s.txt' % fich in l)
        k = next(n for n in range(i, 0, -1)
                 if re.match(r'SET linesize', linhas_base[n].strip(), re.I))
        base_lin = int(re.search(r'(\d+)', linhas_base[k]).group(1))
        novas_c = [c for c, _t in alt[tab]]
        esperado = base_lin + sum(1 + G.larg(t) for _c, t in alt[tab])
        # No FIM: o SQL*Loader ignora campos a mais no fim da linha, por isso
        # um .ctl por actualizar continua a carregar os antigos no sitio certo.
        if campos[-len(novas_c):] != novas_c:
            mal('o bloco da %s acaba em %s, esperava %s'
                % (tab, campos[-len(novas_c):], novas_c))
        elif lin != esperado:
            mal('o linesize da %s e %d, esperava %d (%d + %d campos novos)'
                % (tab, lin, esperado, base_lin, len(novas_c)))
        else:
            print('   %-26s +%d campos no fim, linesize %d -> %d'
                  % (tab, len(novas_c), base_lin, lin))

    print('4) as duas bases, intactas')
    for o, n in ((G.BASE_SPOOL, G.SPOOL_OUT), (G.BASE_PACK, G.PACK_OUT)):
        mais, erro = so_acrescentos(o, n)
        if erro:
            mal(erro)
        else:
            print('   %-44s +%d linhas, nada removido' % (n, mais))

    print()
    print('erros: %d' % len(erros))
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
