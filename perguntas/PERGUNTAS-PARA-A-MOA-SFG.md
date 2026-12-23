# Perguntas para a MOA — SFG PACT 4.5 V3.0

> **Para enviar, usar o [`QUESTIONS-MOA-SFG-V3.0.md`](QUESTIONS-MOA-SFG-V3.0.md)**
> — mesmas perguntas, em pt-BR e em francês, sem referências aos nossos scripts.
> Este ficheiro é a versão de trabalho, com os ponteiros para o código.

Situação em **23/12/2026**, a partir do SFG V3.0 gravado em **21/12 às 10:50**
(o ficheiro `chamados/SFG CORTEX PACT 4.5-SFG V3.0.docx`).

Estas são para a **MOA (Marsila / Yacine)**, não para a DSID — são questões de
conteúdo do documento, não de infraestrutura. As da DSID estão no
`PERGUNTAS-PARA-A-DSID.md`.

> **Antes de mais: o ficheiro «V3.1» é mais antigo que o «V3.0».**
> O V3.1 foi gravado a 20/12 às 21:56 e o V3.0 a 21/12 às 10:50. O `document.xml`
> do V3.1 é **byte a byte igual** ao do V3.0 antigo: é uma gravação sem nenhuma
> alteração de conteúdo. Todo o conteúdo novo está no ficheiro chamado V3.0.
> **Confirmar qual é o bom**, porque os nomes estão ao contrário das datas.

---

## As que bloqueiam trabalho

### 1 — As 14 colunas novas do P1/P2 não têm nome

A tabela «Création de champs» da secção do fluxo CRRV4 lista 14 campos com o
tipo e o código da Notice (`P1 22.222`, `P1 600`, `P2 601`, …), mas a coluna
`COLUMN_NAME` está **em branco nas 14 linhas**.

**O que muda com a resposta:** sem nome de coluna não há `ALTER TABLE`. É a
única coisa que impede entregar o E02 inteiro — as regras de gestão já lá estão
todas, e são claras.

### 2 — Duas das 8 colunas do MERCA também não têm nome

Na secção do CRR ADAPTE, seis campos vêm com o nome (`CD_TYPE_RISQUE`,
`REF_ID_TIERS_CORP`, `ID_TIERS_CORP`, `DT_ENGAGEMENT`, `DT_VAL_PRIS_EFF`,
`DT_MATURITE`) e dois vêm em branco: o `A1 523` (Indicateur tiers connu) e o
`A1 500` (Plan Produit Liquidité).

**Nota adicional:** a `DT_VAL_PRIS_EFF` e a `DT_MATURITE` apontam **as duas** para
o mesmo campo do ficheiro MERCA — `CONTRACTVALUEDATE`, coluna BC. Uma das duas
está errada; a `DT_MATURITE` devia apanhar a data de vencimento.

---

## As contradições dentro do próprio documento

### 3 — O `IND_DIFFAMORT` é `ALPHA(1)` ou `ALPHA(7)`?

A secção do P3C diz `ALPHA(7)`. A secção nova do P1/P2 diz `ALPHA (1)` para o
mesmo campo (`22.222`, Indicateur différé d'amortissement), e os valores são `Y`
e `N`.

**O que muda com a resposta:** o `030_alter_table_PACT45.sql` já entregue tem
`VARCHAR2(7)`, que foi o que o documento dizia quando foi escrito. Se a resposta
for 1, é um `ALTER` de uma linha — mas tem de ser antes da MEP, não depois de
haver dados.

### 4 — O `DT_FIN_MRTR` e o `STATUT_MRTR` estão na `OPE_OPERATION` ou na `OPE_MORATOIRE`?

| onde no SFG | diz |
|---|---|
| secção P1/P2 (nova) | `DT_FIN_MRTR` e `Statut_MRTR` na **`OPE_MORATOIRE`** |
| secção P3C | `DT_FIN_MRTR` e `STATUT_MRTR` na **`OPE_OPERATION`** |

**O que muda com a resposta:** é a tabela de onde se lê. Com a errada o
`SELECT` dá `ORA-00904` e o batch para — o que, ao menos, é um erro barulhento.

---

## As da tabela do HISTC

### 5 — A estrutura que o SFG dá não permite escrever a regra

O SFG manda criar uma tabela no HISTC do BTR *«alimentée avec les données de
statut du mois précédent pour chaque opération»*, e dá a estrutura: duas
colunas, `CODE_STATUT_REC` e `LIB_STATUT_REC_FR`.

Com essas duas a regra **não se escreve**: não há operação e não há mês. A
regra do `Statut de recouvrement` precisa de ler, para a operação X, o valor de
M-1.

**O que fizemos:** acrescentámos `DT_ARRETE`, `ID_OPERATION` e `CD_SYS_INT`
(esta porque a `ID_OPERATION` só é única com o sistema de origem), cada uma
marcada no script. **Confirmar.**

### 6 — A tabela do HISTC não tem nome no documento

Está `HISTC.OPE_STATUT_RECOUV`, que é proposta nossa.

---

## As gralhas, para corrigir numa próxima versão

Não bloqueiam nada — seguimos os dados, não os cabeçalhos — mas convém o
documento ficar certo.

| onde | o que está | o que devia ser |
|---|---|---|
| `RS_PRES_RECOUVREMENT` | `CIDE_PRES_RECOUVREMENT` | `CODE_PRES_RECOUVREMENT` |
| `RS_DIFF_AMORTISS` | 3ª coluna `LIB_MODE_CALC_INTERETS_FR` | é o libellé inglês; o nome vem doutra tabela |
| `RS_PRES_RECOUVREMENT` | cabeçalho `_EN` depois sem sufixo | os dados estão FR e depois EN — cabeçalho trocado |
| `RS_PRES_RECOUVREMENT` | valores ingleses com espaço inquebrável (`U+00A0`) | espaço normal |
| frase antes da `RS_DIFF_AMORTISS` | *«Table START, nommée RS_PRES_RECOUVREMENT»* | é a `RS_DIFF_AMORTISS` |
| frase antes da `RS_STATUT_RECOUVREMENT` | *«Table START, nommée RS_TYPE_RECOUVREMENT»* | é a `RS_STATUT_RECOUVREMENT` |
| lista «Création de champs» do P1/P2 | `P1 602 Statut de recouvrement` **duas vezes** | a segunda devia ser `P2 602` |
| `RS_STATUT_RECOUVREMENT` | `CLOTURE` → `FENCE` | `CLOSED`. Ficou `FENCE` no script, letra a letra, à espera de confirmação |

---

## O que continua a faltar

| o que | estado |
|---|---|
| as colunas do **E01** | o SFG continua a remetê-las para outra versão |
| o `Plan Produit Liquidité` (`M1 500` e `A1 500`) | *«Pas prêt. En cours de finalisation par le métier»* |
| o `Indicateur Eligibilité CRR3-Art123-4` | *«Pas prêt. RG à modifier»* |
| os 4 valores em branco da `RE_PLANPRODUIT_LIQUIDITE` | `SIG201`, `TRE100`, `TRE401`, `TRE504` continuam vazios |
| o template do ficheiro **MERCA** | o SFG diz *«ci-joint»*, mas **não há ficheiro anexado dentro do `.docx`** — só imagens. Está no `G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\1. Leasing\Fichiers de travail` |
