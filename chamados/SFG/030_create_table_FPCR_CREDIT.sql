--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                         --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : 030_create_table_FPCR_CREDIT.sql                           --
-- Objet         : Flux Pivot Credit (FPCR) - PACT 4.5 exigence E03           --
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
-- 17/12/2026 CUNHAVI : Creation table FPCR_CREDIT - SFG PACT 4.5 E03         --
--                                                                            --
--------------------------------------------------------------------------------
CREATE TABLE FPCR_CREDIT
(
    DT_ARRETE            DATE          NOT NULL,  -- date d'arrete
    CD_PERIMETRE         VARCHAR2(10)  NOT NULL,  -- 'NAT02' / 'HORS_NAT02'
    OBJ_MAITRE           VARCHAR2(4)   NOT NULL,  -- FPCR 300  'P1' / 'P2' / 'P3C'
    ID_ENGAGEMENT        VARCHAR2(40)  NOT NULL,  -- FPCR 1.7  = P1 1.11
    VL_INDEX_EN_COURS    NUMBER(10,5)  ,          -- FPCR 74   taux de l'index
    CD_MODE_CALC         VARCHAR2(1)   ,          -- FPCR 87   mode de calcul interets
    DT_PROC_PAY          DATE          ,          -- FPCR 92   prochaine date de paiement
    CD_ROMPU             VARCHAR2(1)   ,          -- FPCR 98   type de rompu
    CLE_APPARIEMENT      VARCHAR2(40)  ,          -- FPCR 302  cle d'appariement (C_BTR)
    CD_PROD_LIQ          VARCHAR2(12)  ,          -- FPCR 500  plan produit liquidite
    CD_SEG_CLI           VARCHAR2(3)   ,          -- FPCR 512  segment de clientele
    CD_ELIG_PALMA        VARCHAR2(1)   ,          -- FPCR 215  eligibilite PALMA
    CONSTRAINT PK_FPCR_CREDIT PRIMARY KEY
        (DT_ARRETE, CD_PERIMETRE, OBJ_MAITRE, ID_ENGAGEMENT)
)
TABLESPACE DDR_DATA
LOGGING
NOCACHE
NOPARALLEL;

COMMENT ON TABLE FPCR_CREDIT IS 'Flux Pivot Credit - enrichissement des flux maitres P1/P2/P3C';
COMMENT ON COLUMN FPCR_CREDIT.DT_ARRETE IS 'Date d''arrete mensuel';
COMMENT ON COLUMN FPCR_CREDIT.CD_PERIMETRE IS 'Perimetre : ''NAT02'' (M2 BTR) / ''HORS_NAT02'' (post-compta)';
COMMENT ON COLUMN FPCR_CREDIT.OBJ_MAITRE IS 'FPCR 300 - Objet de collecte maitre : P1, P2 ou P3C';
COMMENT ON COLUMN FPCR_CREDIT.ID_ENGAGEMENT IS 'FPCR 1.7 - Identifiant technique d''echange de l''engagement';
COMMENT ON COLUMN FPCR_CREDIT.VL_INDEX_EN_COURS IS 'FPCR 74 - Taux de l''index ayant servi au calcul du taux';
COMMENT ON COLUMN FPCR_CREDIT.CD_MODE_CALC IS 'FPCR 87 - Mode de calcul des interets (defaut 2)';
COMMENT ON COLUMN FPCR_CREDIT.DT_PROC_PAY IS 'FPCR 92 - Prochaine date de paiement : fin du mois suivant l''arrete';
COMMENT ON COLUMN FPCR_CREDIT.CD_ROMPU IS 'FPCR 98 - Type de rompu (defaut X)';
COMMENT ON COLUMN FPCR_CREDIT.CLE_APPARIEMENT IS 'FPCR 302 - Cle d''appariement : C_BTR pour P1/P2, vide pour P3C';
COMMENT ON COLUMN FPCR_CREDIT.CD_PROD_LIQ IS 'FPCR 500 - Plan produit liquidite (RE_PLANPRODUIT_LIQUIDITE)';
COMMENT ON COLUMN FPCR_CREDIT.CD_SEG_CLI IS 'FPCR 512 - Segment de clientele (RE_SEGMENT_CLI_LIQUIDITE)';
COMMENT ON COLUMN FPCR_CREDIT.CD_ELIG_PALMA IS 'FPCR 215 - Indicateur eligibilite PALMA via la ZP (defaut N)';

-- A CONFIRMER AVEC LA MOE (SFG E03-01) : une seule table pour CORP et RETAIL,
--   l'objet de collecte maitre (OBJ_MAITRE) distinguant deja P1, P2 et P3C.
--   Si la MOE tranche pour deux tables, dupliquer ce script en FPCR_CORP et
--   FPCR_RETAIL sans autre changement.

CREATE OR REPLACE PUBLIC SYNONYM FPCR_CREDIT FOR FPCR_CREDIT;
GRANT SELECT ON FPCR_CREDIT TO public;
GRANT SELECT ON FPCR_CREDIT TO SASNOTES;
GRANT SELECT ON FPCR_CREDIT TO ROLE_DDR_CS;
GRANT SELECT, INSERT, UPDATE, DELETE ON FPCR_CREDIT TO ROLE_DDR_BAT;
GRANT DEBUG ON FPCR_CREDIT TO ROLE_DDR_DEBUG;
COMMIT;
