--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                         --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : 030_alter_table_PACT45.sql                                 --
-- Objet         : Colonnes nouvelles PACT 4.5 (exigences E02 M3, C2 et P3C)  --
--                                                                            --
-- Type          : Script de modification de tables Oracle                    --
--------------------------------------------------------------------------------
-- Domaine       : RINT                                                       --
-- Application   : 030  - Declarations Des Risques                            --
--------------------------------------------------------------------------------
-- Creation      : le 17/12/2026 par KLx Risque                               --
--                                                                            --
-- Modifications                                                              --
-- -------------                                                              --
-- 17/12/2026 CUNHAVI : SFG PACT 4.5 - ajout colonnes M3, C2 et P3C           --
--                                                                            --
--------------------------------------------------------------------------------
-- SURETE_M3
ALTER TABLE SURETE_M3 ADD
(
    ID_TECH_ECH_TIERS      VARCHAR2(20)
);

COMMENT ON COLUMN SURETE_M3.ID_TECH_ECH_TIERS IS 'Identifiant technique d''echange du depositaire - alimente par TIE_TIERS_C2/C3.ID_TIERS_CALC';

-- BTR_TIERS
ALTER TABLE BTR_TIERS ADD
(
    DT_CHGT_IND_PRES_ARR   DATE,
    DT_CHGT_IND_UTP        DATE
);

COMMENT ON COLUMN BTR_TIERS.DT_CHGT_IND_PRES_ARR IS 'C2 14.1.1 - Date de changement d''etat de l''indicateur de presence evenement de defaut Arrieres';
COMMENT ON COLUMN BTR_TIERS.DT_CHGT_IND_UTP IS 'C2 14.2.1 - Date de changement d''etat de l''indicateur de presence Unlikely to pay (UTP)';

-- TIE_TIERS_C2
ALTER TABLE TIE_TIERS_C2 ADD
(
    DT_CHGT_IND_PRES_ARR   DATE,
    DT_CHGT_IND_UTP        DATE
);

COMMENT ON COLUMN TIE_TIERS_C2.DT_CHGT_IND_PRES_ARR IS 'C2 14.1.1 - Date de changement d''etat de l''indicateur de presence evenement de defaut Arrieres';
COMMENT ON COLUMN TIE_TIERS_C2.DT_CHGT_IND_UTP IS 'C2 14.2.1 - Date de changement d''etat de l''indicateur de presence Unlikely to pay (UTP)';

-- CREDIT_P3
ALTER TABLE CREDIT_P3 ADD
(
    IND_DIFFAMORT          VARCHAR2(7),
    PLAN_ROLLOUT           VARCHAR2(7),
    IND_ELIGIBILITE        VARCHAR2(7),
    DT_FIN_DIFF_AMORT      DATE
);

COMMENT ON COLUMN CREDIT_P3.IND_DIFFAMORT IS 'P3C 22.222 - Indicateur differe d''amortissement (Y/N selon OPE_OPERATION.STATUT_MRTR in 01, 02, 03)';
COMMENT ON COLUMN CREDIT_P3.PLAN_ROLLOUT IS 'P3C 617 - Plan de roll-out (defaut 1)';
COMMENT ON COLUMN CREDIT_P3.IND_ELIGIBILITE IS 'P3C 634 - Indicateur eligibilite CRR3-Art123-4 (Y si exposition globale du tiers > 1 000 000)';
COMMENT ON COLUMN CREDIT_P3.DT_FIN_DIFF_AMORT IS 'P3C 22.22 - Date de fin du differe d''amortissement - alimentee par OPE_OPERATION.DT_FIN_MRTR de BTR';

--------------------------------------------------------------------------------
-- La DDR_ENVOI_TIERS est du SASDDR, pas du DDR : le schema est a
-- confirmer avant de decommenter. Elle ne se historise pas dans le HCRR
-- (le pack_histo_crr n a pas de HIS_DDR_ENVOI_TIERS).
--------------------------------------------------------------------------------
-- -- SASDDR.DDR_ENVOI_TIERS
-- ALTER TABLE SASDDR.DDR_ENVOI_TIERS ADD
-- (
--     DT_CHGT_IND_PRES_ARR   DATE,
--     DT_CHGT_IND_UTP        DATE
-- );
--
-- COMMENT ON COLUMN SASDDR.DDR_ENVOI_TIERS.DT_CHGT_IND_PRES_ARR IS 'C2 14.1.1 - Date de changement d''etat de l''indicateur de presence evenement de defaut Arrieres';
-- COMMENT ON COLUMN SASDDR.DDR_ENVOI_TIERS.DT_CHGT_IND_UTP IS 'C2 14.2.1 - Date de changement d''etat de l''indicateur de presence Unlikely to pay (UTP)';
--
COMMIT;
