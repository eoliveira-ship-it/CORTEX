# SFG CORTEX PACT 4.5 — pontos a esclarecer / points à clarifier

> Português do Brasil primeiro, francês em seguida (*version française plus bas*).
> As duas versões têm as mesmas perguntas, com a mesma numeração.

---

# Versão em português do Brasil

Referência: `SFG CORTEX PACT 4.5-SFG V3.0.docx`, salvo em 21/12/2026.

Levamos em conta também os três arquivos recebidos em 23/12: o mapping do Corporate
(`V45.01 - mapping_V3`), o do Adapté (`V45-mapping V2`) e o formulário START
(`Formulaire START_CORTEX_PACT4.5_BTR_DDR.xls`).

**Já respondido por esses arquivos** (a numeração das outras perguntas não mudou):

| pergunta | resposta |
|---|---|
| A.2 mapping do Corporate | recebido |
| B.3 data de vencimento do MERCA (`A1 31`) | `MATURITYDATE`, coluna BB |
| B.4 MtM (`P1 3.52`) | vazio para `VAR104`, sem mudança para `EQU101` |

---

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

### A.1 — Os 14 campos novos do P1/P2: nomes

O mapping confirma as tabelas `ENG_CORP_P1` e `ENG_CORP_P2` e dá dois nomes:
`IND_DIFF_AMORT` (22.222) e `CD_PROD_LIQ` (M1 500). Para os outros, propomos nomes a
partir do código técnico da Notice V45.02:

| campo | dado | nome proposto |
|---|---|---|
| `P1 24.22.1` | Indicateur dérivé en couverture | `IND_DERIV_COUV` |
| `P1 600` / `P2 600` | Indicateur Présence de recouvrement | `IND_PRES_RECOUV` |
| `P1 601` / `P2 601` | Type de recouvrement | `CD_TYP_RECOUV` |
| `P1 602` / `P2 602` | Statut de recouvrement | `CD_STAT_RECOUV` |
| `P1 607` / `P2 607` | Indicateur de multi financement | `IND_MULTI_FIN` |
| `P1 620` / `P2 620` | Indicateur Exposition financée en devise locale | `IND_EXP_FINC` |

**Pergunta A.1:**

1. Vocês validam os nomes propostos?
2. Para o 22.222, o mapping diz `IND_DIFF_AMORT` (P1/P2) e o SFG diz `IND_DIFFAMORT`
   (P3C). Mantemos os dois nomes ou usamos um só?
3. Para o `M1 500`, o mapping diz «Table M1 DDR». Entendemos que é a `SURETE_M1`. Certo?
4. Para o `P2 607`, o mapping indica a tabela `Eng_Corp_P1`. É `ENG_CORP_P2`, certo?

### A.3 — MERCA: `A1 523` e `A1 500`

- **`A1 523` (Indicateur tiers connu).** O mapping V2 diz «Mettre "N"», com «Inclus
  CALF» = NON, e não dá nome de coluna. O SFG lista o campo entre os que devem ser
  criados.
- **`A1 500` (Plan Produit Liquidité).** O mapping V2 dá a regra (pelo tipo de risco),
  mas cita só `ENG_CORP_P1`, `ENG_CORP_P2` e `CREDIT_P3`, e não os dados MERCA.

**Pergunta A.3:** para o `A1 523`, podemos escrever `N` direto no fluxo, sem criar
coluna? Para o `A1 500`, usamos o tipo de risco do arquivo MERCA (`RISKTYPE`) com a
mesma tabela de correspondência? Foi o que fizemos.

---

## B. Contradições e regras incompletas

### B.1 — Comprimento dos indicadores do P3C

O SFG dá `ALPHA(7)` para `IND_DIFFAMORT`, `PLAN_ROLLOUT` e `IND_ELIGIBILITE`, mas os
valores previstos têm 1 caractere (`Y`, `N`, `1`). Para o P1/P2, o SFG dá
`ALPHA (1)` ao indicador `22.222`, e a Notice do Corporate dá 1 ao `22.222` e ao
`617` (Plan de roll-out). O formulário START define `CODE_PLAN_ROLL_OUT` como
`CHAR(1 BYTE)`.

**Pergunta B.1:** o comprimento certo dos três é 1? Hoje estão com 7, como no SFG.

### B.2 — `DT_FIN_MRTR` e `STATUT_MRTR`: em qual tabela do BTR?

| campo | documento | tabela indicada |
|---|---|---|
| `22.222` do P1 e do P2 | mapping V3 e SFG | `OPE_MORATOIRE` |
| `P1 22.22` | mapping V3 e SFG | `OPE_MORATOIRE` |
| `P2 22.22` | SFG | `OPE_MORATOIRE` |
| `P2 22.22` | mapping V3 | `OPE_OPERATION` |
| `P3C 22.22` e `P3C 22.222` | SFG | `OPE_OPERATION` |

Além disso, para o `P2 22.22` (uma data), o mapping pede o valor `N` para o EKIP. Para o
`P1 22.22`, pede vazio.

**Pergunta B.2:** é `OPE_MORATOIRE` em todos os casos? E o `P2 22.22` fica vazio para o
EKIP, como no P1?

### B.5 — Statut de recouvrement (`602`)

O mapping esclarece a regra do KSP. Restam dois pontos:

1. **EKIP:** `A890` continua na lista do estado `1` («en cours») e também na do estado
   `2` («impayé terminé»).
2. O estado `3` (EN SUSPENS) existe na tabela START, mas nenhuma regra o usa.

**Pergunta B.5:** `A890` é `1` ou `2`? Se depende da operação, qual campo decide? O
estado `3` deve ser usado?

### B.6 — Garantias M3 (`M3 1.19` e `M3 1.93`)

A regra «Mettre Y par défaut» está sob o título «Identifiant technique d'échange du
dépositaire». Entendemos que ela se refere ao indicador de presença no TIGRE
(`M3 1.93`). Para o `M3 1.19` (IDTCA), o SFG diz «à définir». O mapping do Corporate não inclui o M3.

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

Em duas das quatro tabelas, os cabeçalhos não correspondem aos dados. O formulário START
tem os mesmos cabeçalhos. Seguimos os dados e não mudamos nenhum valor.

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
| `M1 500` / `A1 500` Plan Produit Liquidité | a regra chegou, mas o mapping a chama de «provisoire» |
| `P3C 634` Indicateur Eligibilité CRR3-Art123-4 | «Pas prêt. RG à modifier» |
| `RE_PLANPRODUIT_LIQUIDITE` | «à completer par le metier»: sem valor para `SIG201`, `TRE100`, `TRE401`, `TRE504` |
| Mapeamentos FPCR 500 e 512 | «Confirmer la valeur par défaut» |
| FPCR: uma tabela ou duas (corp e retail) | pergunta em aberto; criamos **uma só**, com o campo `OBJ_MAITRE` (P1, P2 ou P3C) |

O formulário START prevê a entrada em produção em 01/05/2027, mas pede os testes para
15/01/**2026**.

**Pergunta E:** quando chegam esses dados? A data dos testes é 15/01/2027? E vocês
validam uma única tabela FPCR?

---

## F. Arquivo modelo da MERCA

O SFG diz «Ci-joint un fichier template de MERCA», mas no `.docx` que recebemos só há
imagens. As colunas já são conhecidas (AY a BD); o arquivo serve para testar a carga.

**Pergunta F:** podem nos enviar o arquivo?

---

## G. Correções de redação (não bloqueiam)

| onde | está escrito | deveria ser |
|---|---|---|
| antes da tabela `RS_DIFF_AMORTISS` | «nommée RS_PRES_RECOUVREMENT» | `RS_DIFF_AMORTISS` |
| antes da tabela `RS_STATUT_RECOUVREMENT` | «nommée RS_TYPE_RECOUVREMENT» | `RS_STATUT_RECOUVREMENT` |
| CRR ADAPTE, criação dos campos | «Création des deux champs suivants» | são oito campos |

---

## H. Formulário START: quais tabelas criar?

O formulário não traz a mesma lista do SFG:

| tabela | SFG | formulário START |
|---|---|---|
| `RS_STATUT_RECOUVREMENT`, `RS_TYPE_RECOUVREMENT` | sim | sim |
| `RS_PRES_RECOUVREMENT`, `RS_DIFF_AMORTISS` | sim | conteúdo sim, mas fora da «Synthèse» e sem descrição técnica |
| `RS_MODE_CALC_INT` | não | sim, com conteúdo |
| `RS_EXPO_FIN_DEVISE`, `RS_PLAN_ROLL_OUT` | não | estrutura sim, conteúdo não |
| `RS_PLANPRODUIT_LIQUIDITE` | não | conteúdo sim (325 linhas), sem descrição técnica |

Na aba `RS_PLANPRODUIT_LIQUIDITE`, há três pontos a corrigir:

- o código da tabela é `0990-RB-KVTYRECO-0`, que é o da `RS_TYPE_RECOUVREMENT`; o certo
  parece ser `RB 0990 Z8COPRLQ`;
- as colunas têm os nomes da `RS_TYPE_RECOUVREMENT` (`CODE_TYPE_REC`…);
- `IGRPSMARTRED` aparece duas vezes, com textos diferentes («REDESCENTE» e «REMONTEE»), o
  que impede usar o código como chave.

**Pergunta H:**

1. Devemos criar no BTR e no DDR as quatro tabelas que não estão no SFG?
2. Podem enviar o conteúdo de `RS_EXPO_FIN_DEVISE` e `RS_PLAN_ROLL_OUT`?
3. Quais são os nomes de coluna da `RS_PLANPRODUIT_LIQUIDITE`, e qual é o código certo da
   segunda linha `IGRPSMARTRED`?

---
---

# Version française

Référence : `SFG CORTEX PACT 4.5-SFG V3.0.docx`, enregistré le 21/12/2026.

Nous avons aussi pris en compte les trois fichiers reçus le 23/12 : le mapping Corporate
(`V45.01 - mapping_V3`), le mapping Adapté (`V45-mapping V2`) et le formulaire START
(`Formulaire START_CORTEX_PACT4.5_BTR_DDR.xls`).

**Points déjà résolus par ces fichiers** (la numérotation des autres questions est
inchangée) :

| question | réponse |
|---|---|
| A.2 mapping Corporate | reçu |
| B.3 date d'échéance MERCA (`A1 31`) | `MATURITYDATE`, colonne BB |
| B.4 MtM (`P1 3.52`) | à vide pour `VAR104`, sans changement pour `EQU101` |

---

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

### A.1 — Les 14 nouveaux champs P1/P2 : noms

Le mapping confirme les tables `ENG_CORP_P1` et `ENG_CORP_P2` et donne deux noms :
`IND_DIFF_AMORT` (22.222) et `CD_PROD_LIQ` (M1 500). Pour les autres, nous proposons des
noms à partir du code technique de la Notice V45.02 :

| champ | donnée | nom proposé |
|---|---|---|
| `P1 24.22.1` | Indicateur dérivé en couverture | `IND_DERIV_COUV` |
| `P1 600` / `P2 600` | Indicateur Présence de recouvrement | `IND_PRES_RECOUV` |
| `P1 601` / `P2 601` | Type de recouvrement | `CD_TYP_RECOUV` |
| `P1 602` / `P2 602` | Statut de recouvrement | `CD_STAT_RECOUV` |
| `P1 607` / `P2 607` | Indicateur de multi financement | `IND_MULTI_FIN` |
| `P1 620` / `P2 620` | Indicateur Exposition financée en devise locale | `IND_EXP_FINC` |

**Question A.1 :**

1. Validez-vous les noms proposés ?
2. Pour le 22.222, le mapping indique `IND_DIFF_AMORT` (P1/P2) et le SFG `IND_DIFFAMORT`
   (P3C). Gardons-nous les deux noms ou un seul ?
3. Pour le `M1 500`, le mapping indique « Table M1 DDR ». Nous comprenons qu'il s'agit de
   `SURETE_M1`. Est-ce correct ?
4. Pour le `P2 607`, le mapping indique la table `Eng_Corp_P1`. S'agit-il bien de
   `ENG_CORP_P2` ?

### A.3 — MERCA : `A1 523` et `A1 500`

- **`A1 523` (Indicateur tiers connu).** Le mapping V2 indique « Mettre "N" », avec
  « Inclus CALF » = NON, et ne donne pas de nom de colonne. Le SFG place ce champ parmi
  ceux à créer.
- **`A1 500` (Plan Produit Liquidité).** Le mapping V2 donne la règle (selon le type de
  risque), mais ne cite que `ENG_CORP_P1`, `ENG_CORP_P2` et `CREDIT_P3`, pas les données
  MERCA.

**Question A.3 :** pour le `A1 523`, pouvons-nous écrire `N` directement dans le flux,
sans créer de colonne ? Pour le `A1 500`, utilisons-nous le type de risque du fichier
MERCA (`RISKTYPE`) avec la même table de correspondance ? C'est ce que nous avons fait.

---

## B. Contradictions et règles incomplètes

### B.1 — Longueur des indicateurs du P3C

Le SFG indique `ALPHA(7)` pour `IND_DIFFAMORT`, `PLAN_ROLLOUT` et `IND_ELIGIBILITE`,
alors que les valeurs prévues font 1 caractère (`Y`, `N`, `1`). Pour le P1/P2, le SFG
indique `ALPHA (1)` pour l'indicateur `22.222`, et la Notice Corporate donne une
longueur de 1 pour le `22.222` et le `617` (Plan de roll-out). Le formulaire START définit
`CODE_PLAN_ROLL_OUT` en `CHAR(1 BYTE)`.

**Question B.1 :** la bonne longueur est-elle 1 pour les trois champs ? Ils sont
actuellement en 7, comme dans le SFG.

### B.2 — `DT_FIN_MRTR` et `STATUT_MRTR` : dans quelle table de BTR ?

| champ | document | table indiquée |
|---|---|---|
| `22.222` en P1 et en P2 | mapping V3 et SFG | `OPE_MORATOIRE` |
| `P1 22.22` | mapping V3 et SFG | `OPE_MORATOIRE` |
| `P2 22.22` | SFG | `OPE_MORATOIRE` |
| `P2 22.22` | mapping V3 | `OPE_OPERATION` |
| `P3C 22.22` et `P3C 22.222` | SFG | `OPE_OPERATION` |

Par ailleurs, pour le `P2 22.22` (une date), le mapping demande la valeur `N` pour EKIP.
Pour le `P1 22.22`, il demande de laisser à vide.

**Question B.2 :** est-ce `OPE_MORATOIRE` dans tous les cas ? Et le `P2 22.22` reste-t-il
à vide pour EKIP, comme en P1 ?

### B.5 — Statut de recouvrement (`602`)

Le mapping clarifie la règle KSP. Il reste deux points :

1. **EKIP :** `A890` figure toujours à la fois dans la liste du statut `1` (« en cours »)
   et dans celle du statut `2` (« impayé terminé »).
2. Le statut `3` (EN SUSPENS) existe dans la table START, mais aucune règle ne l'utilise.

**Question B.5 :** `A890` correspond-il au statut `1` ou `2` ? Si cela dépend de
l'opération, quel champ permet de trancher ? Le statut `3` doit-il être utilisé ?

### B.6 — Sûretés M3 (`M3 1.19` et `M3 1.93`)

La règle « Mettre Y par défaut » est placée sous le titre « Identifiant technique
d'échange du dépositaire ». Nous comprenons qu'elle concerne l'indicateur de présence
dans TIGRE (`M3 1.93`). Pour le `M3 1.19` (IDTCA), le SFG indique « à définir ». Le
mapping Corporate ne couvre pas le M3.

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

Dans deux des quatre tables, les en-têtes ne correspondent pas aux données. Le formulaire
START contient les mêmes en-têtes. Nous avons suivi les données et n'avons modifié aucune valeur.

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
| `M1 500` / `A1 500` Plan Produit Liquidité | la règle est arrivée, mais le mapping la qualifie de « provisoire » |
| `P3C 634` Indicateur Eligibilité CRR3-Art123-4 | « Pas prêt. RG à modifier » |
| `RE_PLANPRODUIT_LIQUIDITE` | « à completer par le metier » : pas de valeur pour `SIG201`, `TRE100`, `TRE401`, `TRE504` |
| Mappings FPCR 500 et 512 | « Confirmer la valeur par défaut » |
| FPCR : une table ou deux (corp et retail) | question ouverte ; nous en avons créé **une seule**, avec le champ `OBJ_MAITRE` (P1, P2 ou P3C) |

Le formulaire START prévoit la mise en production le 01/05/2027, mais demande les tests
pour le 15/01/**2026**.

**Question E :** quand ces données seront-elles disponibles ? La date des tests est-elle
le 15/01/2027 ? Et validez-vous une table FPCR unique ?

---

## F. Fichier template MERCA

Le SFG indique « Ci-joint un fichier template de MERCA », mais le `.docx` que nous
avons reçu ne contient que des images. Les colonnes sont désormais connues (AY à BD) ;
le fichier nous servirait à tester le chargement.

**Question F :** pouvez-vous nous envoyer ce fichier ?

---

## G. Corrections de rédaction (non bloquantes)

| où | texte actuel | à corriger en |
|---|---|---|
| avant la table `RS_DIFF_AMORTISS` | « nommée RS_PRES_RECOUVREMENT » | `RS_DIFF_AMORTISS` |
| avant la table `RS_STATUT_RECOUVREMENT` | « nommée RS_TYPE_RECOUVREMENT » | `RS_STATUT_RECOUVREMENT` |
| CRR ADAPTE, création des champs | « Création des deux champs suivants » | il y a huit champs |

---

## H. Formulaire START : quelles tables créer ?

Le formulaire ne contient pas la même liste que le SFG :

| table | SFG | formulaire START |
|---|---|---|
| `RS_STATUT_RECOUVREMENT`, `RS_TYPE_RECOUVREMENT` | oui | oui |
| `RS_PRES_RECOUVREMENT`, `RS_DIFF_AMORTISS` | oui | contenu présent, mais absentes de la « Synthèse » et sans description technique |
| `RS_MODE_CALC_INT` | non | oui, avec contenu |
| `RS_EXPO_FIN_DEVISE`, `RS_PLAN_ROLL_OUT` | non | structure présente, contenu absent |
| `RS_PLANPRODUIT_LIQUIDITE` | non | contenu présent (325 lignes), sans description technique |

Dans l'onglet `RS_PLANPRODUIT_LIQUIDITE`, trois points sont à corriger :

- le code de la table est `0990-RB-KVTYRECO-0`, celui de `RS_TYPE_RECOUVREMENT` ; le bon
  code semble être `RB 0990 Z8COPRLQ` ;
- les colonnes portent les noms de `RS_TYPE_RECOUVREMENT` (`CODE_TYPE_REC`…) ;
- `IGRPSMARTRED` apparaît deux fois, avec des libellés différents (« REDESCENTE » et
  « REMONTEE »), ce qui empêche d'utiliser le code comme clé.

**Question H :**

1. Faut-il créer dans BTR et DDR les quatre tables qui ne figurent pas dans le SFG ?
2. Pouvez-vous nous envoyer le contenu de `RS_EXPO_FIN_DEVISE` et `RS_PLAN_ROLL_OUT` ?
3. Quels sont les noms de colonnes de `RS_PLANPRODUIT_LIQUIDITE`, et quel est le bon code
   pour la seconde ligne `IGRPSMARTRED` ?
