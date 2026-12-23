# SFG CORTEX PACT 4.5 — pontos a esclarecer / points à clarifier

> Documento para enviar à MOA. Versão em português do Brasil primeiro, versão em
> francês a seguir. As duas dizem o mesmo.
>
> Referência: `SFG CORTEX PACT 4.5-SFG V3.0.docx`, gravado em 21/12/2026 às
> 10h50.

---
---

# Versão em português do Brasil

## Antes de mais: qual é a versão boa?

Há dois ficheiros no repositório, e as datas estão ao contrário dos nomes:

| ficheiro | gravado em |
|---|---|
| `...SFG V3.1.docx` | 20/12/2026, 21h56 |
| `...SFG V3.0.docx` | **21/12/2026, 10h50** |

O ficheiro chamado **V3.1 não traz nenhuma alteração de conteúdo** em relação à
versão anterior do V3.0 — mesmo número de palavras, de caracteres e de páginas.
Todo o conteúdo novo está no ficheiro chamado **V3.0**, que é o mais recente.

A tabela «Suivi des versions» dentro do documento continua a acabar em **V1.0 de
13.12.2026**.

**Pergunta:** confirmam que é o ficheiro chamado V3.0 (21/12) o bom, e podem
atualizar a numeração para a próxima versão?

---

## A. Os dois pontos que bloqueiam o desenvolvimento

### A.1 — As 14 colunas novas do P1/P2 não têm nome

Na secção «Enrichissement du flux CRRV4», a tabela **«Création de champs»** tem
14 linhas com o tipo e o código da notice (`P1 22.222`, `P1 600`, `P2 601`, …),
mas a coluna **`COLUMN_NAME` está em branco nas 14**.

As regras de gestão estão todas descritas e são claras. **Falta só o nome das
colunas** — sem ele não é possível escrever os `ALTER TABLE`.

**Pergunta:** podem dar os nomes das 14 colunas?

### A.2 — Duas das 8 colunas do MERCA também não têm nome

Na secção «Enrichissement du flux CRR ADAPTE», seis dos oito campos vêm com o
nome. Faltam os nomes de:

| código | dado |
|---|---|
| `A1 523` | Indicateur tiers connu |
| `A1 500` | Plan Produit Liquidité |

**Pergunta:** podem dar esses dois nomes? Entretanto, implementámos
`IND_TIERS_CONNU` e `CD_PROD_LIQ` — este último porque é o nome que o próprio
SFG dá a esta mesma data no `FPCR 500`. **A confirmar.**

---

## B. Três contradições dentro do documento

### B.1 — O `IND_DIFFAMORT` é `ALPHA(1)` ou `ALPHA(7)`?

| secção | diz |
|---|---|
| Enrichissement du flux P3C | `ALPHA(7)` |
| Enrichissement du flux CRRV4 (nova) | `ALPHA (1)` |

É o mesmo dado (`22.222`, Indicateur différé d'amortissement) e os valores são
`Y` e `N`.

**Pergunta:** qual é o comprimento certo? Implementámos `VARCHAR2(7)`, que era o
que o documento dizia quando o script foi escrito. Se for 1, preferimos corrigir
**antes da MEP**, não depois de haver dados em produção.

### B.2 — O `DT_FIN_MRTR` e o `STATUT_MRTR` estão em que tabela?

| secção | diz |
|---|---|
| Enrichissement du flux CRRV4 (nova) | `OPE_MORATOIRE` |
| Enrichissement du flux P3C | `OPE_OPERATION` |

**Pergunta:** qual é a tabela certa? Com a errada o `SELECT` dá `ORA-00904` e o
batch para — o que, ao menos, é um erro visível.

### B.3 — Duas datas do MERCA apontam para o mesmo campo

| dado | campo no ficheiro MERCA | coluna |
|---|---|---|
| Date de valeur de prise d'effet du contrat (`A1 30`) | `CONTRACTVALUEDATE` | BC |
| Date d'échéance du contrat (`A1 31`) | `CONTRACTVALUEDATE` | BC |

**Pergunta:** qual é o campo da data de vencimento (`A1 31`) no ficheiro MERCA?

---

## C. A tabela do HISTC

### C.1 — A estrutura dada não permite escrever a regra

O SFG manda criar uma tabela no HISTC do BTR, *«alimentée avec les données de
statut du mois précédent pour chaque opération»*, e dá a estrutura: duas colunas,
`CODE_STATUT_REC` e `LIB_STATUT_REC_FR`.

Com essas duas colunas a regra não se consegue escrever: **não há operação e não
há mês**. A regra do `Statut de recouvrement` precisa de ler, para uma operação
concreta, o valor do mês anterior.

**Pergunta:** confirmam o acréscimo de `DT_ARRETE`, `ID_OPERATION` e
`CD_SYS_INT`? (A `CD_SYS_INT` porque a `ID_OPERATION` só é única com o sistema
de origem.)

### C.2 — A tabela não tem nome no documento

**Pergunta:** confirmam `HISTC.OPE_STATUT_RECOUV`? O nome é proposta nossa.

---

## D. Tabelas START do recouvrement — confirmação do que implementámos

Os cabeçalhos das quatro tabelas não batem com os dados listados por baixo.
Seguimos **os dados**. Nenhum valor foi alterado.

| tabela | o documento diz | implementámos |
|---|---|---|
| `RS_PRES_RECOUVREMENT` | `CIDE_PRES_RECOUVREMENT` | `CODE_PRES_RECOUVREMENT` |
| `RS_DIFF_AMORTISS` | 3.ª coluna `LIB_MODE_CALC_INTERETS_FR` | `LIB_DIFF_AMORTISS_EN` |
| `RS_PRES_RECOUVREMENT` | `_EN` na 2.ª coluna, sem sufixo na 3.ª | `_FR` e depois `_EN` |

**Pergunta:** confirmam?

Mais um ponto, pequeno mas com consequência: os libellés ingleses da
`RS_PRES_RECOUVREMENT` vêm no documento com **espaços inquebráveis** (`U+00A0`)
no meio das palavras. Escrevemo-los com espaço normal — um espaço inquebrável
dentro de um valor de referência nunca corresponderia num `WHERE`.

---

## E. Gralhas de redação, para uma próxima versão

Não bloqueiam nada, mas convém o documento ficar certo.

| onde | o que está |
|---|---|
| antes da `RS_DIFF_AMORTISS` | diz *«Table START, nommée RS_PRES_RECOUVREMENT»* |
| antes da `RS_STATUT_RECOUVREMENT` | diz *«Table START, nommée RS_TYPE_RECOUVREMENT»* |
| «Création de champs» do P1/P2 | `P1 602 Statut de recouvrement` aparece **duas vezes**; a segunda deve ser `P2 602` |
| `RS_STATUT_RECOUVREMENT` | `CLOTURE` traduzido por `FENCE`; deve ser `CLOSED`. Mantivemos `FENCE` no script, letra a letra, à espera de confirmação |

---

## F. O que ainda está em espera do negócio

Para sabermos o que podemos planear:

| dado | estado no documento |
|---|---|
| campos do **E01** | continuam remetidos para outra versão |
| `Plan Produit Liquidité` (`M1 500`, `A1 500`) | *«Pas prêt. En cours de finalisation par le métier»* |
| `Indicateur Eligibilité CRR3-Art123-4` | *«Pas prêt. RG à modifier»* |
| 4 valores da `RE_PLANPRODUIT_LIQUIDITE` | `SIG201`, `TRE100`, `TRE401`, `TRE504` continuam vazios |
| 1 tabela FPCR ou 2 (retail e corp) | a pergunta continua em aberto no documento |

**Há previsão de data para estes pontos?**

---

## G. Dois pedidos práticos

1. **O ficheiro modelo da MERCA.** O documento diz que vai em anexo, mas **não há
   ficheiro anexado dentro do `.docx`** — só imagens. Podem enviá-lo à parte?

2. **A «Version du flux» a alimentar com `"45"`.** O documento dá agora o valor,
   mas não conseguimos localizar onde este campo é escrito. Podem indicar em que
   fluxo e em que posição?

---
---

# Version en français

## Avant tout : quelle est la bonne version ?

Il y a deux fichiers, et les dates ne correspondent pas aux noms :

| fichier | enregistré le |
|---|---|
| `...SFG V3.1.docx` | 20/12/2026, 21h56 |
| `...SFG V3.0.docx` | **21/12/2026, 10h50** |

Le fichier nommé **V3.1 n'apporte aucune modification de contenu** par rapport à
la version précédente du V3.0 — même nombre de mots, de caractères et de pages.
Tout le contenu nouveau se trouve dans le fichier nommé **V3.0**, qui est le plus
récent.

Le tableau « Suivi des versions » à l'intérieur du document se termine toujours
par **V1.0 du 13.12.2026**.

**Question :** confirmez-vous que c'est bien le fichier nommé V3.0 (21/12) qui
fait foi, et pouvez-vous mettre la numérotation à jour pour la prochaine
version ?

---

## A. Les deux points qui bloquent le développement

### A.1 — Les 14 nouvelles colonnes P1/P2 n'ont pas de nom

Dans la section « Enrichissement du flux CRRV4 », le tableau **« Création de
champs »** comporte 14 lignes avec le type et le code de la notice
(`P1 22.222`, `P1 600`, `P2 601`, …), mais la colonne **`COLUMN_NAME` est vide
sur les 14 lignes**.

Les règles de gestion sont toutes décrites et sont claires. **Il ne manque que
le nom des colonnes** — sans lui, il n'est pas possible d'écrire les
`ALTER TABLE`.

**Question :** pouvez-vous nous communiquer les noms des 14 colonnes ?

### A.2 — Deux des 8 colonnes MERCA n'ont pas de nom non plus

Dans la section « Enrichissement du flux CRR ADAPTE », six des huit champs sont
nommés. Il manque les noms de :

| code | donnée |
|---|---|
| `A1 523` | Indicateur tiers connu |
| `A1 500` | Plan Produit Liquidité |

**Question :** pouvez-vous nous communiquer ces deux noms ? En attendant, nous
avons mis en place `IND_TIERS_CONNU` et `CD_PROD_LIQ` — ce dernier parce que
c'est le nom que le SFG lui-même donne à cette même donnée dans le `FPCR 500`.
**À confirmer.**

---

## B. Trois contradictions à l'intérieur du document

### B.1 — `IND_DIFFAMORT` est-il en `ALPHA(1)` ou en `ALPHA(7)` ?

| section | indique |
|---|---|
| Enrichissement du flux P3C | `ALPHA(7)` |
| Enrichissement du flux CRRV4 (nouvelle) | `ALPHA (1)` |

Il s'agit de la même donnée (`22.222`, Indicateur différé d'amortissement) et
les valeurs sont `Y` et `N`.

**Question :** quelle est la bonne longueur ? Nous avons mis en place
`VARCHAR2(7)`, ce qui correspondait au document au moment de l'écriture du
script. Si c'est 1, nous préférons corriger **avant la MEP**, et non une fois
qu'il y aura des données en production.

### B.2 — `DT_FIN_MRTR` et `STATUT_MRTR` : dans quelle table ?

| section | indique |
|---|---|
| Enrichissement du flux CRRV4 (nouvelle) | `OPE_MORATOIRE` |
| Enrichissement du flux P3C | `OPE_OPERATION` |

**Question :** quelle est la bonne table ? Avec la mauvaise, le `SELECT` renvoie
`ORA-00904` et le batch s'arrête — ce qui est au moins une erreur visible.

### B.3 — Deux dates MERCA pointent vers le même champ

| donnée | champ dans le fichier MERCA | colonne |
|---|---|---|
| Date de valeur de prise d'effet du contrat (`A1 30`) | `CONTRACTVALUEDATE` | BC |
| Date d'échéance du contrat (`A1 31`) | `CONTRACTVALUEDATE` | BC |

**Question :** quel est le champ correspondant à la date d'échéance (`A1 31`)
dans le fichier MERCA ?

---

## C. La table HISTC

### C.1 — La structure fournie ne permet pas d'écrire la règle

Le SFG demande de créer une table dans HISTC de BTR, « alimentée avec les
données de statut du mois précédent pour chaque opération », et en donne la
structure : deux colonnes, `CODE_STATUT_REC` et `LIB_STATUT_REC_FR`.

Avec ces deux colonnes, la règle ne peut pas être écrite : **il n'y a ni
opération ni mois**. La règle du `Statut de recouvrement` doit lire, pour une
opération donnée, la valeur du mois précédent.

**Question :** confirmez-vous l'ajout de `DT_ARRETE`, `ID_OPERATION` et
`CD_SYS_INT` ? (`CD_SYS_INT` parce que `ID_OPERATION` n'est unique qu'avec le
système d'origine.)

### C.2 — La table n'est pas nommée dans le document

**Question :** confirmez-vous `HISTC.OPE_STATUT_RECOUV` ? Ce nom est une
proposition de notre part.

---

## D. Tables START du recouvrement — confirmation de ce qui a été mis en place

Les en-têtes des quatre tables ne correspondent pas aux données listées
en dessous. Nous avons suivi **les données**. Aucune valeur n'a été modifiée.

| table | le document indique | mis en place |
|---|---|---|
| `RS_PRES_RECOUVREMENT` | `CIDE_PRES_RECOUVREMENT` | `CODE_PRES_RECOUVREMENT` |
| `RS_DIFF_AMORTISS` | 3ᵉ colonne `LIB_MODE_CALC_INTERETS_FR` | `LIB_DIFF_AMORTISS_EN` |
| `RS_PRES_RECOUVREMENT` | `_EN` en 2ᵉ colonne, sans suffixe en 3ᵉ | `_FR` puis `_EN` |

**Question :** confirmez-vous ?

Un point supplémentaire, mineur mais avec une conséquence réelle : les libellés
anglais de `RS_PRES_RECOUVREMENT` contiennent dans le document des **espaces
insécables** (`U+00A0`) entre les mots. Nous les avons écrits avec des espaces
normaux — un espace insécable à l'intérieur d'une valeur de référence ne
correspondrait jamais dans un `WHERE`.

---

## E. Coquilles de rédaction, pour une prochaine version

Elles ne bloquent rien, mais il serait bon que le document soit juste.

| où | ce qui est écrit |
|---|---|
| avant `RS_DIFF_AMORTISS` | « Table START, nommée RS_PRES_RECOUVREMENT » |
| avant `RS_STATUT_RECOUVREMENT` | « Table START, nommée RS_TYPE_RECOUVREMENT » |
| « Création de champs » P1/P2 | `P1 602 Statut de recouvrement` figure **deux fois** ; la seconde devrait être `P2 602` |
| `RS_STATUT_RECOUVREMENT` | `CLOTURE` traduit par `FENCE` ; il faudrait `CLOSED`. Nous avons conservé `FENCE` dans le script, à l'identique, dans l'attente de confirmation |

---

## F. Ce qui reste en attente du métier

Afin que nous puissions planifier :

| donnée | état dans le document |
|---|---|
| champs de l'**E01** | toujours renvoyés à une autre version |
| `Plan Produit Liquidité` (`M1 500`, `A1 500`) | « Pas prêt. En cours de finalisation par le métier » |
| `Indicateur Eligibilité CRR3-Art123-4` | « Pas prêt. RG à modifier » |
| 4 valeurs de `RE_PLANPRODUIT_LIQUIDITE` | `SIG201`, `TRE100`, `TRE401`, `TRE504` toujours vides |
| 1 table FPCR ou 2 (retail et corp) | la question reste ouverte dans le document |

**Avez-vous une date prévisionnelle pour ces points ?**

---

## G. Deux demandes pratiques

1. **Le fichier template MERCA.** Le document indique qu'il est ci-joint, mais
   **aucun fichier n'est attaché dans le `.docx`** — uniquement des images.
   Pouvez-vous nous l'envoyer séparément ?

2. **La « Version du flux » à alimenter à `"45"`.** Le document donne désormais
   la valeur, mais nous n'arrivons pas à localiser l'endroit où ce champ est
   écrit. Pouvez-vous nous préciser dans quel flux et à quelle position ?
