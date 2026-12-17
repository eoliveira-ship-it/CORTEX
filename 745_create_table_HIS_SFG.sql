--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                          --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : 745_create_table_HIS_SFG.sql                                --
-- Objet         : Tables d'historique 2 ans et 10 ans des tables du FPCR      --
-- Type          : Script de creation de table Oracle          --
--------------------------------------------------------------------------------
-- Domaine       : RINT                                                       --
-- Application   : 745  - Historisation mensuelle du CRR                       --
--------------------------------------------------------------------------------
-- Creation      : le 17/12/2026 par KLx Risque                                --
-- Modifications                                                              --
-- -------------                                                              --
-- GENERE por gen_sfg.py a partir de FPCR_CREDIT.sql, RE_PLANPRODUIT_LIQUIDITE.sql, RE_SEGMENT_CLI_LIQUIDITE.sql--
--   VERSAO 2026-12-17a                                                      --
--   NAO EDITAR A MAO: correr o gen_sfg.py outra vez.                         --
--------------------------------------------------------------------------------

CREATE TABLE CRR_2A.HIS_FPCR_CREDIT
(
    DT_ARRETE         DATE,
    CD_PERIMETRE      VARCHAR2(10),
    OBJ_MAITRE        VARCHAR2(4),
    ID_ENGAGEMENT     VARCHAR2(40),
    VL_INDEX_EN_COURS NUMBER(10,5),
    CD_MODE_CALC      VARCHAR2(1),
    DT_PROC_PAY       DATE,
    CD_ROMPU          VARCHAR2(1),
    CLE_APPARIEMENT   VARCHAR2(40),
    CD_PROD_LIQ       VARCHAR2(12),
    CD_SEG_CLI        VARCHAR2(3),
    CD_ELIG_PALMA     VARCHAR2(1)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_2A_DATA

CREATE INDEX IX_HIS_FPCR_CREDIT_ARR ON CRR_2A.HIS_FPCR_CREDIT (DT_ARRETE);

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON HIS_FPCR_CREDIT TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON HIS_FPCR_CREDIT TO ROLE_DDR_BAT;
-- GRANT DEBUG ON HIS_FPCR_CREDIT TO ROLE_DDR_DEBUG;

CREATE TABLE CRR_10A.HIS_FPCR_CREDIT
(
    DT_ARRETE         DATE,
    CD_PERIMETRE      VARCHAR2(10),
    OBJ_MAITRE        VARCHAR2(4),
    ID_ENGAGEMENT     VARCHAR2(40),
    VL_INDEX_EN_COURS NUMBER(10,5),
    CD_MODE_CALC      VARCHAR2(1),
    DT_PROC_PAY       DATE,
    CD_ROMPU          VARCHAR2(1),
    CLE_APPARIEMENT   VARCHAR2(40),
    CD_PROD_LIQ       VARCHAR2(12),
    CD_SEG_CLI        VARCHAR2(3),
    CD_ELIG_PALMA     VARCHAR2(1)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_10A_DATA

CREATE INDEX IX10_HIS_FPCR_CREDIT_ARR ON CRR_10A.HIS_FPCR_CREDIT (DT_ARRETE);

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON HIS_FPCR_CREDIT TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON HIS_FPCR_CREDIT TO ROLE_DDR_BAT;
-- GRANT DEBUG ON HIS_FPCR_CREDIT TO ROLE_DDR_DEBUG;

CREATE TABLE CRR_2A.HIS_RE_PLANPRODUIT_LIQUIDITE
(
    DT_ARRETE      DATE,
    CD_TYPE_RISQUE VARCHAR2(10),
    CD_PROD_LIQ    VARCHAR2(12)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_2A_DATA

CREATE INDEX IX_HIS_RE_PLANPROD_LIQ_ARR ON CRR_2A.HIS_RE_PLANPRODUIT_LIQUIDITE (DT_ARRETE);

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON HIS_RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON HIS_RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_BAT;
-- GRANT DEBUG ON HIS_RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_DEBUG;

CREATE TABLE CRR_10A.HIS_RE_PLANPRODUIT_LIQUIDITE
(
    DT_ARRETE      DATE,
    CD_TYPE_RISQUE VARCHAR2(10),
    CD_PROD_LIQ    VARCHAR2(12)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_10A_DATA

CREATE INDEX IX10_HIS_RE_PLANPROD_LIQ_ARR ON CRR_10A.HIS_RE_PLANPRODUIT_LIQUIDITE (DT_ARRETE);

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON HIS_RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON HIS_RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_BAT;
-- GRANT DEBUG ON HIS_RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_DEBUG;

CREATE TABLE CRR_2A.HIS_RE_SEGMENT_CLI_LIQUIDITE
(
    DT_ARRETE              DATE,
    CD_CATEG_CONTREPARTIE  VARCHAR2(5),
    LIB_CATEG_CONTREPARTIE VARCHAR2(60),
    CD_SEG_CLI             VARCHAR2(3)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_2A_DATA

CREATE INDEX IX_HIS_RE_SEGMENT_CLI_LIQ_ARR ON CRR_2A.HIS_RE_SEGMENT_CLI_LIQUIDITE (DT_ARRETE);

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON HIS_RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON HIS_RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_BAT;
-- GRANT DEBUG ON HIS_RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_DEBUG;

CREATE TABLE CRR_10A.HIS_RE_SEGMENT_CLI_LIQUIDITE
(
    DT_ARRETE              DATE,
    CD_CATEG_CONTREPARTIE  VARCHAR2(5),
    LIB_CATEG_CONTREPARTIE VARCHAR2(60),
    CD_SEG_CLI             VARCHAR2(3)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_10A_DATA

CREATE INDEX IX10_HIS_RE_SEGMENT_CLI_LIQ_ARR ON CRR_10A.HIS_RE_SEGMENT_CLI_LIQUIDITE (DT_ARRETE);

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON HIS_RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON HIS_RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_BAT;
-- GRANT DEBUG ON HIS_RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_DEBUG;

