# SFG PACT 4.5 V3.0 — o que cada resposta da MOA muda no nosso código

As perguntas estão só no [`QUESTIONS-MOA-SFG-V3.0.md`](QUESTIONS-MOA-SFG-V3.0.md),
que é o documento para enviar. Aqui fica apenas o efeito de cada resposta.

| pergunta | o que está feito hoje | o que muda com a resposta |
|---|---|---|
| A.1 nomes e tabelas do P1/P2 | nada. Na `ENG_CORP_P1_BIS` os campos do P1 já existem, com o código da notice (`P1_22_222`, `P1_600`…), sempre `NULL` | `ALTER TABLE` nas tabelas de origem, alimentação da `_BIS`, histórico |
| A.3 `A1 523`, `A1 500` | colunas `IND_TIERS_CONNU` (sai `N`) e `CD_PROD_LIQ` (sai em branco) na `A1_DEGRADE_GMBH` | tirar a coluna do `A1 523`, se valer a notice; `gen_merca_pact45.py` |
| B.1 comprimento no P3C | `VARCHAR2(7)` nas três | `030_alter_table_PACT45.sql` e `745_alter_table_PACT45.sql` |
| B.2 `OPE_MORATOIRE` ou `OPE_OPERATION` | só aparece no `COMMENT` da `IND_DIFFAMORT` | o comentário e a futura alimentação |
| B.5 estado de recuperação | nada | a alimentação do `602` e da tabela do HISTC |
| B.6 M3 | nada | a alimentação do M3 |
| C.1 HISTC | `BTR_create_table_HISTC_STATUT_RECOUV.sql`, com 3 colunas e nome propostos por nós | esse script |
| C.2 histórico do MERCA | nada: não existe `HIS_A1_DEGRADE_GMBH` no package | receção, histórico e procedure para a tabela |
| D tabelas START | `RS_RECOUVREMENT` no DDR e no BTR | nomes de coluna em `gen_start_pact45.py`, depois `gen_sfg.py` |
| E uma ou duas tabelas FPCR | uma, com `OBJ_MAITRE` | copiar com outro nome, se forem duas |

## O que os três ficheiros de 23/12 já permitem fazer (ainda não feito)

Estão em `chamados/SFG`: os dois mappings e o formulário START.

| ficheiro | o que diz | o que muda no nosso código |
|---|---|---|
| mapping Adapté V2 | `A1 31` = `MATURITYDATE`, coluna **BB** | só o comentário em `gen_merca_pact45.py` |
| mapping Adapté V2 | `A1 500` sai do tipo de risco | hoje o campo sai em branco; passa a ler a `RE_PLANPRODUIT_LIQUIDITE` (pergunta A.3) |
| mapping Corporate V3 | tabelas e regras do P1/P2 | `ALTER TABLE` em `ENG_CORP_P1` e `ENG_CORP_P2`; faltam validar os nomes (A.1) |
| mapping Corporate V3 | `24.22.1`, `607` e `620` = `N` fixo | alimentação simples, sem depender do BTR |
| formulário START | códigos `CHAR(1 BYTE)`, textos `VARCHAR2(50 CHAR)` | as nossas tabelas START têm `VARCHAR2(1)` e `VARCHAR2(60)`; `gen_start_pact45.py` |
| formulário START | quatro tabelas a mais do que o SFG | pergunta H |
