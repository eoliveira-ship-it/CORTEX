# SFG PACT 4.5 V3.0 — o que cada resposta da MOA muda no nosso código

As perguntas estão só no [`QUESTIONS-MOA-SFG-V3.0.md`](QUESTIONS-MOA-SFG-V3.0.md),
que é o documento para enviar. Aqui fica apenas o efeito de cada resposta.

| pergunta | o que está feito hoje | o que muda com a resposta |
|---|---|---|
| A.1 nomes do P1/P2 | as 14 colunas criadas e historizadas com os nomes propostos, ainda sem alimentação | os nomes em `gen_p1p2_pact45.py`, e correr os geradores |
| A.3 `A1 523`, `A1 500` | `IND_TIERS_CONNU` sai `N`; `CD_PROD_LIQ` sai do tipo de risco MERCA, pela `RE_PLANPRODUIT_LIQUIDITE` | tirar a coluna do `A1 523`, se não for precisa; a regra do `A1 500`; `gen_merca_pact45.py` |
| B.1 comprimento no P3C | `VARCHAR2(7)` nas três | `030_alter_table_PACT45.sql` e `745_alter_table_PACT45.sql` |
| B.2 `OPE_MORATOIRE` ou `OPE_OPERATION` | só aparece no `COMMENT` da `IND_DIFFAMORT` | o comentário e a futura alimentação |
| B.5 estado de recuperação | nada | a alimentação do `602` e da tabela do HISTC |
| B.6 M3 | nada | a alimentação do M3 |
| C.1 HISTC | `BTR_create_table_HISTC_STATUT_RECOUV.sql`, com 3 colunas e nome propostos por nós | esse script |
| C.2 histórico do MERCA | nada: não existe `HIS_A1_DEGRADE_GMBH` no package | receção, histórico e procedure para a tabela |
| D tabelas START | `RS_RECOUVREMENT` no DDR e no BTR | nomes de coluna em `gen_start_pact45.py`, depois `gen_sfg.py` |
| E uma ou duas tabelas FPCR | uma, com `OBJ_MAITRE` | copiar com outro nome, se forem duas |

## Dos três ficheiros de 23/12, o que falta fazer

O resto (tipos START, `A1 31`, `A1 500`, colunas do P1/P2/M1) já está no código.

- **Alimentar** as 14 colunas no `pack_alim_tab_envoi_crrv4`. O `24.22.1`, o `607` e o
  `620` são `N` fixo e o `M1 500` sai do tipo de risco: não dependem de resposta. O `600`,
  o `601` e o `602` usam o `CD_STATUT_OPE_SYS_INT` do BTR, que não aparece em nenhum
  script do DDR. O `22.222` espera a B.2, e o `602` também a B.5.
- As **quatro tabelas START** que só estão no formulário: pergunta H.
