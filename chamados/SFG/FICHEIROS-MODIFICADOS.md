# SFG PACT 4.5 — ficheiros desta pasta

> **Ainda não tem chamado.** Quando virar ticket, muda-se o nome desta pasta e a
> chave `'SFG'` no [`montar_entrega.py`](../../montar_entrega.py) — mais nada.

**O pedido:** o [SFG CORTEX PACT 4.5 V3.0](../SFG%20CORTEX%20PACT%204.5-SFG%20V3.0.docx)
(tradução em [`documentação/SFG-PACT-4.5-pt-BR.md`](../../documentação/SFG-PACT-4.5-pt-BR.md))
cria o fluxo **FPCR** e acrescenta colunas a tabelas que já existem. E diz, duas
vezes: *«Toutes les nouvelles tables et données créées sont à historiser dans
HCRR».*

---

## ⚠ Esta entrega inclui o SIRL-1472

O `030_spool_data.sql` e o `745_create_pack_histo_crr.sql` daqui saem dos
ficheiros **do 1472**, não dos de produção. Um package é um objeto inteiro: não
se instalam duas versões dele. Como o 1472 já está entregue e instala primeiro,
esta entrega leva-o dentro.

Por isso vão também as duas bases `*_BASE_1472.sql`: o diff que interessa rever é
contra o que o 1472 entregou, não contra produção.

> Se o 1472 for adiado, troca-se `BASE_SPOOL`/`BASE_PACK` no
> [`gen_sfg.py`](../../gen_sfg.py) pelos de produção e corre-se outra vez.

### E inclui o SIRL-1224 e o SIRL-1222

O `pack_alim_tab_envoi_crrv4.sql` sai do **1224** e o
`030_spool_Extract_CRRCORP_vPACT.sql` do **1222**, pela mesma razão. A tabela
`ENG_CORP_P1_BIS` do 1224 **tem de já existir**: sem ela o package não compila, e
é o mesmo package que alimenta os fluxos de hoje.

---

## Os ficheiros

### No DDR

| ficheiro | o que é |
|---|---|
| `030_create_table_FPCR_CREDIT.sql` | a tabela do fluxo novo, 12 colunas |
| `030_create_table_RE_PLANPRODUIT_LIQUIDITE.sql` | referência FPCR 500, **com os 12 INSERT** |
| `030_create_table_RE_SEGMENT_CLI_LIQUIDITE.sql` | referência FPCR 512, **com os 33 INSERT** |
| `030_alter_table_PACT45.sql` | 5 `ALTER TABLE`, 11 colunas (inclui a `SASNOTES.DDR_ENVOI_TIERS`) |
| `030_alter_table_PACT45_P1P2.sql` | 3 `ALTER TABLE`, 14 colunas: 7 na `ENG_CORP_P1`, 6 na `ENG_CORP_P2`, 1 na `SURETE_M1` |
| `030_create_table_RS_RECOUVREMENT.sql` | as 4 tabelas START do recouvrement, **com os 9 INSERT** |
| `030_alter_table_MERCA.sql` | 8 colunas na `A1_DEGRADE_GMBH`, a tabela de integração do MERCA |
| `030_spool_data.sql` | o do 1472 **mais** 7 blocos de extração, e as colunas novas no fim dos blocos do `BTR_TIERS`, `ENG_CORP_P1`, `ENG_CORP_P2` e `SURETE_M1` |
| `030_spool_Extract_CRRADAP_vPACT.sql` | o do 1222 **mais** os 8 campos do MERCA, que já lá estavam vazios e passam a ler da tabela |
| `pack_alim_tab_envoi_crrv4.sql` | o do 1224 **mais** a alimentação do `24.22.1`, `607`, `620` e `M1 500` |
| `030_spool_Extract_CRRCORP_vPACT.sql` | o do 1222; o `P2 607`, o `P2 620` e o `M1 500` passam a ler a coluna, com a mesma largura |

### No BTR

O SFG diz, quatro vezes, *«table START … à créer dans BTR et DDR»*. São as mesmas
quatro tabelas, com o mesmo conteúdo, nas duas bases.

| ficheiro | o que é |
|---|---|
| `BTR_create_table_RS_RECOUVREMENT.sql` | as mesmas 4 tabelas START, para o BTR |
| `BTR_create_table_HISTC_STATUT_RECOUV.sql` | `HISTC.OPE_STATUT_RECOUV`, o estado de recouvrement do mês anterior |

**Nestes dois o `TABLESPACE` e os `GRANT` vão comentados.** Não há no repositório
um único script do BTR de onde copiar o nome do tablespace nem o dos roles —
inventá-los dava `ORA-01919`, e o script parava **com as tabelas já criadas**.
Quem instalar tem de descomentar as linhas marcadas `A CONFIRMAR`.

### No HCRR

| ficheiro | o que é |
|---|---|
| `030_create_table_SFG_HCRR.sql` | as 7 tabelas de receção `CRR.<T>`, onde o loader carrega |
| `745_create_table_HIS_SFG.sql` | as 14 de histórico (7 × `CRR_2A` e `CRR_10A`), com índice por `DT_ARRETE` |
| `745_alter_table_PACT45.sql` | 12 `ALTER TABLE`: as mesmas colunas na receção e nas duas de histórico |
| `745_alter_table_PACT45_P1P2.sql` | 9 `ALTER TABLE`: as 14 colunas do P1, P2 e M1, na receção e no histórico |
| `745_create_pack_histo_crr.sql` | o do 1472 **mais** 7 procedures novas e as colunas novas de 7 tabelas que já se historizavam |

As 4 tabelas START entram aqui porque o SFG diz, na secção «Historisation
HCRR», *«Toutes les nouvelles données créées sont à historiser dans HCRR»* — e
porque é o que a cadeia já faz às outras tabelas `RS_` do DDR. **Só a versão do
DDR é que se historiza**: o HCRR lê do DDR, não do BTR.

---

## Ordem de instalação

```
No DDR
1.  030_create_table_FPCR_CREDIT.sql
2.  030_create_table_RE_PLANPRODUIT_LIQUIDITE.sql
3.  030_create_table_RE_SEGMENT_CLI_LIQUIDITE.sql
4.  030_alter_table_PACT45.sql
5.  030_alter_table_PACT45_P1P2.sql        14 colunas no P1, P2 e M1
6.  030_create_table_RS_RECOUVREMENT.sql   4 tabelas START, com os dados
7.  030_alter_table_MERCA.sql              8 colunas na A1_DEGRADE_GMBH
8.  030_spool_data.sql                     substitui o de producao
9.  030_spool_Extract_CRRADAP_vPACT.sql    substitui o _vPACT do 1222
10. pack_alim_tab_envoi_crrv4.sql          substitui o package do 1224 (F5, nao F9)
11. 030_spool_Extract_CRRCORP_vPACT.sql    substitui o _vPACT do 1222

No BTR                                     ler o A CONFIRMAR antes de correr
12. BTR_create_table_RS_RECOUVREMENT.sql   as mesmas 4, na outra base
13. BTR_create_table_HISTC_STATUT_RECOUV.sql

No HCRR
14. 030_create_table_SFG_HCRR.sql          cria as 7 de recepcao
15. 745_create_table_HIS_SFG.sql           cria as 14 de historico
16. 745_alter_table_PACT45.sql             as colunas novas nas que ja existem
17. 745_alter_table_PACT45_P1P2.sql        as 14 do P1, P2 e M1
18. 745_create_pack_histo_crr.sql          substitui o package (F5, nao F9)
```

Os 1 a 7 não têm dependências entre si, e o BTR (12 e 13) é independente do resto.
O que **tem** ordem:

- o 1 a 6 antes do 8: o spool lê as tabelas e as colunas que eles criam;
- o 2 e o 7 antes do 9: o `A1 500` vai buscar o valor à `RE_PLANPRODUIT_LIQUIDITE`;
- o 2 e o 5 antes do 10, e o 5 antes do 11: o package refere a
  `RE_PLANPRODUIT_LIQUIDITE` e as colunas do P1, P2 e M1;
- o 14 a 17 antes do 18: o package refere tudo o que eles criam.

---

> **O spool do ADAPTE é o `_vPACT`, e não o `030_spool_Extract_CRRADAP.sql`.** O
> que não tem sufixo é o antigo, sem `;`, que escreve o ficheiro oficial. A
> primeira versão desta pasta trazia o novo com o nome do antigo: instalado assim,
> punha separadores no fluxo que está em produção.

## Tudo sai de um gerador

```bash
python gen_start_pact45.py   # tabelas START e HISTC
python gen_p1p2_pact45.py    # colunas do P1, P2 e M1
python gen_merca_pact45.py   # MERCA e o spool do ADAPTE
python gen_alim_pact45.py    # alimentacao do P1, P2 e M1
python gen_sfg.py            # spool, tabelas e package do HCRR: sempre no fim

# cada um tem o seu validador, e todos tem de dar  erros: 0
python valida_start_pact45.py
python valida_p1p2_pact45.py
python valida_merca_pact45.py
python valida_alim_pact45.py
python valida_sfg.py

python montar_entrega.py     # copia para esta pasta
```

Cada tabela nova aparece em **oito** listas de campos: o bloco do spool, a tabela
de receção, as duas de histórico, e as duas listas (`INSERT` e `SELECT`) de cada
um dos dois `INSERT` da procedure. A ordem tem de ser a mesma nas oito.

**O caso mudo, e porque é que o validador existe.** Uma coluna que falte na lista
do `INSERT` mas esteja na do `SELECT` dá `ORA-00913` logo na compilação — essa
apanha-se sozinha. Mas uma coluna que esteja nas duas listas do `CRR_2A` e falte
nas duas do `CRR_10A` **compila sem uma queixa**: o histórico dos 10 anos fica
sem o campo, e só se descobre dois anos depois, quando o primeiro arrêté
envelhecer. Testado: a tirar a `ID_TECH_ECH_TIERS` das duas listas do `CRR_10A`
da `SURETE_M3`, o `valida_sfg.py` aponta as duas.

---

## A convenção da historização, que mudou o 1472 também

O `CRR_10A` **não** recebe o arrêté corrente. Recebe o que **sai** do `CRR_2A`
por idade, e só depois disso é que o `CRR_2A` se purga:

```
CRR.<T>  --(arrete corrente)-->  CRR_2A.HIS_<T>  --(> 2 anos)-->  CRR_10A.HIS_<T>
                                       |                                |
                                  purga 2 anos                     purga 7 anos
```

Medido no `pack_histo_crr.sql` de produção: das **76** procedures que enchem o
`CRR_10A`, **73** leem `FROM CRR_2A.HIS_<T>` e filtram por `purge_2ans`.

> A primeira versão da procedure do 1472 lia a tabela de receção duas vezes e
> nunca purgava o `CRR_2A`: o arrêté corrente ficava nas duas tabelas e a de
> «2 anos» guardava 10. Foi corrigido, e tanto o `valida_hcrr.py` como o
> `valida_sfg.py` passaram a provar o esqueleto contra o das outras 180.

---

## O que falta, e porquê

| o que | porquê |
|---|---|
| os **`.ctl`** do SQL\*Loader | o `745_CHARGEMENT_HISTO_9M_7ANS.sh` mostra que cada tabela tem um `$CTL/745_<TABELA>.ctl`, mas **não há nenhum `.ctl` no repositório** — nem para as 180 que já se carregam. Sem um exemplo real é adivinhar. **Pedir um à DSID.** |
| os **`.ctl` das tabelas alargadas** | as colunas novas vão no **fim** da linha de propósito. Enquanto o `.ctl` do `BTR_TIERS`, do P1, do P2 e do M1 não as listar, a coluna fica vazia no HCRR sem erro nenhum |
| os blocos de spool da **`SURETE_M3`**, **`CREDIT_P3`** e **`TIE_TIERS_C2`** | o package historiza-as a partir de `CRR.SURETE_M3`, `CRR.CREDIT_P3` e `CRR.TIE_TIERS_C2`, logo alguém escreve esses fluxos — mas não é nenhum dos spools que temos. **Falta o ficheiro.** |
| a **alimentação** do `22.222`, `600`, `601` e `602` | as colunas existem e historizam-se, mas ficam a `NULL`. O `600`, o `601` e o `602` precisam do `CD_STATUT_OPE_SYS_INT` do BTR, que não aparece em nenhum script do DDR; o `22.222` espera a B.2 e o `602` também a B.5 |
| a historização do **MERCA** | o SFG manda historizar todos os dados novos, mas o package não tem `HIS_A1_DEGRADE_GMBH`: a tabela nunca foi historizada. Pergunta C.2 à MOA |
| as colunas do **E01** | continuam prometidas para outra versão |
| a **versão do fluxo a `"45"`** | por fazer. É o `44` da linha `echo "00;…;CRRA;44;…"` (e `CRRC;44;`) nos shells `030_CREATION_SPOOL_CRRADAP_vPACT.sh` e `030_CREATION_SPOOL_CRRCORP_vPACT.sh` |
| a linha no **`745_CHARGEMENT_HISTO_9M_7ANS.sh`** | as 7 tabelas novas precisam de um `charger_table_start`; ficou de fora por indicação sua |

## O que é proposta, e não medida

| o que | onde se muda |
|---|---|
| o **tablespace** das 21 tabelas do HCRR | comentado nos dois DDL, com `-- A CONFIRMAR COM A DSID` |
| os **GRANT** do HCRR | idem — um GRANT a um role inexistente dá `ORA-01919` e para o script **com a tabela já criada** |
| **uma** tabela FPCR em vez de duas | o SFG deixa a pergunta em aberto; o `OBJ_MAITRE` já distingue P1/P2/P3C. Ver o comentário no fim do `030_create_table_FPCR_CREDIT.sql` |
| as decimais do **`VL_INDEX_EN_COURS`** | o SFG diz só `NUM(11)`; está `NUMBER(10,5)` por analogia com o `P1 22.13` |
| **quem chama** as `p_histo_*` novas | o `pack_histo_crr` não tem despachante interno: as 180 são chamadas de fora |
| o **tablespace e os GRANT** dos dois scripts do BTR | comentados; não há no repositório um só script do BTR de onde copiar |
| **11 dos 14 nomes** do P1/P2 | o mapping só dá `IND_DIFF_AMORT` e `CD_PROD_LIQ`. Os outros vêm do código técnico da notice e estão marcados `NOME A CONFIRMAR`; mudam-se no `gen_p1p2_pact45.py` |
| a **`SURETE_M1`** como «Table M1 DDR» | o mapping não dá o nome; é a que os spools de produção leem para o M1 |
| as **3 primeiras colunas** da `HISTC.OPE_STATUT_RECOUV` | o SFG lista duas colunas e com essas duas a regra que a tabela serve não se escreve. Ver abaixo |
| o **nome** da tabela do HISTC | o SFG diz só *«une table dans HISTC de BTR»* |

---

## As tabelas START: o que se corrigiu do documento

Em **duas** das quatro tabelas do SFG, a `RS_DIFF_AMORTISS` e a
`RS_PRES_RECOUVREMENT`, os cabeçalhos não batem com os dados. As outras duas estão
certas. Cada correção está marcada com `-- SFG:` no script. Nenhuma toca nos
**valores** — só em nomes de coluna e num caractere de espaço.

| onde | o SFG diz | ficou | porquê |
|---|---|---|---|
| `RS_PRES_RECOUVREMENT` | `CIDE_PRES_RECOUVREMENT` | `CODE_PRES_RECOUVREMENT` | gralha; as outras três dizem `CODE_` |
| `RS_DIFF_AMORTISS` | `LIB_DIFF_AMORTISS` | `LIB_DIFF_AMORTISS_FR` | para ficar igual às outras três, `_FR` e `_EN` |
| `RS_DIFF_AMORTISS` | `LIB_MODE_CALC_INTERETS_FR` | `LIB_DIFF_AMORTISS_EN` | o nome vem doutra tabela, e os dados por baixo são inglês |
| `RS_PRES_RECOUVREMENT` | `_EN` na 2ª coluna, sem sufixo na 3ª | `_FR` e depois `_EN` | o cabeçalho está trocado em relação aos dados. Seguiram-se **os dados** |
| valores ingleses da `RS_PRES_RECOUVREMENT` | vêm com espaço inquebrável (`U+00A0`) | espaço normal | um NBSP dentro de um valor de referência nunca casaria num `WHERE` |

Os tipos, `CHAR(1 BYTE)` e `VARCHAR2(50 CHAR)`, são os do formulário START de 23/12.

O `valida_start_pact45.py` **abre o `.docx`** e compara os `INSERT` linha a linha
com as tabelas do documento. Não compara com o gerador — isso só provava que o
gerador concorda consigo próprio. Testado ao contrário: trocar `CONTENTIEUX` por
`CONTENTIEU` dá erro, e esse engano não daria erro nenhum no Oracle.

## As colunas do MERCA: já estavam no fluxo, vazias

O SFG não diz qual é a *«table d'intégration du fichier MERCA»*, mas a notice do
Adapté com mapeamento diz: `A1_DEGRADE_GMBH`. O spool confirma — o
`030_spool_Extract_CRRADAP_vPACT.sql` tem três blocos, e o código de origem no
campo `0.3` separa-os —

| bloco | origem | lê de |
|---|---|---|
| 01 | `A_BTR` / `ACORE` | `A1_CRRV4_DEGRADE` |
| 02 | `A_BTR` / `ACORE` | `A1_DEGRADE_AUTO` |
| **03** | **`A_MERCA`** | **`A1_DEGRADE_GMBH`** |

Só o 03 põe `A_MERCA`. Logo a tabela é a **`A1_DEGRADE_GMBH`**. (O nome diz GMBH
e o fluxo diz MERCA; está assim em produção e não se mexe.)

E os oito campos **já estavam lá**, nos três blocos, como `RPAD(' ', n)` marcados
`NOVO` — com exactamente as larguras que o SFG pede: 1, 6, 2, 20, 12, 8, 8, 8.
Não se criou campo nenhum no fluxo: encheram-se os que estavam vazios.

**Só se encheu o bloco 03.** Os blocos 01 e 02 ficam intocados, porque o SFG
responde a pergunta por escrito: *«Ces données ne seront pas alimentées pour les
autres sources.»*

### O que o validador tem de provar aqui

O fluxo ADAPTE é posicional: cada campo tem largura fixa e a CASA conta as
posições. Se uma expressão nova mudar a largura de um campo, **todos os campos a
seguir deslizam** — e o ficheiro continua a sair sem erro nenhum. O Oracle não se
queixa, o batch acaba bem, e o erro aparece do outro lado.

Por isso o `valida_merca_pact45.py` soma as larguras campo a campo e exige o
mesmo total antes e depois: **91 campos, 1910 octetos**, igual nos três blocos.
Testado ao contrário: alargar um único campo de 20 para 21 dá erro.

Dois dos oito nomes são **derivados, não lidos** — o SFG deixa-lhes o
`COLUMN_NAME` em branco. Vão marcados `A CONFIRMAR` no script:

| campo | nome | de onde vem o nome |
|---|---|---|
| `A1 523` | `IND_TIERS_CONNU` | `IND_` é o prefixo que o próprio SFG usa noutro indicador (`IND_DIFFAMORT`, no P3C) |
| `A1 500` | `CD_PROD_LIQ` | é o nome que o próprio SFG dá a **esta** data no `FPCR 500`, já entregue |

O **`A1 500`** sai do tipo de risco da linha MERCA, traduzido pela
`RE_PLANPRODUIT_LIQUIDITE`. Se a coluna `CD_PROD_LIQ` vier preenchida, vale ela. Os
quatro tipos sem valor (`SIG201`, `TRE100`, `TRE401`, `TRE504`) saem em branco.

Dois pontos em que o SFG e a notice do Adapté com mapeamento (V2) não concordam:

- **`A1 31`**: o SFG dá `CONTRACTVALUEDATE`, o mesmo do `A1 30`; a notice dá
  `MATURITYDATE`, coluna BB. Seguiu-se a notice.
- **`A1 523`**: os dois mandam pôr `N`, mas só o SFG pede a coluna. Fica criada até a
  MOA responder.

## A alimentação do P1, P2 e M1

| campo | valor | onde |
|---|---|---|
| `P1 24.22.1`, `P1 607`, `P1 620` | `N` | os 2 `INSERT` da `ENG_CORP_P1` e os 8 da `ENG_CORP_P1_BIS` |
| `P2 607`, `P2 620` | `N` | o `INSERT` da `ENG_CORP_P2` |
| `M1 500` | o tipo de risco traduzido pela `RE_PLANPRODUIT_LIQUIDITE` | um `MERGE` no fim da `p_alim_surete_M1` |

- **`M1 500`**: o tipo de risco procura-se pelo `ID_ENGAGEMENT`, primeiro na
  `ENG_CORP_P1`, depois na `ENG_CORP_P2`, depois na `CREDIT_P3`. Por isso a
  `p_alim_surete_M1` tem de correr **depois** da `p_alim_eng_encours_corporate`. O
  shell que as chama não está no repositório: **confirmar a ordem**. Se for a
  contrária, o tipo de risco vem do mês anterior, sem erro.
- Os tipos sem valor no SFG (`SIG201`, `TRE100`, `TRE401`, `TRE504`) deixam o
  `M1 500` **em branco**, e a notice marca-o obrigatório.
- **Linhas `FLAG_HN = 'O'`**: quem as insere é o script hors NAT02, que não está no
  repositório. No ficheiro saem com `N` (a `_BIS` faz `NVL`), mas na `ENG_CORP_P1`
  e no histórico a coluna fica a `NULL`.

Só o fluxo novo muda; o ficheiro oficial de hoje sai igual. Depois de correr:

```sql
SELECT CD_PROD_LIQ, COUNT(*) FROM SURETE_M1 GROUP BY CD_PROD_LIQ;
SELECT P1_24_22_1, P1_607, P1_620, COUNT(*) FROM ENG_CORP_P1_BIS
 GROUP BY P1_24_22_1, P1_607, P1_620;   -- uma linha so: N N N
```

## A tabela do HISTC: o que o SFG dá não chega

O SFG lista duas colunas — `CODE_STATUT_REC` e `LIB_STATUT_REC_FR`. Mas a regra
que a tabela serve diz *«pour chaque opération»* e *«par rapport à la valeur du
mois précédent»*, e nessas duas colunas **não há nem operação nem mês**: não dá
para escrever o `WHERE`.

Acrescentaram-se três, cada uma marcada no script: `DT_ARRETE`, `ID_OPERATION` e
`CD_SYS_INT` (a `ID_OPERATION` só é única com o sistema de origem — é o que se vê
na `BTR_OPE_PARTENAIRE_POOL`, o único modelo que temos). A `LIB_STATUT_REC_FR`
fica porque o SFG a pede, mas é desnormalizada: já está na
`RS_STATUT_RECOUVREMENT`.

**Isto é pergunta para a Marsila**, não decisão nossa.
