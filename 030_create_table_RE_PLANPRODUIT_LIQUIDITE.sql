--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                         --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : 030_create_table_RE_PLANPRODUIT_LIQUIDITE.sql              --
-- Objet         : Table de reference du plan produit liquidite (FPCR 500)    --
--                                                                            --
-- Type          : Script de creation de table Oracle                         --
--------------------------------------------------------------------------------
-- Domaine       : RINT                                                       --
-- Application   : 030  - Declarations Des Risques                            --
--------------------------------------------------------------------------------
-- Creation      : le 17/12/2026 par KLx Risque                               --
--                                                                            --
-- Modifications                                                              --
-- -------------                                                              --
-- 17/12/2026 CUNHAVI : Creation table RE_PLANPRODUIT_LIQUIDITE - SFG PACT 4.5 E03 --
--                                                                            --
--------------------------------------------------------------------------------
CREATE TABLE RE_PLANPRODUIT_LIQUIDITE
(
    CD_TYPE_RISQUE       VARCHAR2(10)  NOT NULL,  -- ENG_CORP_P1/P2, CREDIT_P3
    CD_PROD_LIQ          VARCHAR2(12)  ,          -- FPCR 500 valeur a renvoyer
    CONSTRAINT PK_RE_PLANPRODUIT_LIQUIDITE PRIMARY KEY (CD_TYPE_RISQUE)
)
TABLESPACE DDR_DATA
LOGGING
NOCACHE
NOPARALLEL;

COMMENT ON TABLE RE_PLANPRODUIT_LIQUIDITE IS 'Mapping CD_TYPE_RISQUE -> plan produit liquidite (FPCR 500)';
COMMENT ON COLUMN RE_PLANPRODUIT_LIQUIDITE.CD_TYPE_RISQUE IS 'Code type de risque de l''engagement';
COMMENT ON COLUMN RE_PLANPRODUIT_LIQUIDITE.CD_PROD_LIQ IS 'FPCR 500 - Plan produit liquidite correspondant';

-- Donnees du SFG PACT 4.5, onglet RE_PLANPRODUIT_LIQUIDITE du mapping FPCR.
-- Quatre valeurs ne sont pas renseignees dans le SFG : elles restent en
-- commentaire, a completer par le metier avant la MEP.

-- A COMPLETER : INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('SIG201', '????????????');
-- A COMPLETER : INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE100', '????????????');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE204', 'IGRPCDCGREEN');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE302', 'LOANESCOMPTE');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE303', 'LOANESCOMPTE');
-- A COMPLETER : INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE401', '????????????');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE409', 'IGRPCDCGREEN');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE501', 'LOANBAILMOBL');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE502', 'LOANBAILIMMO');
-- A COMPLETER : INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('TRE504', '????????????');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('VAR104', 'DERIRATESWAP');
INSERT INTO RE_PLANPRODUIT_LIQUIDITE (CD_TYPE_RISQUE, CD_PROD_LIQ) VALUES ('EQU101', 'OTHAPARTICIP');
COMMIT;

CREATE OR REPLACE PUBLIC SYNONYM RE_PLANPRODUIT_LIQUIDITE FOR RE_PLANPRODUIT_LIQUIDITE;
GRANT SELECT ON RE_PLANPRODUIT_LIQUIDITE TO public;
GRANT SELECT ON RE_PLANPRODUIT_LIQUIDITE TO SASNOTES;
GRANT SELECT ON RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_CS;
GRANT SELECT, INSERT, UPDATE, DELETE ON RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_BAT;
GRANT DEBUG ON RE_PLANPRODUIT_LIQUIDITE TO ROLE_DDR_DEBUG;
COMMIT;
