--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                         --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : BTR_create_table_HISTC_STATUT_RECOUV.sql                   --
-- Objet         : Statut de recouvrement du mois precedent, par operation    --
--                                                                            --
-- Type          : Script de creation de table Oracle                         --
--------------------------------------------------------------------------------
-- Domaine       : RINT                                                       --
-- Application   : BTR  - Base des Transactions Risques                       --
--------------------------------------------------------------------------------
-- Creation      : le 23/12/2026 par KLx Risque                               --
--                                                                            --
-- Modifications                                                              --
-- -------------                                                              --
-- 23/12/2026 CUNHAVI : SFG PACT 4.5 V3.0 - tables START recouvrement         --
--                                                                            --
-- GENERE por gen_start_pact45.py -- VERSAO 2026-12-23a                       --
-- NAO EDITAR A MAO: correr o gerador outra vez.                              --
--------------------------------------------------------------------------------

-- A REGRA QUE ESTA TABELA SERVE
--   "Statut de recouvrement": para as operacoes KSP, se o
--   CD_STATUT_RECOUV e IMP0 e o CODE_STATUT_REC de M-1 era nulo,
--   entao nulo; se em M-1 era 1 ou 2, entao 2. Dai ser precisa uma
--   leitura do mes anterior, operacao a operacao.
--
-- O QUE O SFG DA, E O QUE FALTA
--   O SFG lista duas colunas: CODE_STATUT_REC e LIB_STATUT_REC_FR.
--   Com essas duas a regra nao se escreve -- nao ha operacao nem
--   mes. As tres primeiras colunas sao acrescentadas por isso e vao
--   marcadas uma a uma. O NOME DA TABELA tambem e proposta nossa: o
--   SFG diz so "une table dans HISTC de BTR".
--------------------------------------------------------------------------------

CREATE TABLE HISTC.OPE_STATUT_RECOUV
(
    DT_ARRETE         DATE,                          -- ACRESCENTADA: sem o mes nao ha "mois precedent"
    ID_OPERATION      VARCHAR2(15),                  -- ACRESCENTADA: sem ela nao ha "chaque operation"
    CD_SYS_INT        VARCHAR2(5),                   -- ACRESCENTADA: a ID_OPERATION so e unica com o sistema de origem
    CODE_STATUT_REC   VARCHAR2(1),                   -- a unica do SFG que carrega valor
    LIB_STATUT_REC_FR VARCHAR2(60),                  -- o SFG pede-a, mas repete a RS_STATUT_RECOUVREMENT
    CONSTRAINT PK_OPE_STATUT_RECOUV PRIMARY KEY
        (DT_ARRETE, ID_OPERATION, CD_SYS_INT)
)
-- A CONFIRMAR: o tablespace do esquema HISTC no BTR.
--   TABLESPACE HISTC_DATA
LOGGING
NOCACHE
NOPARALLEL;

CREATE INDEX IX_OPE_STATUT_RECOUV_ARR ON HISTC.OPE_STATUT_RECOUV (DT_ARRETE);

COMMENT ON TABLE HISTC.OPE_STATUT_RECOUV IS 'Statut de recouvrement du mois precedent, par operation (SFG PACT 4.5)';
COMMENT ON COLUMN HISTC.OPE_STATUT_RECOUV.DT_ARRETE IS 'Arrete auquel le statut se rapporte';
COMMENT ON COLUMN HISTC.OPE_STATUT_RECOUV.ID_OPERATION IS 'Operation (BTR.OPE_OPERATION)';
COMMENT ON COLUMN HISTC.OPE_STATUT_RECOUV.CD_SYS_INT IS 'Systeme d''origine de l''operation';
COMMENT ON COLUMN HISTC.OPE_STATUT_RECOUV.CODE_STATUT_REC IS 'P1 602 - Statut de recouvrement (RS_STATUT_RECOUVREMENT)';
COMMENT ON COLUMN HISTC.OPE_STATUT_RECOUV.LIB_STATUT_REC_FR IS 'Libelle du statut, repris de RS_STATUT_RECOUVREMENT';

-- A CONFIRMAR: os roles do BTR (ver o BTR_create_table_RS_*.sql).
-- GRANT SELECT, INSERT, UPDATE, DELETE ON HISTC.OPE_STATUT_RECOUV TO ROLE_BTR_BAT;

