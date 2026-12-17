# Projeto «CORTEX PACT 4.5» — Especificações Funcionais Gerais

> **Tradução de trabalho.** Este ficheiro é a tradução para português do Brasil
> de [`chamados/SFG CORTEX PACT 4.5-SFG V3.0.docx`](../chamados/SFG%20CORTEX%20PACT%204.5-SFG%20V3.0.docx),
> versão **V1.0 de 13.12.2026**. O documento oficial é o `.docx` em francês; em
> caso de divergência, vale o original.
>
> Nomes de tabelas, colunas, códigos de campo da notice (`P1 21.65`, `FPCR 500`),
> caminhos de rede e siglas ficaram **no original**, de propósito: são os nomes
> que aparecem no código e nos ecrãs.
>
> Siglas: **MOE** = maîtrise d'œuvre (a equipa técnica, nós) · **MOA/métier** = o
> negócio · **PO** = product owner · **ZP** = zone de production · **MEP** = mise
> en production (entrada em produção) · **RG** = règle de gestion (regra de
> negócio) · **SFG** = especificação funcional geral · **PMP** = plano de gestão
> do projeto.

---

## Estado do documento

| Estado | Significado | Explicação |
|---|---|---|
| TMP | TeMPoraire | Documento em redação ou alteração, não aplicável tal como está. |
| RDY | ReaDY | Documento acabado, mas à espera de validação. |
| VAL | VALidé | Documento validado e considerado documento de referência para divulgar. |

> **AVISO:** se este documento estiver num índice superior aos divulgados antes,
> anula-os e substitui-os.

## Ficha de acompanhamento

### Histórico de versões

| Versão | Data | Redator | Alteração |
|---|---|---|---|
| V0.01 | 30.06.2026 | Yacine AIT MADI / Marsila MESI | Criação |
| V0.02 | 08.07.2026 | Yacine AIT MADI / Marsila Mesi | Validação pelo PO do lote 1 da SFG técnica |
| V0.03 | 10.07.2026 | Yacine AIT MADI / Marsila Mesi | Validação pelo PO da SFG técnica |
| V0.04 | 10.07.2026 | Yacine AIT MADI / Marsila Mesi | Observações da MOE levadas em conta |
| V0.05 | 22.07.2026 | Yacine AIT MADI / Marsila Mesi | Perguntas da MOE levadas em conta. Ver os Jiras SIRL-1222, 1223, 1224 |
| V0.06 | 23.07.2026 | Yacine AIT MADI / Marsila Mesi | Acrescento das especificações funcionais sobre o fluxo FPCR |
| V1.0 | 13.12.2026 | Yacine AIT MADI / Marsila Mesi | Alterações a azul |

### Lista de distribuição

| Empresa / Serviço | Nome | Estatuto |
|---|---|---|
| DCCR | Laurent BLANCHARD | Validador |
| DSID / SI Risques | GOUTON Mirlande | Informado |
| DSID / SI Risques | Pascale SOULIE | Informado |

### Vistos e aprovações

Em branco no original.

---

## 1. Apresentação do documento

### 1.1. Objetivo

Este documento responde a exigências:

- **estratégicas e organizacionais**, conforme a organização geral da Empresa;
- **funcionais**, formuladas pelos utilizadores.

É a referência das conceções e desenvolvimentos futuros: o que há a fazer, e em
que enquadramento.

---

## 2. Lembretes do PMP

### 2.1. Contexto e objetivos

#### 2.1.1. Contexto

O projeto inscreve-se no **Schéma Directeur Consolidation Réglementaire CASA**,
um programa que visa fazer evoluir os sistemas de produção regulamentares do
Grupo.

Nesse âmbito, o projeto CORTEX concentra-se nas alterações de dados, ou nos dados
novos, pedidos para os usos **Liquidez** e **Resolução (MREL)**, nas necessidades
**ALM** representadas pelo PALMA, nas necessidades de **SRB Valuation**, e nas
necessidades ligadas aos reportings de **Risco** (cálculos prudenciais — Basileia IV,
Anacrédit, BASE LGD, CORFOU, FEL).

> **A partir desta versão 4.5, os fluxos até agora chamados «CRRV4» passam a
> chamar-se «PACT».**

#### 2.1.2. Objetivos

O projeto cobre o enriquecimento dos fluxos existentes em todo o perímetro de
consolidação prudencial, bem como os fluxos novos para as necessidades da Finança
(reportings de Liquidez e ALM).

### 2.2. Perímetro e limites

#### 2.2.1. Perímetro

O perímetro funcional desta evolução diz respeito aos dados das atividades
**Factoring** e **Leasing**. As regras e os tratamentos descritos neste documento
aplicam-se **unicamente ao perímetro Leasing**.

#### 2.2.2. Limites

Limita-se aos dados que estão no perímetro CAL&F — ou seja, certas informações
pedidas pela CASA não dizem respeito à atividade da CAL&F e, por isso, ficam
fora do âmbito.

CALF Leasing and Factoring: diz respeito a todos os países do perímetro.

### 2.3. Exigências a cobrir e solução adotada

#### 2.3.1. Exigências a cobrir

| Id | Título da exigência | Tipo de exigência |
|---|---|---|
| E01 | Estudo e consideração das alterações nos dados existentes | Estudar e realizar as alterações necessárias nos dados existentes em caso de mudança da regra de negócio, e **apenas se o dado for alimentado** |
| E02 | Enriquecimento do fluxo CRRv4 e C3RD | Enriquecimento com os dados novos |
| E03 | Fluxo FPCrédit | Criação e historização no SI Risco de **2 tabelas suplementares** (FPCredit e SOCO) para as necessidades dos reportings de liquidez. Os «dados completados pela finança» não devem ser levados em conta na construção dos fluxos, porque serão tratados pela Finança. |
| E04 | Características técnicas | Respeitar as exigências técnicas do fluxo PACT v4.5 |
| E05 | Declaração em divisas | — |
| E06 | Armazenamento dos dados duplicados antes da exportação do P1 | — |
| E07 | BTX | Considerar os dados novos no BTX |
| E08 | DATUM | Considerar os dados novos no DATUM |
| E09 | Historização | Historizar os dados no SI Risco |
| E10 | Ambiente | Guardar os ambientes Leasing e Factoring de recette na data de arrêté de **31/março/2026**, para todos os trabalhos de desenvolvimento, recette e homologação |

---

## Lista de funcionalidades

### E01 — Estudo e consideração das alterações nos dados existentes

As alterações necessárias nos dados existentes, em caso de mudança da regra de
negócio e apenas se o dado for alimentado, **serão fornecidas numa 2.ª versão
deste documento**. Será detalhado para cada fluxo / objeto de coleta.

### E02 — Enriquecimento do fluxo CRRv4 e C3RD

Os dados novos a alimentar para cada fluxo / objeto de coleta **serão fornecidos
numa 2.ª versão deste documento**.

#### Enriquecimento do fluxo C3RD ligado aos objetos de negócio seguretas M3 e P3

##### Seguretas M3

A única criação de dado ligada às seguretas M3 está explicada no ficheiro
«Notice M3 Sûretés-Mitigants_V05.01_PACT-mapping», depositado em:

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\1. Leasing\Fichiers de travail
```

**Criação dos campos.** Criar o campo seguinte na tabela `SURETE_M3` do DDR:

| COLUMN_NAME | DATA_TYPE | NULLABLE | COMENTÁRIO |
|---|---|---|---|
| `idTechEchTiers` | ALPHA (20) | Yes | Identificador técnico de troca do depositário |

**Alteração do cabeçalho do fluxo:**

| COLUMN_NAME | COMENTÁRIO |
|---|---|
| Versão técnica do ficheiro | M3 12.7 — alimentar com `"05"` |

**Alimentação dos campos:**

| COLUMN_NAME | Tabela fonte | Regra de negócio / mapeamento |
|---|---|---|
| `idTechEchTiers` | `tie_tiers_C2` / `C3` | Pegar no campo `ID_TIERS_CALC` da tabela `tie_tiers_C2` / `C3` correspondente |

**Historizar os campos no HCRR.**

*Identificador técnico de troca do depositário (empréstimo).* Este campo será
alimentado com o `ID_TIERS_CALC` da tabela `TIE_TIERS_C2` / `C3`. Para
identificar o tiers (`ID_TIERS`) ligado a cada contrato, é preciso fazer uma
junção com a tabela `BTR_OPERATION`, e depois com a `TIE_TIERS_C2` / `C3`, para
identificar o `ID_TIERS_CALC` de cada linha na tabela `ID_ENGAGEMENT`.

#### Enriquecimento do fluxo CRRV4

As regras de negócio dos dados a alterar e a criar estão no ficheiro de
mapeamento `Notice PACTV4.5_Grande Clientèle_Corporate_V45.01 – mapping.xlsx`,
depositado em:

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\1. Leasing\SFG
```

#### Enriquecimento do fluxo P3C — Notice P3

**Alteração do cabeçalho do fluxo:**

| COLUMN_NAME | COMENTÁRIO |
|---|---|
| Versão do bloco de dados | Alimentar com `"07"` |

**Alteração dos campos:**

| COLUMN_NAME | DATA_TYPE | COMENTÁRIO |
|---|---|---|
| `P3C 22.22` | DATE | Data de fim do diferimento de amortização |
| `P3C 21.65` | ALPHA | Mudança de comprimento: passa de 5 para 50 caracteres |

*Data de fim do diferimento de amortização.* **Nota:** o dado é obrigatório se o
indicador de diferimento de amortização `[P3C 22.222]` = `'Y'`.

> **RG:** se `[P3C 22.222]` «Indicador de diferimento de amortização» = `Y`,
> então ir buscar o dado «Data de fim da moratória» (`DT_FIN_MRTR`) na tabela
> `OPE_OPERATION` do BTR; senão, nulo.

**Criação dos campos:**

| Dado | DATA_TYPE | COMENTÁRIO |
|---|---|---|
| `IND_DIFFAMORT` | ALPHA(7) | P3C 22.222 — Indicador de diferimento de amortização |
| `PLAN_ROLLOUT` | ALPHA(7) | P3C 617 — Plano de roll-out |
| `IND_ELIGIBILITE` | ALPHA(7) | P3C 634 — Indicador de elegibilidade CRR3-Art123-4 |

*Indicador de diferimento de amortização.* Se o estado da moratória
(`STATUT_MRTR`) na tabela `OPE_OPERATION` estiver em `01`, `02` ou `03`, então
`Y`; senão, `N`.

*Plano de roll-out.* **RG:** pôr `1` por omissão.

*Indicador de elegibilidade CRR3-Art123-4.* RG a implementar:

```sql
select a.ID_TIERS, sum (b.MNT_EXPO_POTENT_HT) as EXPO_GLOBAL
from BTR_TIERS a, BTR_OPERATION b
where a.ID_TIERS = b.ID_TIERS
and a.dt_arrete = b.dt_arrete
and a.CD_TYPE_SGMT ='RETA'
and  b.CD_STATUT_OPE <> 'CDE'
group by a.ID_TIERS ;
```

Se este montante for superior a **1 000 000** (um milhão), então `'Y'`; senão, `'N'`.

#### Enriquecimento do fluxo C2

As regras de negócio dos dados a alterar e a criar estão no ficheiro de
mapeamento correspondente à notice. Nesse ficheiro encontram-se também todas as
informações ligadas a cada dado ao nível das RG e dos controlos CASA, bem como
os controlos de presença.

`Notice C2 Pro TPE-Pro VSE_V06.00_PACT-mapping_V2.xlsx`, depositado em:

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\1. Leasing\SFG
```

**Alteração de dados:** versão do bloco de dados — alimentar com `"06"`.

**Criação dos campos.** Criar os dois campos seguintes:

| COLUMN_NAME | DATA_TYPE | COMENTÁRIO |
|---|---|---|
| `dtChgtIndPresArr` | DATE | C2 14.1.1 — Data de mudança de estado do indicador de presença de evento de incumprimento *Arrieres* (atrasos) |
| `dtChgtIndUTP` | DATE | C2 14.2.1 — Data de mudança de estado do indicador de presença *Unlikely to pay* (UTP) |

Nas tabelas:

- `DDR_ENVOI_TIERS` do SASDDR
- `BTR_TIERS`
- `TIE_TIERS_C2`

**Nota funcional:** data em que ocorreu o evento que levou à alteração do
indicador «Top presença de evento de incumprimento Atrasos». O dado é
obrigatório se o indicador de presença de evento de incumprimento `[C2 14.1]`
estiver preenchido.

*Data de mudança de estado do indicador de presença de evento de incumprimento
(atrasos).* As condições para identificar um atraso num tiers (`id_tiers_calc`)
no BTR, tabela `OPS$BRSQC.tie_his_evt_defaut`, são:

- `TYPE_EVT = ARRIERES`
- `CD_STATUT_EVT = ACTIF`
- pegar no **mínimo** do campo `DT_DEB_EVT` por `ID_TIERS_CALC`

e alimentar no DDR (tabela `DDR_ENVOI_TIERS` do SASDDR) e na tabela `BTR_TIERS`
do DDR. Criar um campo novo na `ddr_envoi_tiers` do SASDDR, outro na
`btr_tiers`, e outro na `TIE_TIERS_C2` — para alimentar no perímetro tiers
retail C2 do C3RD (tabela `TIE_TIERS_C2`).

*Data de mudança de estado do indicador de presença Unlikely to pay (UTP).* As
mesmas condições, mas com:

- `TYPE_EVT <> ARRIERES`
- `CD_STATUT_EVT = ACTIF`
- mínimo de `DT_DEB_EVT` por `ID_TIERS_CALC`

e a mesma alimentação nas três tabelas.

#### Enriquecimento do fluxo CRR ADAPTE

O CRR ADAPTE será enriquecido com dados novos, definidos no ficheiro de
mapeamento `Notice PACTV4.5_Adapté_Adapted_V45.00 -mapping.xlsx`, depositado em:

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\1. Leasing\SFG
```

Estes dados são recebidos no ficheiro enviado mensalmente pela MERCA e serão
incluídos nesse ficheiro. **Nas tabelas do DDR onde se guardam os dados MERCA,
têm de ser criadas colunas novas** para integrar estes dados. Depois, estes
dados têm de ser integrados no CRRV4 DEGRADE e enviados à CASA no mesmo
dispositivo de hoje.

> **Pergunta da MOE:** nos outros fluxos fora da MERCA, os dados devem ser
> devolvidos vazios? A esclarecer com o negócio.
>
> **Resposta do negócio:** só a MERCA é que envia este nível de detalhe. Estes
> dados **não** serão alimentados para as outras fontes.

**Historização HCRR.** Todos os dados novos criados são para historizar no HCRR.

---

### E03 — Fluxo Pivot Crédito (FPCR)

#### E03-01 — Construção técnica do fluxo

O **FPCR** (Flux Pivot Crédit) é um fluxo novo de enriquecimento dos fluxos
mestres PACT (P1 / P2 / P3C), destinado a transportar atributos complementares
relativos às operações de crédito.

Este fluxo novo é para criar no SI Risco Leasing, mais precisamente **entre o DDR
e a CASA**. A transferência será por CFT; os identificadores (IDF) têm de ser
comunicados pela CASA para parametrizar o envio. O chefe de projeto da CAGIP já
foi designado e temos uma estimativa da intervenção da CAGIP na abertura deste
fluxo novo e também na MEP.

- A frequência do fluxo é **mensal**.
- A geração será feita para o perímetro **NAT02**, e uma 2.ª geração para incluir
  o perímetro **fora de NAT02**.
- O envio será feito **depois do envio do C3RD** (data e hora esperadas pela CASA
  a confirmar).

Por ser um fluxo de enriquecimento dos fluxos mestres PACT (P1/P2/P3C), teremos
**6 ficheiros FPCR** a gerar e a enviar à CASA:

| Ficheiro | Perímetro |
|---|---|
| FPCR CORP P1 P2 | Compromissos de balanço e extrapatrimoniais corporate, reunindo todas as entidades. Mantemos a mesma lógica dos CRR CORPORATE. |
| FPCR P3C 370 | Compromissos RETAIL detalhados da entidade `LIXXBAIL` |
| FPCR P3C 472 | Compromissos RETAIL detalhados da entidade `FINAMUR` |
| FPCR P3C 357 | Compromissos RETAIL detalhados da entidade `CAL ESPAGNE` |
| FPCR P3C 399 | Compromissos RETAIL detalhados da entidade `UNIFERGIE` |
| FPCR P3C 936 | Compromissos RETAIL detalhados da entidade `AUXIFIP` |

> Na base DDR, é necessária a criação de tabelas para o perímetro CORP e para o
> perímetro retail, para gerar os ficheiros acima? **Esta necessidade e o número
> de tabelas a criar fica por decidir e por confirmar com a MOE. 1 para retail e
> 1 para corp?**

A estrutura do ficheiro à saída do DDR para a CASA está descrita no ficheiro
Excel depositado em:

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\1. Leasing\SFG
```

Tamanho das posições e número de separadores `;` do ficheiro FPCR novo:

| Nome do fluxo | Cabeçalho: filler | Cabeçalho: nº de `;` | Detalhe: filler | Detalhe: nº de `;` | Rodapé: filler | Rodapé: nº de `;` |
|---|---|---|---|---|---|---|
| FPCR (Créditos) | 2050 | 14 | 2050 | 148 | 2050 | 2 |

#### E03-02 — Dados funcionais a incluir no fluxo

No âmbito do fluxo FPCR, trata-se de dados novos a enviar à CASA, que não são
enviados nos fluxos existentes.

Como o CRR e o C3RD, o FPCR é um ficheiro em formato de texto (`.txt`) e o
formato é comprimido GZIP (`.gz`) para o envio ao Crédit Agricole SA. **O
comprimento dos registos é fixo.**

Para uma dada data de arrêté, um lote é constituído por todos os registos
assinados pelo mesmo par («Entidade Portadora de Riscos» — «Aplicação Fonte»).
Cada registo corresponde a um domínio do FPCR.

Um registo tem **4 partes distintas**:

1. um cabeçalho genérico, comum a todos os registos;
2. um corpo de registo, ele próprio dividido em:
   - uma chave de referência, que permite ordenar logicamente os objetos
     remontados,
   - o corpo dos dados propriamente dito;
3. um rodapé genérico, comum a todos os registos;
4. uma zona livre no fim do registo, de comprimento variável.

Para tornar o fluxo FPCR compatível com a Zona de Transporte, é necessário
acrescentar um registo de início de ficheiro (cabeçalho de ficheiro) e um registo
de fim de ficheiro (rodapé de ficheiro), que permitem verificar certos dados
obrigatórios para a identificação do ficheiro e da entidade emissora:

- identificador do ficheiro (nome do fluxo)
- versão do FPCR
- data e hora de produção do ficheiro
- entidade emissora
- data de arrêté
- número total de linhas do ficheiro

A passagem pela Zona de Transporte faz-se de forma idêntica à dos fluxos
existentes CRRV4 e C3RD. A configuração será feita pelo chefe de projeto da
CAGIP.

As notices com as especificações técnicas dos novos fluxos FPCR estão em:

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\02-Etudier\DOC CASA
```

O mapeamento dos dados leasing a integrar no FPCR está em:

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\1. Leasing\SFG
```

**Historização HCRR.** Todas as tabelas e dados novos criados são para historizar
no HCRR.

**Perímetro do fluxo.** Todos os compromissos do P1, P2 e P3 que tenham
`a_extraire = 'O'`.

#### Criação dos campos (empréstimo)

| COLUMN_NAME | DATA_TYPE | COMENTÁRIO |
|---|---|---|
| `DATE_ARRETE` | DATE | Data de arrêté |
| `idEng` | ALPHA(40) | FPCR 1.7 — Identificador técnico de troca do compromisso |
| `FPCR_74` | NUM(11) | FPCR 74 — Taxa do índice que serviu para calcular a taxa do período em curso |
| `cdModeCalc` | ALPHA(1) | FPCR 87 — Modo de cálculo dos juros |
| `dtProcPay` | DATE(8) | FPCR 92 — Próxima data de pagamento / capitalização dos juros |
| `cdRompu` | ALPHA(1) | FPCR 98 — Tipo de *rompu* |
| `ObjMaitre` | ALPHA(4) | FPCR 300 — Objeto de coleta mestre |
| `CleAppareil2` | ALPHA(40) | FPCR 302 — Chave de emparelhamento |
| `cdProdLiq` | ALPHA(12) | FPCR 500 — Plano Produto Liquidez |
| `cdSegCli` | ALPHA(3) | FPCR 512 — Segmento de Clientela no sentido da liquidez |
| `CdEligPALMA` | ALPHA(1) | FPCR 215 — Indicador de elegibilidade à ferramenta PALMA via a ZP |

#### Alimentação dos campos

| COLUMN_NAME | RG |
|---|---|
| `DATE_ARRETE` | Data de arrêté mensal no formato `AAAAMMJJ` |
| `idEng` | `ID_ENGAGEMENT` |
| `vlIndexEnCour` | Ver as RG-P1 / RG-P2 / RG-P3 abaixo |
| `cdModeCalc` | Pôr o valor `«2»` por omissão. **Não há tabela start a criar** |
| `dtProcPay` | Fim do mês seguinte ao arrêté. Exemplo: se se trata o arrêté de 30/09, deve indicar-se 31/10 |
| `cdRompu` | Pôr o valor `"X"` por omissão. **Não há tabela START a criar** |
| `ObjMaitre` | Pôr `P1`, `P2` ou `P3C` |
| `CleAppareil2` | Corresponde a: para o P1, `BTR - [0.3 (P1)]`; para o P2, `BTR - [0.3 (P2)]`; para o P3 será nulo |
| `cdProdLiq` | Cf. SFG Word |
| `cdSegCli` | Cf. SFG Word |
| `CdEligPALMA` | Pôr `"N"` |

> **Nota da tradução:** o campo chamado `FPCR_74` na tabela de criação aparece
> como `vlIndexEnCour` na tabela de alimentação. É o mesmo campo, com dois nomes.

#### Taxa do índice que serviu para calcular a taxa do período em curso (empréstimo)

Taxa do índice de referência que serviu para calcular a taxa do período em curso,
num empréstimo a taxa indexada. O dado é obrigatório se o tipo de taxa
`[P1 22.14 / P3C 8.11]` = `'V'` ou `'R'`.

**RG-P1.** Para um dado compromisso (`ID_ENGAGEMENT`), na tabela `ENG_CORP_P1`,
quando o valor do campo `TYPE_TAUX` é `'V'` (taxa variável), o dado novo no FPCR
deve ser alimentado a partir do campo `TAUX_INT_EFF_ORI`.

- Tabela fonte: `ENG_CORP_P1`
- Condição: `TYPE_TAUX = 'V'`
- Campo fonte: `TAUX_INT_EFF_ORI`

> **Pergunta da MOE:** pegamos nos P1 1.11?
> **Resposta:** `ID_ENGAGEMENT` — pegamos só no ID do compromisso.
> **FPCR 1.7 = P1 1.11?** **Resposta: SIM.**

**RG-P2.** Para um dado compromisso (`ID_ENGAGEMENT`), na tabela `ENG_CORP_P2`,
quando o valor do campo `TYP_TAUX` é `'V'` (taxa variável), o dado novo no FPCR
deve ser alimentado a partir do campo `TAUX_INT_EFF_ORG`.

- Tabela fonte: `ENG_CORP_P2`
- Condição: `TYPE_TAUX = 'V'`
- Campo fonte: `TAUX_INT_EFF_ORG`

**RG-P3.** Para um dado compromisso (`ID_ENGAGEMENT`), na tabela `ENG_CORP_P3`,
quando o valor do campo `CD_TYPE_TAUX` é `'V'` (taxa variável) ou `'R'` (taxa
revisável), o dado novo no FPCR deve ser alimentado a partir do campo
`TX_CLI_OCTROI`.

- Tabela fonte: `CREDIT_P3`
- Condição: `CD_TYPE_TAUX = ('V', 'R')`
- Campo fonte: `TX_CLI_OCTROI`

#### Modo de cálculo dos juros (empréstimo)

O dado é obrigatório. Indica se os juros são calculados / pagos antes ou depois
do período de juros. **RG:** pôr o valor `'2'` por omissão.

#### Objeto de coleta mestre (empréstimo)

Objeto de coleta mestre a que se ligam os dados indicados no fluxo. Pôr `P1`,
`P2` ou `P3C`, conforme a origem do `ID_ENGAGEMENT`.

#### Chave de emparelhamento (empréstimo)

O dado é obrigatório se o objeto de coleta mestre `[FPCR 300]` for `'P1'` ou
`'P2'`. Corresponde a:

- **P1:** `BTR - [0.3 (P1)]` — corresponde a `C_BTR` no P1
- **P2:** `BTR - [0.3 (P2)]` — corresponde a `C_BTR` no P2
- **P3C:** deixar vazio, porque o campo chave de emparelhamento não é pedido
  para o emparelhamento com as notices P3C e P3S: o dado «aplicação fonte» só
  existe para os objetos de coleta P1 e P2.

#### Plano Produto Liquidez (mapeamento a completar pelo negócio)

Para cada tipo de risco identificado abaixo, o valor a alimentar neste dado novo
do FPCR será o valor correspondente na tabela de mapeamento.

```sql
Select ID_ENGAGEMENT, cd_type_risque from ENG_CORP_P1;
Select ID_ENGAGEMENT, cd_type_risque from ENG_CORP_P2;
Select ID_ENGAGEMENT, cd_type_risque from CREDIT_P3
```

Mapeamento (a completar):

| TIPO DE RISCO | valor a devolver no dado novo |
|---|---|
| SIG201 | *(por preencher)* |
| TRE100 | *(por preencher)* |
| TRE204 | `IGRPCDCGREEN` |
| TRE302 | `LOANESCOMPTE` |
| TRE303 | `LOANESCOMPTE` |
| TRE401 | *(por preencher)* |
| TRE409 | `IGRPCDCGREEN` |
| TRE501 | `LOANBAILMOBL` |
| TRE502 | `LOANBAILIMMO` |
| TRE504 | *(por preencher)* |
| VAR104 | `DERIRATESWAP` |
| EQU101 | `OTHAPARTICIP` |

**É preciso criar uma tabela de referência no DDR** para ir buscar estes dados de
mapeamento. Nome da tabela nova: **`RE_PLANPRODUIT_LIQUIDITE`**. Os dados estão
no separador «table référence RE_PLANPRODUIT_LIQUIDITE» do ficheiro de
mapeamento FPCR.

> A acrescentar: é preciso prever alterações — como alterar a tabela um dia.
> Confirmar o valor por omissão.

#### FPCR 512 — Segmento de Clientela no sentido da liquidez (mapeamento a completar)

Para a RG deste dado, é preciso basear-se no mapeamento do separador «Segment de
Clientèle» do ficheiro de mapeamento FPCR. **É preciso criar uma tabela de
parametrização chamada `RE_SEGMENT_CLI_LIQUIDITE`** para fazer o mapeamento.

**RG:** para cada categoria de contraparte do tiers definida na tabela abaixo,
este campo será preenchido com o valor correspondente na coluna «Valor de
Segmento de clientela».

**RG — identificar os `ID_TIERS` por contrato na tabela `BTR_OPERATION`:**
identificar a categoria de contraparte no campo `CD_CATEG_CONTREPARTIE` da tabela
`BTR_TIERS` do DDR. Fazer o mapeamento e enviar o valor correspondente no campo
novo.

```sql
Select ID_TIERS, cd_categ_contrepartie from BTR_TIERS;
```

| CD_CATEG_CONTREPARTIE | LIB_CATEG_CONTREPARTIE | `cdSegCli` |
|---|---|---|
| ACG11 | ADMINISTRATIONS D'ETAT | CLI |
| ACG12 | AUTRES ADMIN PUBL CENTR ET ASSIMILEES | CLI |
| ACG20 | ADMIN PUBL D'ETATS FEDEREES ET ASSIMIL | CLI |
| ACG31 | COLL TERRITORIALES COMPETENCE GENERALE | CLI |
| ACG32 | AUTRES ADMIN PUBL LOCALES ET ASSIMILEES | CLI |
| ACG42 | ORGANISMES REGION/LOC DE SECURITE SOCIAL | CLI |
| BCG10 | BANQUES CENTRALES | CLI |
| BCG23 | SOC ET INSTITUTIONS FIN ASSIMIL BANQUE | CLI |
| BCG24 | BANQUES - ETABLISSEMENTS DE CREDIT | CLI |
| BCG25 | BANQUES D'INVESTISSEMENTS | CLI |
| BCG26 | SOC LEASING IMMOBILIER STATUT BANQUE | CLI |
| BCG27 | SOC LEASING NON IMMOBILIER STATUT BANQUE | CLI |
| ECG11 | GRANDES ENTREPRISES PRIVEE | CLI |
| ECG12 | PME-PMI | CLI |
| ECG13 | VEHICULE A BUT SPECIFIQUE (SPV) | CLI |
| ECG21 | ENTREPRISES PUBLIQUES | CLI |
| ECG31 | GRANDES SOCIETES COOPERATIVES | CLI |
| ECG32 | MOYENNES/PETITES SOCIETES COOPERATIVES | CLI |
| ECG41 | GRANDES ASSOCIATIONS ET ADMIN PRIVEES | CLI |
| ECG42 | MOYENNES/PETITES ASSOC ET ADMIN PRIVEES | CLI |
| FCG12 | BROKERS-DEALERS | MAR |
| FCG23 | AUTRES SOCIETES FINANCIERES NON BANQUE | MAR |
| FCG31 | SOC LEASING IMMOBILIER NON BANQUE | MAR |
| ICG21 | ASSURANCES NON VIE | MAR |
| ICG22 | ASSURANCES VIE | MAR |
| ICG23 | ASSURANCES MIXTES ET AUTRES | CLI |
| MCG11 | SOCIETES DE GESTION | CLI |
| MCG12 | SOCIETES DE GESTION ALTERNATIVES | CLI |
| MCG21 | FONDS DE PENSION | CLI |
| MCG22 | CAISSES DE RETRAITE FRANÇAISES | CLI |
| MCG31 | FONDS STANDARDS | CLI |
| MCG43 | FONDS DE CTA'S | CLI |
| PCG10 | ENTREPRENEURS INDIVIDUELS, TPE | CLI |

> A acrescentar: é preciso prever alterações. Validação do mapeamento. Confirmar
> o valor por omissão.

---

### E04-01 — Características técnicas

#### E04-01-01 — Separadores e fillers

**Separadores no PACT Corporate e no PACT Adapté (CRR CORP e CRR ADAPTE).** A
maior parte dos fluxos em uso na ZP é hoje editada em formato variável com
separadores. Só os fluxos PACT Corporate e PACT Adapté continuavam em formato
fixo e sem separadores. Para permitir o envio dos dados destes dois fluxos em
formato variável, **a introdução de separadores `«;»` entre cada campo é
obrigatória**. É preciso prever, nos trabalhos PACT Corporate e PACT Adapté v4.5,
o acrescento de separadores `«;»` entre cada campo.

**Alimentação dos fillers.**

- *Fluxos em formato variável:* os campos «Filler» das linhas de detalhe, no fim
  do registo, **não devem ser alimentados**. Haverá portanto, no fim do registo,
  um separador `«;»` depois do campo que precede o «Filler», e a seguir o retorno
  de carro que marca o fim do registo.
- *Fluxos em formato fixo:* os campos «Filler» no fim do registo devem ser
  alimentados com brancos e **não** devem ser seguidos do separador `«;»` (o
  retorno de carro marca o fim do registo). Em comprimento fixo, o filler tem
  obrigatoriamente de ter o comprimento definido na notice. O comprimento total
  de uma linha de cabeçalho, de um registo de detalhe e de um rodapé tem de ser o
  mesmo.

> **Ponto de atenção:** verificar se há moradas, razões sociais e outros dados
> que contenham ponto e vírgula.

Para os fillers situados **no interior** das linhas, é preciso acrescentar um
separador.

Tamanho dos fillers e número de `;` por fluxo:

| Fluxo | Cab.: filler | Cab.: `;` | Detalhe: filler | Detalhe: `;` | Rodapé: filler | Rodapé: `;` |
|---|---|---|---|---|---|---|
| PACT Corporate | 8000 | 14 | — | — | 8000 | 2 |
| P1 | — | — | 8000 | 661 | — | — |
| P2 | — | — | 8000 | 397 | — | — |
| F1 | — | — | 8000 | 72 | — | — |
| F2 | — | — | 8000 | 45 | — | — |
| M1 | — | — | 8000 | 157 | — | — |
| P9 | — | — | 8000 | 38 | — | — |
| P3C | 4500 | 14 | 4500 | 329 | 4500 | 2 |
| M3 | 2000 | 14 | 2000 | 91 | 2000 | 2 |
| P7 | 2000 | 14 | 2000 | 23 | 2000 | 2 |
| M3P3 | 135 | 14 | 135 | 3 | 135 | 2 |
| C2 | 2000 | 14 | 2000 | 82 | 2000 | 2 |
| C3 | 1000 | 14 | 1000 | 43 | 1000 | 2 |
| PACT Adapté | 2000 | 14 | 2000 | 90 | 2000 | 2 |
| FPCR (Créditos) | 2050 | 14 | 2050 | 148 | 2050 | 2 |

#### E04-01-03 — Alterações nas notices CRR CORP e P3

Mudança de comprimento, de 5 para 50 caracteres, em **P1 21.65** e **P3C 21.65**.

```
G:\Projets\PP2026\26-DFIN-175P - Risques PACT 4.5\03-Concevoir\Fichiers de travail
```

### E05-01 — Declaração em divisas

**Sem impacto.**

### E06 — Armazenamento dos dados duplicados antes da exportação do P1

#### E06-01-01 — Regras de negócio do spool do P1

Para memória, a fonte dos objetos de negócio «compromisso P1» é a tabela
`ENG_CORP_P1` do DDR, e o spool de extração destes dados tem também regras de
negócio. O objetivo desta regra de criação de uma **tabela P1bis** é carregar as
regras de negócio que hoje estão no spool, e que o spool aplica extraindo dados
diretamente das tabelas.

Criação de uma tabela **P1bis** com os dados de extração do spool do P1 (com as
regras de negócio), e alteração do spool do P1 para que ele extraia a partir da
tabela P1bis nova.

Para o corporate, as regras de extração estão descritas no código do DDR
`030_spool_Extract_CRRCORP.sql`.

A tabela **P1 Bis** deve ser alimentada **num primeiro momento na M2 BTR, com o
perímetro NAT 02**, e depois a tabela deve ser enchida **uma segunda vez, depois
da receção dos dados contabilísticos**, para incluir o perímetro **fora de NAT 02**.

**Esta tabela deve historizar no HCRR antes de ser esvaziada.**

É preferível ter estes tipos de colunas num formato que permita executar queries
SQL sobre a tabela p1Bis.

O spool P1 será tratado com prioridade. Fazer uma estimativa das alterações nos
outros spools existentes, com vista a incluí-las noutras MEP.

---

## 2.3.2. Solução adotada

Parágrafo destinado a recordar, de forma sintética, a solução proposta pela MOE e
adotada no âmbito do PMP. *(Em branco no original.)*

- **Sistemas existentes:** descrever como funciona o sistema hoje. *(Em branco.)*
- **Sistemas alvo:** descrever como funcionará o sistema depois das evoluções
  cobertas pelo projeto. *(Em branco.)*

---

## 3. Exigências técnico-funcionais

As secções 3.1 a 3.5 do documento original estão **por preencher**: são a
estrutura padrão da trama de SFG, com os textos-guia em itálico azul e as tabelas
de exemplo (`EX01-FN01`, `RG-A.1`, etc.). Ficam listadas aqui para não se perder
a numeração.

| Secção | Título | Estado |
|---|---|---|
| 3.1 | Lembrete do enquadramento funcional do PMP | tabela-modelo vazia |
| 3.2 | Diagramas dos casos de utilização | texto-guia |
| 3.3 | Funcionalidade «Rótulo» / («ID») | texto-guia |
| 3.3.1 | Descrição sintética | texto-guia |
| 3.3.2 | Descrição textual do caso de utilização | tabela-modelo |
| 3.3.3 | Modelo conceptual de tratamentos (MCT) | texto-guia |
| 3.3.4 | Síntese das regras de negócio | tabela-modelo vazia |
| 3.3.5 | Dados | texto-guia |
| 3.3.6 | Descrição das interfaces | texto-guia |
| 3.3.7 | Habilitações e direitos associados | texto-guia |
| 3.4 | Modelo conceptual de dados | texto-guia |
| 3.4.1 | Dicionário de dados | texto-guia |
| 3.4.2 | Esquema | texto-guia |
| 3.5 | Princípios de recuperação de dados | texto-guia |

---

## 4. Exigências não funcionais

### 1. Evolução do formato dos fluxos PACT Corporate e PACT Adapté

No âmbito da harmonização dos formatos de troca dentro da zona de produção (ZP),
constata-se que a maioria dos fluxos existentes é hoje produzida em formato
variável com separadores. Até hoje, só os fluxos **PACT Corporate** e **PACT
Adapté** permanecem em formato fixo, sem separadores.

Para permitir a evolução destes fluxos para um formato variável, é exigido:

- introduzir um separador do tipo ponto e vírgula (`«;»`) entre cada campo;
- aplicar esta evolução no âmbito da versão PACT Corporate e PACT Adapté v4.5.

Esta evolução visa garantir a coerência dos formatos de fluxo e facilitar a sua
exploração.

### 2. Regras de negócio relativas aos campos «Filler»

#### 2.1. Fluxos em formato variável

- os campos do tipo «Filler» no fim do registo (linhas de detalhe) **não** devem
  ser alimentados;
- cada registo deve terminar com um separador `«;»` a seguir ao último campo útil
  (o que precede o filler), seguido de um retorno de carro que materializa o fim
  do registo.

#### 2.2. Fluxos em formato fixo

- os campos «Filler» no fim do registo devem ser alimentados com caracteres
  brancos (espaços);
- **não** devem ser seguidos de separador;
- o retorno de carro marca exclusivamente o fim do registo;
- em formato de comprimento fixo, o comprimento do campo «Filler» tem de ser
  estritamente conforme ao definido na documentação de referência, e o
  comprimento total dos registos (cabeçalho, detalhe, rodapé) tem de ser
  constante e idêntico para cada tipo de linha.

---

## Anexos

- Exemplo de formalização de um Caso de Utilização *(modelo, em branco)*
- Formalização de um Modelo Conceptual de Tratamentos (MCT) *(modelo, em branco)*

**Fim do documento.**
