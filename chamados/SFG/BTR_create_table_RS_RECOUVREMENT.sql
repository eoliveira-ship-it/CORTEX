--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                         --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : BTR_create_table_RS_RECOUVREMENT.sql                       --
-- Objet         : Tables START du recouvrement - SFG PACT 4.5 V3.0           --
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
-- GENERE por gen_start_pact45.py -- VERSAO 2026-12-23b                       --
-- NAO EDITAR A MAO: correr o gerador outra vez.                              --
--------------------------------------------------------------------------------

-- As mesmas quatro tabelas do 030_create_table_RS_RECOUVREMENT.sql,
-- para a outra base. O SFG diz "a creer dans BTR et DDR".

--------------------------------------------------------------------------------
-- RS_DIFF_AMORTISS   (table START RB 0990 Z8IDDIAM)
--   P1/P2 22.222 - Indicateur differe d'amortissement
--------------------------------------------------------------------------------
CREATE TABLE RS_DIFF_AMORTISS
(
    CODE_DIFF_AMORTISS   CHAR(1 BYTE),
    LIB_DIFF_AMORTISS_FR VARCHAR2(50 CHAR),
    LIB_DIFF_AMORTISS_EN VARCHAR2(50 CHAR),          -- SFG: o cabecalho diz LIB_MODE_CALC_INTERETS_FR, doutra tabela
    CONSTRAINT PK_RS_DIFF_AMORTISS PRIMARY KEY (CODE_DIFF_AMORTISS)
)
-- A CONFIRMAR: o tablespace do esquema no BTR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula.
--   TABLESPACE BTR_DATA
LOGGING
NOCACHE
NOPARALLEL;

COMMENT ON TABLE RS_DIFF_AMORTISS IS 'P1/P2 22.222 - Indicateur differe d''amortissement (START RB 0990 Z8IDDIAM)';

INSERT INTO RS_DIFF_AMORTISS (CODE_DIFF_AMORTISS, LIB_DIFF_AMORTISS_FR, LIB_DIFF_AMORTISS_EN) VALUES ('N', 'ABSENCE D''UN DIFFERE D''AMORTISSEMENT', 'NO DEPRECIATION DEFERRAL');
INSERT INTO RS_DIFF_AMORTISS (CODE_DIFF_AMORTISS, LIB_DIFF_AMORTISS_FR, LIB_DIFF_AMORTISS_EN) VALUES ('Y', 'PRESENCE D''UN DIFFERE D''AMORTISSEMENT', 'PRESENCE OF DEPRECIATION DEFERRAL');
COMMIT;

-- A CONFIRMAR: os roles do BTR. Os nomes abaixo sao os do DDR,
--   do unico modelo que temos. Um GRANT a um role inexistente
--   da ORA-01919 e para o script COM A TABELA JA CRIADA.
-- CREATE OR REPLACE PUBLIC SYNONYM RS_DIFF_AMORTISS FOR RS_DIFF_AMORTISS;
-- GRANT SELECT ON RS_DIFF_AMORTISS TO public;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_DIFF_AMORTISS TO ROLE_BTR_BAT;

--------------------------------------------------------------------------------
-- RS_PRES_RECOUVREMENT   (table START RB 0990 KVIDPRRC)
--   P1/P2 600 - Indicateur Presence de recouvrement
--------------------------------------------------------------------------------
CREATE TABLE RS_PRES_RECOUVREMENT
(
    CODE_PRES_RECOUVREMENT   CHAR(1 BYTE),           -- SFG: o cabecalho diz CIDE_PRES_RECOUVREMENT
    LIB_PRES_RECOUVREMENT_FR VARCHAR2(50 CHAR),      -- SFG: o cabecalho troca o _EN e o _FR; seguem-se os dados
    LIB_PRES_RECOUVREMENT_EN VARCHAR2(50 CHAR),
    CONSTRAINT PK_RS_PRES_RECOUVREMENT PRIMARY KEY (CODE_PRES_RECOUVREMENT)
)
-- A CONFIRMAR: o tablespace do esquema no BTR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula.
--   TABLESPACE BTR_DATA
LOGGING
NOCACHE
NOPARALLEL;

COMMENT ON TABLE RS_PRES_RECOUVREMENT IS 'P1/P2 600 - Indicateur Presence de recouvrement (START RB 0990 KVIDPRRC)';

INSERT INTO RS_PRES_RECOUVREMENT (CODE_PRES_RECOUVREMENT, LIB_PRES_RECOUVREMENT_FR, LIB_PRES_RECOUVREMENT_EN) VALUES ('Y', 'PRESENCE D UN RECOUVREMENT', 'PRESENCE OF A RECOVERY');
INSERT INTO RS_PRES_RECOUVREMENT (CODE_PRES_RECOUVREMENT, LIB_PRES_RECOUVREMENT_FR, LIB_PRES_RECOUVREMENT_EN) VALUES ('N', 'ABSENCE DE RECOUVREMENT', 'LACK OF A RECOVERY');
COMMIT;

-- A CONFIRMAR: os roles do BTR. Os nomes abaixo sao os do DDR,
--   do unico modelo que temos. Um GRANT a um role inexistente
--   da ORA-01919 e para o script COM A TABELA JA CRIADA.
-- CREATE OR REPLACE PUBLIC SYNONYM RS_PRES_RECOUVREMENT FOR RS_PRES_RECOUVREMENT;
-- GRANT SELECT ON RS_PRES_RECOUVREMENT TO public;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_PRES_RECOUVREMENT TO ROLE_BTR_BAT;

--------------------------------------------------------------------------------
-- RS_TYPE_RECOUVREMENT   (table START RB 0990 KVTYRECO)
--   P1/P2 601 - Type de recouvrement a l'amiable ou contentieux
--------------------------------------------------------------------------------
CREATE TABLE RS_TYPE_RECOUVREMENT
(
    CODE_TYPE_REC   CHAR(1 BYTE),
    LIB_TYPE_REC_FR VARCHAR2(50 CHAR),
    LIB_TYPE_REC_EN VARCHAR2(50 CHAR),
    CONSTRAINT PK_RS_TYPE_RECOUVREMENT PRIMARY KEY (CODE_TYPE_REC)
)
-- A CONFIRMAR: o tablespace do esquema no BTR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula.
--   TABLESPACE BTR_DATA
LOGGING
NOCACHE
NOPARALLEL;

COMMENT ON TABLE RS_TYPE_RECOUVREMENT IS 'P1/P2 601 - Type de recouvrement a l''amiable ou contentieux (START RB 0990 KVTYRECO)';

INSERT INTO RS_TYPE_RECOUVREMENT (CODE_TYPE_REC, LIB_TYPE_REC_FR, LIB_TYPE_REC_EN) VALUES ('1', 'RECOUVREMENT A L AMIABLE', 'AMICABLE RECOVERY');
INSERT INTO RS_TYPE_RECOUVREMENT (CODE_TYPE_REC, LIB_TYPE_REC_FR, LIB_TYPE_REC_EN) VALUES ('2', 'CONTENTIEUX', 'LITIGATION');
COMMIT;

-- A CONFIRMAR: os roles do BTR. Os nomes abaixo sao os do DDR,
--   do unico modelo que temos. Um GRANT a um role inexistente
--   da ORA-01919 e para o script COM A TABELA JA CRIADA.
-- CREATE OR REPLACE PUBLIC SYNONYM RS_TYPE_RECOUVREMENT FOR RS_TYPE_RECOUVREMENT;
-- GRANT SELECT ON RS_TYPE_RECOUVREMENT TO public;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_TYPE_RECOUVREMENT TO ROLE_BTR_BAT;

--------------------------------------------------------------------------------
-- RS_STATUT_RECOUVREMENT   (table START RB 0990 KVSTAREC)
--   P1 602 - Statut de recouvrement
--------------------------------------------------------------------------------
CREATE TABLE RS_STATUT_RECOUVREMENT
(
    CODE_STATUT_REC   CHAR(1 BYTE),
    LIB_STATUT_REC_FR VARCHAR2(50 CHAR),
    LIB_STATUT_REC_EN VARCHAR2(50 CHAR),
    CONSTRAINT PK_RS_STATUT_RECOUVREMENT PRIMARY KEY (CODE_STATUT_REC)
)
-- A CONFIRMAR: o tablespace do esquema no BTR.
--   Descomentar e por o nome certo, ANTES do ponto e virgula.
--   TABLESPACE BTR_DATA
LOGGING
NOCACHE
NOPARALLEL;

COMMENT ON TABLE RS_STATUT_RECOUVREMENT IS 'P1 602 - Statut de recouvrement (START RB 0990 KVSTAREC)';

INSERT INTO RS_STATUT_RECOUVREMENT (CODE_STATUT_REC, LIB_STATUT_REC_FR, LIB_STATUT_REC_EN) VALUES ('1', 'EN COURS', 'IN PROGRESS');
INSERT INTO RS_STATUT_RECOUVREMENT (CODE_STATUT_REC, LIB_STATUT_REC_FR, LIB_STATUT_REC_EN) VALUES ('2', 'CLOTURE', 'FENCE');
INSERT INTO RS_STATUT_RECOUVREMENT (CODE_STATUT_REC, LIB_STATUT_REC_FR, LIB_STATUT_REC_EN) VALUES ('3', 'EN SUSPENS', 'OUTSTANDING');
COMMIT;

-- A CONFIRMAR: os roles do BTR. Os nomes abaixo sao os do DDR,
--   do unico modelo que temos. Um GRANT a um role inexistente
--   da ORA-01919 e para o script COM A TABELA JA CRIADA.
-- CREATE OR REPLACE PUBLIC SYNONYM RS_STATUT_RECOUVREMENT FOR RS_STATUT_RECOUVREMENT;
-- GRANT SELECT ON RS_STATUT_RECOUVREMENT TO public;
-- GRANT SELECT, INSERT, UPDATE, DELETE ON RS_STATUT_RECOUVREMENT TO ROLE_BTR_BAT;

