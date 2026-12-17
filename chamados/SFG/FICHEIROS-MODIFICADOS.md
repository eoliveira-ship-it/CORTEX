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

---

## Os ficheiros

### No DDR

| ficheiro | o que é |
|---|---|
| `030_create_table_FPCR_CREDIT.sql` | a tabela do fluxo novo, 12 colunas |
| `030_create_table_RE_PLANPRODUIT_LIQUIDITE.sql` | referência FPCR 500, **com os 12 INSERT** |
| `030_create_table_RE_SEGMENT_CLI_LIQUIDITE.sql` | referência FPCR 512, **com os 33 INSERT** |
| `030_alter_table_PACT45.sql` | 5 `ALTER TABLE`, 11 colunas (inclui a `SASNOTES.DDR_ENVOI_TIERS`) |
| `030_spool_data.sql` | o do 1472 **mais** 3 blocos de extração e 2 campos no bloco do `BTR_TIERS` |

### No HCRR

| ficheiro | o que é |
|---|---|
| `030_create_table_SFG_HCRR.sql` | as 3 tabelas de receção `CRR.<T>`, onde o loader carrega |
| `745_create_table_HIS_SFG.sql` | as 6 de histórico (3 × `CRR_2A` e `CRR_10A`), com índice por `DT_ARRETE` |
| `745_alter_table_PACT45.sql` | 12 `ALTER TABLE`: as mesmas colunas na receção e nas duas de histórico |
| `745_create_pack_histo_crr.sql` | o do 1472 **mais** 3 procedures novas e as colunas novas em 4 que já existiam |

---

## Ordem de instalação

```
No DDR
1. 030_create_table_FPCR_CREDIT.sql
2. 030_create_table_RE_PLANPRODUIT_LIQUIDITE.sql
3. 030_create_table_RE_SEGMENT_CLI_LIQUIDITE.sql
4. 030_alter_table_PACT45.sql
5. 030_spool_data.sql                      substitui o de producao

No HCRR
6. 030_create_table_SFG_HCRR.sql           cria as 3 de recepcao
7. 745_create_table_HIS_SFG.sql            cria as 6 de historico
8. 745_alter_table_PACT45.sql              as colunas novas nas que ja existem
9. 745_create_pack_histo_crr.sql           substitui o package (F5, nao F9)
```

Os 1 a 4 não têm dependências entre si. O 8 **tem** de vir antes do 9: a
procedure refere colunas que o 8 cria.

---

## Tudo sai de um gerador

```bash
python gen_sfg.py        # os quatro ficheiros
python valida_sfg.py     # confere que nao divergiram  -> erros: 0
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
| os blocos de spool da **`SURETE_M3`**, **`CREDIT_P3`** e **`TIE_TIERS_C2`** | o package historiza-as a partir de `CRR.SURETE_M3`, `CRR.CREDIT_P3` e `CRR.TIE_TIERS_C2`, logo alguém escreve esses fluxos — mas não é nenhum dos spools que temos. **Falta o ficheiro.** |
| as colunas do **CRR ADAPTE / MERCA** | o SFG remete-as para o `Notice PACTV4.5_Adapté_Adapted_V45.00 -mapping.xlsx`, que não temos |
| as colunas do **E01** e do **E02** | o próprio SFG diz, duas vezes, que vêm *«dans une 2éme version de ce document»* |
| a linha no **`745_CHARGEMENT_HISTO_9M_7ANS.sh`** | as 3 tabelas novas precisam de um `charger_table_start`; ficou de fora por indicação sua |

## O que é proposta, e não medida

| o que | onde se muda |
|---|---|
| o **tablespace** das 9 tabelas do HCRR | comentado nos dois DDL, com `-- A CONFIRMAR COM A DSID` |
| os **GRANT** do HCRR | idem — um GRANT a um role inexistente dá `ORA-01919` e para o script **com a tabela já criada** |
| **uma** tabela FPCR em vez de duas | o SFG deixa a pergunta em aberto; o `OBJ_MAITRE` já distingue P1/P2/P3C. Ver o comentário no fim do `030_create_table_FPCR_CREDIT.sql` |
| as decimais do **`VL_INDEX_EN_COURS`** | o SFG diz só `NUM(11)`; está `NUMBER(10,5)` por analogia com o `P1 22.13` |
| **quem chama** as `p_histo_*` novas | o `pack_histo_crr` não tem despachante interno: as 180 são chamadas de fora |
