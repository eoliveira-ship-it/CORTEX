# SFG CORTEX PACT 4.5 — pontos a esclarecer / points à clarifier

> Português do Brasil primeiro, francês em seguida (*version française plus bas*).
> As duas versões têm as mesmas perguntas, com a mesma numeração.

---

# Versão em português do Brasil

Referência: `SFG CORTEX PACT 4.5-SFG V3.0.docx`, salvo em 21/12/2026.

## 0. Qual é a versão válida?

| arquivo | salvo em (hora de Paris) |
|---|---|
| `SFG V3.1.docx` | 20/12/2026, 22h56 |
| `SFG V3.0.docx` | **21/12/2026, 11h50** |

O texto do V3.1 é idêntico ao do V3.0 anterior, de 16/12. As novidades (campos
P1/P2, campos MERCA, tabelas START) estão só no V3.0 de 21/12. Dentro dos dois, a
tabela «Suivi des versions» termina em V1.0 de 13.12.2026.

**Pergunta 0:** o V3.0 de 21/12 é a versão válida?

---

## A. O que bloqueia o desenvolvimento

### A.1 — Os 14 campos novos do P1/P2: nome e tabela

Na seção «Enrichissement du flux CRRV4», a tabela «Création de champs» está com o
`COLUMN_NAME` vazio nas 14 linhas e não diz em quais tabelas do DDR criar os
campos. Propomos estes nomes, a partir do código técnico da Notice V45.02:

| campo | dado | código na Notice | nome proposto |
|---|---|---|---|
| `P1 22.222` / `P2 22.222` | Indicateur différé d'amortissement | `indDiffAmort` | `IND_DIFFAMORT` (igual ao P3C) |
| `P1 24.22.1` | Indicateur dérivé en couverture | `indDerivCouv` | `IND_DERIV_COUV` |
| `P1 600` / `P2 600` | Indicateur Présence de recouvrement | `indPresRecouv` | `IND_PRES_RECOUV` |
| `P1 601` / `P2 601` | Type de recouvrement | `cdTypRecouvAmiaCont` | `CD_TYP_RECOUV` |
| `P1 602` / `P2 602` | Statut de recouvrement | `cdStatRecouv` | `CD_STAT_RECOUV` |
| `P1 607` / `P2 607` | Indicateur de multi financement | `indMultiFin` | `IND_MULTI_FIN` |
| `P1 620` / `P2 620` | Indicateur Exposition financée en devise locale | `indExpFinc` | `IND_EXP_FINC` |
| `M1 500` | Plan Produit Liquidité | `cdPlanProdLiq` | `CD_PROD_LIQ` (igual ao FPCR 500) |

O documento lista `P1 602` duas vezes; consideramos que a segunda é `P2 602`.

**Pergunta A.1:** vocês validam os nomes? As tabelas são `ENG_CORP_P1` e
`ENG_CORP_P2`? E qual é a tabela do `M1 500`?

### A.2 — O arquivo de mapeamento do Corporate

O SFG remete para `Notice PACTV4.5_Grande Clientèle_Corporate_V45.01 –
mapping.xlsx`. Temos a Notice do Corporate, mas sem as colunas de mapeamento.

**Pergunta A.2:** podem nos enviar esse arquivo?

### A.3 — MERCA: `A1 523` e `A1 500`

- **`A1 523` (Indicateur tiers connu).** O SFG lista o campo entre os que devem ser
  criados e manda preencher com `N`. A Notice do Adapté com mapeamento diz «Ne pas
  alimenter / Il n'y aura pas de colonne créé pour ce champ».
- **`A1 500` (Plan Produit Liquidité).** Está sem nome e sem regra.

**Pergunta A.3:** para o `A1 523`, vale o SFG ou a Notice? Se for `N` sempre, é
preciso mesmo criar uma coluna? Para o `A1 500`, podemos usar `CD_PROD_LIQ`?

---

## B. Contradições e regras incompletas

### B.1 — Comprimento dos indicadores do P3C

O SFG dá `ALPHA(7)` para `IND_DIFFAMORT`, `PLAN_ROLLOUT` e `IND_ELIGIBILITE`, mas os
valores previstos têm 1 caractere (`Y`, `N`, `1`). Para o P1/P2, o SFG dá
`ALPHA (1)` ao indicador `22.222`, e a Notice do Corporate dá 1 ao `22.222` e ao
`617` (Plan de roll-out).

**Pergunta B.1:** o comprimento certo dos três é 1? Hoje estão com 7, como no SFG.

### B.2 — `DT_FIN_MRTR` e `STATUT_MRTR`: em qual tabela do BTR?

A seção CRRV4 diz `OPE_MORATOIRE`. A seção P3C diz `OPE_OPERATION`.

**Pergunta B.2:** qual é a tabela certa?

### B.3 — MERCA: data de vencimento (`A1 31`)

O SFG dá `CONTRACTVALUEDATE`, coluna BC, tanto para o `A1 30` como para o `A1 31`. A
Notice do Adapté com mapeamento dá `MATURITYDATE` para o `A1 31`. Adotamos
`MATURITYDATE`.

**Pergunta B.3:** vocês confirmam? Em qual coluna do arquivo MERCA ele está?

### B.4 — MtM (`P1 3.52`)

O texto diz que o MtM é alimentado se `CD_TYPE_RISQUE` = `VAR104` e `EQU101`, e logo
depois que deve ficar vazio para `VAR104`.

**Pergunta B.4:** entendemos que a primeira frase descreve a situação atual e que,
depois da mudança, só `EQU101` continua alimentado. É isso?

### B.5 — Statut de recouvrement (`602`)

1. **EKIP:** `A890` está na lista do estado `1` e também na do estado `2`. Qual campo
   distingue «en cours» de «impayé terminé»?
2. **KSP:** lida na ordem em que está escrita, a regra dá `2` (CLOTURE) sempre que o
   mês anterior era `1`, mesmo que o atraso continue (`IMP1` a `IMP4`).
   Entendemos assim:

   | mês atual | mês anterior | resultado |
   |---|---|---|
   | `IMP0` | vazio | vazio |
   | `IMP0` | `1` ou `2` | `2` |
   | `IMP1` a `IMP4` | vazio ou `1` | `1` |
   | `IMP1` a `IMP4` | `2` | `2` (o estado CLOTURE é mantido) |

3. O estado `3` (EN SUSPENS) existe na tabela START, mas nenhuma regra o usa.

**Pergunta B.5:** qual é o critério do ponto 1? O quadro do ponto 2 está certo,
inclusive na última linha, quando há um novo atraso depois do encerramento? O
estado `3` deve ser usado?

### B.6 — Garantias M3 (`M3 1.19` e `M3 1.93`)

A regra «Mettre Y par défaut» está sob o título «Identifiant technique d'échange du
dépositaire». Entendemos que ela se refere ao indicador de presença no TIGRE
(`M3 1.93`). Para o `M3 1.19` (IDTCA), o documento diz «à définir».

**Pergunta B.6:** está certo para o `M3 1.93`? Qual é a regra do `M3 1.19`?

---

## C. Tabela HISTC e historização

### C.1 — Estrutura da tabela HISTC

O SFG dá duas colunas, `CODE_STATUT_REC` e `LIB_STATUT_REC_FR`. A regra precisa do
valor do mês anterior **de cada operação**, então faltam a operação e o mês.
Propomos acrescentar `DT_ARRETE`, `ID_OPERATION` e `CD_SYS_INT` (sistema de origem), e
o nome `HISTC.OPE_STATUT_RECOUV`, já que o documento não dá nenhum.

**Pergunta C.1:** vocês validam a estrutura e o nome?

### C.2 — Historização dos dados MERCA

O SFG pede para historizar no HCRR todos os dados novos. Pelo que vemos no package de
historização, a tabela dos dados MERCA (`A1_DEGRADE_GMBH`) não é historizada hoje.

**Pergunta C.2:** devemos criar a historização dessa tabela inteira?

---

## D. Tabelas START do recouvrement — para validar

Em duas das quatro tabelas, os cabeçalhos não correspondem aos dados. Seguimos os
dados e não mudamos nenhum valor.

| tabela | cabeçalho no documento | o que criamos |
|---|---|---|
| `RS_DIFF_AMORTISS` | `LIB_DIFF_AMORTISS` | `LIB_DIFF_AMORTISS_FR` |
| `RS_DIFF_AMORTISS` | `LIB_MODE_CALC_INTERETS_FR` (os textos são em inglês) | `LIB_DIFF_AMORTISS_EN` |
| `RS_PRES_RECOUVREMENT` | `CIDE_PRES_RECOUVREMENT` | `CODE_PRES_RECOUVREMENT` |
| `RS_PRES_RECOUVREMENT` | `LIB_PRES_RECOUVREMENT_EN` (os textos são em francês) | `LIB_PRES_RECOUVREMENT_FR` |
| `RS_PRES_RECOUVREMENT` | `LIB_PRES_RECOUVREMENT` (os textos são em inglês) | `LIB_PRES_RECOUVREMENT_EN` |

Na `RS_STATUT_RECOUVREMENT`, `CLOTURE` está traduzido como `FENCE`; o esperado seria
`CLOSED`. Por enquanto mantivemos `FENCE`.

**Pergunta D:** vocês validam os nomes? Trocamos `FENCE` por `CLOSED`?

---

## E. O que ainda depende do negócio

| dado | situação no documento |
|---|---|
| E01 — mudanças nos dados existentes | «fournies dans une 2éme version» |
| `M1 500` / `A1 500` Plan Produit Liquidité | «Pas prêt» / «RG en cours de revue par le métier» |
| `P3C 634` Indicateur Eligibilité CRR3-Art123-4 | «Pas prêt. RG à modifier» |
| `RE_PLANPRODUIT_LIQUIDITE` | sem valor para `SIG201`, `TRE100`, `TRE401`, `TRE504` |
| Mapeamentos FPCR 500 e 512 | «Confirmer la valeur par défaut» |
| FPCR: uma tabela ou duas (corp e retail) | pergunta em aberto; criamos **uma só**, com o campo `OBJ_MAITRE` (P1, P2 ou P3C) |

**Pergunta E:** há datas previstas? E vocês validam uma única tabela FPCR?

---

## F. Arquivo modelo da MERCA

O SFG diz «Ci-joint un fichier template de MERCA», mas no `.docx` que recebemos só há
imagens.

**Pergunta F:** podem nos enviar o arquivo?

---

## G. Correções de redação (não bloqueiam)

| onde | está escrito | deveria ser |
|---|---|---|
| antes da tabela `RS_DIFF_AMORTISS` | «nommée RS_PRES_RECOUVREMENT» | `RS_DIFF_AMORTISS` |
| antes da tabela `RS_STATUT_RECOUVREMENT` | «nommée RS_TYPE_RECOUVREMENT» | `RS_STATUT_RECOUVREMENT` |
| CRR ADAPTE, criação dos campos | «Création des deux champs suivants» | são oito campos |

---
---

# Version française

Référence : `SFG CORTEX PACT 4.5-SFG V3.0.docx`, enregistré le 21/12/2026.

## 0. Quelle est la version valide ?

| fichier | enregistré le (heure de Paris) |
|---|---|
| `SFG V3.1.docx` | 20/12/2026, 22h56 |
| `SFG V3.0.docx` | **21/12/2026, 11h50** |

Le texte du V3.1 est identique à celui du V3.0 précédent, du 16/12. Les nouveautés
(champs P1/P2, champs MERCA, tables START) figurent uniquement dans le V3.0 du 21/12.
Dans les deux fichiers, le tableau « Suivi des versions » s'arrête à la V1.0 du
13.12.2026.

**Question 0 :** le V3.0 du 21/12 est-il bien la version valide ?

---

## A. Points bloquants pour le développement

### A.1 — Les 14 nouveaux champs P1/P2 : nom et table

Dans la section « Enrichissement du flux CRRV4 », le tableau « Création de champs » a
la colonne `COLUMN_NAME` vide sur les 14 lignes et n'indique pas dans quelles tables
de DDR créer les champs. Nous proposons les noms suivants, à partir du code technique
de la Notice V45.02 :

| champ | donnée | code dans la Notice | nom proposé |
|---|---|---|---|
| `P1 22.222` / `P2 22.222` | Indicateur différé d'amortissement | `indDiffAmort` | `IND_DIFFAMORT` (comme pour le P3C) |
| `P1 24.22.1` | Indicateur dérivé en couverture | `indDerivCouv` | `IND_DERIV_COUV` |
| `P1 600` / `P2 600` | Indicateur Présence de recouvrement | `indPresRecouv` | `IND_PRES_RECOUV` |
| `P1 601` / `P2 601` | Type de recouvrement | `cdTypRecouvAmiaCont` | `CD_TYP_RECOUV` |
| `P1 602` / `P2 602` | Statut de recouvrement | `cdStatRecouv` | `CD_STAT_RECOUV` |
| `P1 607` / `P2 607` | Indicateur de multi financement | `indMultiFin` | `IND_MULTI_FIN` |
| `P1 620` / `P2 620` | Indicateur Exposition financée en devise locale | `indExpFinc` | `IND_EXP_FINC` |
| `M1 500` | Plan Produit Liquidité | `cdPlanProdLiq` | `CD_PROD_LIQ` (comme pour le FPCR 500) |

Le document mentionne deux fois `P1 602` ; nous considérons que la seconde ligne
correspond à `P2 602`.

**Question A.1 :** validez-vous ces noms ? Les tables concernées sont-elles bien
`ENG_CORP_P1` et `ENG_CORP_P2` ? Et quelle est la table pour le `M1 500` ?

### A.2 — Le fichier de mapping Corporate

Le SFG renvoie au fichier `Notice PACTV4.5_Grande Clientèle_Corporate_V45.01 –
mapping.xlsx`. Nous avons la Notice Corporate, mais sans les colonnes de mapping.

**Question A.2 :** pouvez-vous nous envoyer ce fichier ?

### A.3 — MERCA : `A1 523` et `A1 500`

- **`A1 523` (Indicateur tiers connu).** Le SFG le place parmi les champs à créer et
  demande de mettre `N` par défaut. La Notice Adapté avec mapping indique « Ne pas
  alimenter / Il n'y aura pas de colonne créé pour ce champ ».
- **`A1 500` (Plan Produit Liquidité).** Il n'a ni nom de colonne ni règle de gestion.

**Question A.3 :** pour le `A1 523`, faut-il suivre le SFG ou la Notice ? Si la valeur
est toujours `N`, faut-il vraiment créer une colonne ? Pour le `A1 500`, pouvons-nous
retenir `CD_PROD_LIQ` ?

---

## B. Contradictions et règles incomplètes

### B.1 — Longueur des indicateurs du P3C

Le SFG indique `ALPHA(7)` pour `IND_DIFFAMORT`, `PLAN_ROLLOUT` et `IND_ELIGIBILITE`,
alors que les valeurs prévues font 1 caractère (`Y`, `N`, `1`). Pour le P1/P2, le SFG
indique `ALPHA (1)` pour l'indicateur `22.222`, et la Notice Corporate donne une
longueur de 1 pour le `22.222` et le `617` (Plan de roll-out).

**Question B.1 :** la bonne longueur est-elle 1 pour les trois champs ? Ils sont
actuellement en 7, comme dans le SFG.

### B.2 — `DT_FIN_MRTR` et `STATUT_MRTR` : dans quelle table de BTR ?

La section CRRV4 indique `OPE_MORATOIRE`. La section P3C indique `OPE_OPERATION`.

**Question B.2 :** quelle est la bonne table ?

### B.3 — MERCA : date d'échéance (`A1 31`)

Le SFG donne `CONTRACTVALUEDATE`, colonne BC, à la fois pour le `A1 30` et pour le
`A1 31`. La Notice Adapté avec mapping donne `MATURITYDATE` pour le `A1 31`. Nous avons
retenu `MATURITYDATE`.

**Question B.3 :** confirmez-vous ? Dans quelle colonne du fichier MERCA se
trouve-t-il ?

### B.4 — MtM (`P1 3.52`)

Le texte indique que le MtM est alimenté si `CD_TYPE_RISQUE` = `VAR104` et `EQU101`,
puis qu'il doit être laissé à vide pour `VAR104`.

**Question B.4 :** nous comprenons que la première phrase décrit l'existant et
qu'après l'évolution seul `EQU101` reste alimenté. Est-ce bien cela ?

### B.5 — Statut de recouvrement (`602`)

1. **EKIP :** `A890` figure à la fois dans la liste du statut `1` et dans celle du
   statut `2`. Quel champ permet de distinguer « en cours » de « impayé terminé » ?
2. **KSP :** lue dans l'ordre où elle est écrite, la règle donne `2` (CLOTURE) dès que
   le statut du mois précédent était `1`, même si l'impayé est toujours en cours
   (`IMP1` à `IMP4`). Voici notre compréhension :

   | mois en cours | mois précédent | résultat |
   |---|---|---|
   | `IMP0` | vide | vide |
   | `IMP0` | `1` ou `2` | `2` |
   | `IMP1` à `IMP4` | vide ou `1` | `1` |
   | `IMP1` à `IMP4` | `2` | `2` (le statut CLOTURE est conservé) |

3. Le statut `3` (EN SUSPENS) existe dans la table START, mais aucune règle ne
   l'utilise.

**Question B.5 :** quel est le critère pour le point 1 ? Le tableau du point 2 est-il
correct, y compris la dernière ligne, en cas de nouvel impayé après la clôture ? Le
statut `3` doit-il être utilisé ?

### B.6 — Sûretés M3 (`M3 1.19` et `M3 1.93`)

La règle « Mettre Y par défaut » est placée sous le titre « Identifiant technique
d'échange du dépositaire ». Nous comprenons qu'elle concerne l'indicateur de présence
dans TIGRE (`M3 1.93`). Pour le `M3 1.19` (IDTCA), le document indique « à définir ».

**Question B.6 :** est-ce correct pour le `M3 1.93` ? Quelle est la règle pour le
`M3 1.19` ?

---

## C. Table HISTC et historisation

### C.1 — Structure de la table HISTC

Le SFG donne deux colonnes, `CODE_STATUT_REC` et `LIB_STATUT_REC_FR`. Or la règle a
besoin de la valeur du mois précédent **pour chaque opération** : il manque donc
l'opération et le mois. Nous proposons d'ajouter `DT_ARRETE`, `ID_OPERATION` et
`CD_SYS_INT` (système d'origine), et de nommer la table `HISTC.OPE_STATUT_RECOUV`,
puisque le document ne lui donne pas de nom.

**Question C.1 :** validez-vous la structure et le nom ?

### C.2 — Historisation des données MERCA

Le SFG demande d'historiser dans HCRR toutes les nouvelles données. D'après le package
d'historisation, la table des données MERCA (`A1_DEGRADE_GMBH`) n'est pas historisée
aujourd'hui.

**Question C.2 :** devons-nous mettre en place l'historisation de toute cette table ?

---

## D. Tables START du recouvrement — à valider

Dans deux des quatre tables, les en-têtes ne correspondent pas aux données. Nous avons
suivi les données et n'avons modifié aucune valeur.

| table | en-tête dans le document | ce que nous avons créé |
|---|---|---|
| `RS_DIFF_AMORTISS` | `LIB_DIFF_AMORTISS` | `LIB_DIFF_AMORTISS_FR` |
| `RS_DIFF_AMORTISS` | `LIB_MODE_CALC_INTERETS_FR` (les libellés sont en anglais) | `LIB_DIFF_AMORTISS_EN` |
| `RS_PRES_RECOUVREMENT` | `CIDE_PRES_RECOUVREMENT` | `CODE_PRES_RECOUVREMENT` |
| `RS_PRES_RECOUVREMENT` | `LIB_PRES_RECOUVREMENT_EN` (les libellés sont en français) | `LIB_PRES_RECOUVREMENT_FR` |
| `RS_PRES_RECOUVREMENT` | `LIB_PRES_RECOUVREMENT` (les libellés sont en anglais) | `LIB_PRES_RECOUVREMENT_EN` |

Dans `RS_STATUT_RECOUVREMENT`, `CLOTURE` est traduit par `FENCE` ; on attendrait plutôt
`CLOSED`. Nous avons conservé `FENCE` pour l'instant.

**Question D :** validez-vous ces noms ? Faut-il remplacer `FENCE` par `CLOSED` ?

---

## E. Points en attente du métier

| donnée | état dans le document |
|---|---|
| E01 — modifications sur les données existantes | « fournies dans une 2éme version » |
| `M1 500` / `A1 500` Plan Produit Liquidité | « Pas prêt » / « RG en cours de revue par le métier » |
| `P3C 634` Indicateur Eligibilité CRR3-Art123-4 | « Pas prêt. RG à modifier » |
| `RE_PLANPRODUIT_LIQUIDITE` | pas de valeur pour `SIG201`, `TRE100`, `TRE401`, `TRE504` |
| Mappings FPCR 500 et 512 | « Confirmer la valeur par défaut » |
| FPCR : une table ou deux (corp et retail) | question ouverte ; nous en avons créé **une seule**, avec le champ `OBJ_MAITRE` (P1, P2 ou P3C) |

**Question E :** avez-vous des dates prévisionnelles ? Et validez-vous une table FPCR
unique ?

---

## F. Fichier template MERCA

Le SFG indique « Ci-joint un fichier template de MERCA », mais le `.docx` que nous
avons reçu ne contient que des images.

**Question F :** pouvez-vous nous envoyer ce fichier ?

---

## G. Corrections de rédaction (non bloquantes)

| où | texte actuel | à corriger en |
|---|---|---|
| avant la table `RS_DIFF_AMORTISS` | « nommée RS_PRES_RECOUVREMENT » | `RS_DIFF_AMORTISS` |
| avant la table `RS_STATUT_RECOUVREMENT` | « nommée RS_TYPE_RECOUVREMENT » | `RS_STATUT_RECOUVREMENT` |
| CRR ADAPTE, création des champs | « Création des deux champs suivants » | il y a huit champs |
