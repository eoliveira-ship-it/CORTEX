--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                          --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : 030_create_table_SFG_HCRR.sql                               --
-- Objet         : Tables de reception des tables nouvelles du FPCR            --
-- Type          : Script de creation de table Oracle          --
--------------------------------------------------------------------------------
-- Domaine       : RINT                                                       --
-- Application   : 745  - Historisation mensuelle du CRR                       --
--------------------------------------------------------------------------------
-- Creation      : le 17/12/2026 par KLx Risque                                --
-- Modifications                                                              --
-- -------------                                                              --
-- GENERE por gen_sfg.py a partir de FPCR_CREDIT.sql, RE_PLANPRODUIT_LIQUIDITE.sql, RE_SEGMENT_CLI_LIQUIDITE.sql, RS_RECOUVREMENT.sql--
--   VERSAO 2026-12-23a                                                      --
--   NAO EDITAR A MAO: correr o gen_sfg.py outra vez.                         --
--------------------------------------------------------------------------------

-- Ou le SQL*Loader charge les fichiers 030_FLUX_2M_<T>.txt.
-- Sans contraintes: le loader tourne avec errors=0 et une contrainte
-- arreterait la chaine sur une ligne.

CREATE TABLE FPCR_CREDIT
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
--   TABLESPACE CRR_DATA

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON FPCR_CREDIT TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON FPCR_CREDIT TO ROLE_DDR_BAT;
-- GRANT DEBUG ON FPCR_CREDIT TO ROLE_DDR_DEBUG;

CREATE TABLE RE_PLANPRODUIT_LIQUIDITE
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
--   TABLESPACE CRR_DATA

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_BAT;
-- GRANT DEBUG ON RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_DEBUG;

CREATE TABLE RE_SEGMENT_CLI_LIQUIDITE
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
--   TABLESPACE CRR_DATA

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_BAT;
-- GRANT DEBUG ON RE_SEGMENT_CLI_LIQUIDITE TO ROLE_DDR_DEBUG;

CREATE TABLE RS_DIFF_AMORTISS
(
    DT_ARRETE            DATE,
    CODE_DIFF_AMORTISS   CHAR(1 BYTE),
    LIB_DIFF_AMORTISS_FR VARCHAR2(50 CHAR),
    LIB_DIFF_AMORTISS_EN VARCHAR2(50 CHAR)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_DATA

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON RS_DIFF_AMORTISS TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_DIFF_AMORTISS TO ROLE_DDR_BAT;
-- GRANT DEBUG ON RS_DIFF_AMORTISS TO ROLE_DDR_DEBUG;

CREATE TABLE RS_PRES_RECOUVREMENT
(
    DT_ARRETE                DATE,
    CODE_PRES_RECOUVREMENT   CHAR(1 BYTE),
    LIB_PRES_RECOUVREMENT_FR VARCHAR2(50 CHAR),
    LIB_PRES_RECOUVREMENT_EN VARCHAR2(50 CHAR)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_DATA

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON RS_PRES_RECOUVREMENT TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_PRES_RECOUVREMENT TO ROLE_DDR_BAT;
-- GRANT DEBUG ON RS_PRES_RECOUVREMENT TO ROLE_DDR_DEBUG;

CREATE TABLE RS_TYPE_RECOUVREMENT
(
    DT_ARRETE       DATE,
    CODE_TYPE_REC   CHAR(1 BYTE),
    LIB_TYPE_REC_FR VARCHAR2(50 CHAR),
    LIB_TYPE_REC_EN VARCHAR2(50 CHAR)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_DATA

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON RS_TYPE_RECOUVREMENT TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_TYPE_RECOUVREMENT TO ROLE_DDR_BAT;
-- GRANT DEBUG ON RS_TYPE_RECOUVREMENT TO ROLE_DDR_DEBUG;

CREATE TABLE RS_STATUT_RECOUVREMENT
(
    DT_ARRETE         DATE,
    CODE_STATUT_REC   CHAR(1 BYTE),
    LIB_STATUT_REC_FR VARCHAR2(50 CHAR),
    LIB_STATUT_REC_EN VARCHAR2(50 CHAR)
)
LOGGING
NOCACHE
NOPARALLEL;

-- A CONFIRMAR COM A DSID: o tablespace do esquema no HCRR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula acima.
--   TABLESPACE CRR_DATA

-- A CONFIRMAR COM A DSID: os roles do HCRR.
--   Os nomes abaixo sao os do DDR, do modelo que temos. Um GRANT a
--   um role inexistente da ORA-01919 e para o script COM A TABELA
--   JA CRIADA -- por isso nao se deixa activo as cegas.
-- GRANT SELECT ON RS_STATUT_RECOUVREMENT TO ROLE_DDR_CS;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_STATUT_RECOUVREMENT TO ROLE_DDR_BAT;
-- GRANT DEBUG ON RS_STATUT_RECOUVREMENT TO ROLE_DDR_DEBUG;

