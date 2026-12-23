--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                         --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : 745_alter_table_PACT45_P1P2.sql                            --
-- Objet         : Colonnes nouvelles P1, P2, M1 - historisation              --
--                                                                            --
-- Type          : Script de modification de tables Oracle                    --
--------------------------------------------------------------------------------
-- Domaine       : RINT                                                       --
-- Application   : 745  - Historisation mensuelle du CRR                      --
--------------------------------------------------------------------------------
-- Creation      : le 23/12/2026 par KLx Risque                               --
--                                                                            --
-- Modifications                                                              --
-- -------------                                                              --
-- 23/12/2026 CUNHAVI : SFG PACT 4.5 - ajout colonnes P1, P2 et M1            --
--                                                                            --
-- GENERE por gen_p1p2_pact45.py -- VERSAO 2026-12-23b                        --
-- NAO EDITAR A MAO: correr o gerador outra vez.                              --
--------------------------------------------------------------------------------
-- NOME A CONFIRMAR = proposta nossa, a espera da MOA (pergunta A.1).
-- Correr ANTES do pack_alim_tab_envoi_crrv4.sql, que alimenta 24.22.1, 607,
-- 620 e M1 500. As de 22.222, 600, 601 e 602 ficam a NULL por agora.
--------------------------------------------------------------------------------

-- CRR.ENG_CORP_P1
ALTER TABLE CRR.ENG_CORP_P1 ADD
(
    IND_DIFF_AMORT  VARCHAR2(1),  -- P1 22.222
    IND_DERIV_COUV  VARCHAR2(1),  -- P1 24.22.1  NOME A CONFIRMAR
    IND_PRES_RECOUV VARCHAR2(1),  -- P1 600  NOME A CONFIRMAR
    CD_TYP_RECOUV   VARCHAR2(1),  -- P1 601  NOME A CONFIRMAR
    CD_STAT_RECOUV  VARCHAR2(1),  -- P1 602  NOME A CONFIRMAR
    IND_MULTI_FIN   VARCHAR2(1),  -- P1 607  NOME A CONFIRMAR
    IND_EXP_FINC    VARCHAR2(1)   -- P1 620  NOME A CONFIRMAR
);

COMMENT ON COLUMN CRR.ENG_CORP_P1.IND_DIFF_AMORT IS 'P1 22.222 - Indicateur differe d''amortissement';
COMMENT ON COLUMN CRR.ENG_CORP_P1.IND_DERIV_COUV IS 'P1 24.22.1 - Indicateur derive en couverture';
COMMENT ON COLUMN CRR.ENG_CORP_P1.IND_PRES_RECOUV IS 'P1 600 - Indicateur Presence de recouvrement';
COMMENT ON COLUMN CRR.ENG_CORP_P1.CD_TYP_RECOUV IS 'P1 601 - Type de recouvrement a l''amiable ou contentieux';
COMMENT ON COLUMN CRR.ENG_CORP_P1.CD_STAT_RECOUV IS 'P1 602 - Statut de recouvrement';
COMMENT ON COLUMN CRR.ENG_CORP_P1.IND_MULTI_FIN IS 'P1 607 - Indicateur de multi financement par plusieurs entites';
COMMENT ON COLUMN CRR.ENG_CORP_P1.IND_EXP_FINC IS 'P1 620 - Indicateur Exposition financee en devise locale';

-- CRR_2A.HIS_ENG_CORP_P1
ALTER TABLE CRR_2A.HIS_ENG_CORP_P1 ADD
(
    IND_DIFF_AMORT  VARCHAR2(1),  -- P1 22.222
    IND_DERIV_COUV  VARCHAR2(1),  -- P1 24.22.1  NOME A CONFIRMAR
    IND_PRES_RECOUV VARCHAR2(1),  -- P1 600  NOME A CONFIRMAR
    CD_TYP_RECOUV   VARCHAR2(1),  -- P1 601  NOME A CONFIRMAR
    CD_STAT_RECOUV  VARCHAR2(1),  -- P1 602  NOME A CONFIRMAR
    IND_MULTI_FIN   VARCHAR2(1),  -- P1 607  NOME A CONFIRMAR
    IND_EXP_FINC    VARCHAR2(1)   -- P1 620  NOME A CONFIRMAR
);

COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P1.IND_DIFF_AMORT IS 'P1 22.222 - Indicateur differe d''amortissement';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P1.IND_DERIV_COUV IS 'P1 24.22.1 - Indicateur derive en couverture';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P1.IND_PRES_RECOUV IS 'P1 600 - Indicateur Presence de recouvrement';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P1.CD_TYP_RECOUV IS 'P1 601 - Type de recouvrement a l''amiable ou contentieux';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P1.CD_STAT_RECOUV IS 'P1 602 - Statut de recouvrement';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P1.IND_MULTI_FIN IS 'P1 607 - Indicateur de multi financement par plusieurs entites';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P1.IND_EXP_FINC IS 'P1 620 - Indicateur Exposition financee en devise locale';

-- CRR_10A.HIS_ENG_CORP_P1
ALTER TABLE CRR_10A.HIS_ENG_CORP_P1 ADD
(
    IND_DIFF_AMORT  VARCHAR2(1),  -- P1 22.222
    IND_DERIV_COUV  VARCHAR2(1),  -- P1 24.22.1  NOME A CONFIRMAR
    IND_PRES_RECOUV VARCHAR2(1),  -- P1 600  NOME A CONFIRMAR
    CD_TYP_RECOUV   VARCHAR2(1),  -- P1 601  NOME A CONFIRMAR
    CD_STAT_RECOUV  VARCHAR2(1),  -- P1 602  NOME A CONFIRMAR
    IND_MULTI_FIN   VARCHAR2(1),  -- P1 607  NOME A CONFIRMAR
    IND_EXP_FINC    VARCHAR2(1)   -- P1 620  NOME A CONFIRMAR
);

COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P1.IND_DIFF_AMORT IS 'P1 22.222 - Indicateur differe d''amortissement';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P1.IND_DERIV_COUV IS 'P1 24.22.1 - Indicateur derive en couverture';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P1.IND_PRES_RECOUV IS 'P1 600 - Indicateur Presence de recouvrement';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P1.CD_TYP_RECOUV IS 'P1 601 - Type de recouvrement a l''amiable ou contentieux';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P1.CD_STAT_RECOUV IS 'P1 602 - Statut de recouvrement';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P1.IND_MULTI_FIN IS 'P1 607 - Indicateur de multi financement par plusieurs entites';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P1.IND_EXP_FINC IS 'P1 620 - Indicateur Exposition financee en devise locale';

-- CRR.ENG_CORP_P2
ALTER TABLE CRR.ENG_CORP_P2 ADD
(
    IND_DIFF_AMORT  VARCHAR2(1),  -- P2 22.222
    IND_PRES_RECOUV VARCHAR2(1),  -- P2 600  NOME A CONFIRMAR
    CD_TYP_RECOUV   VARCHAR2(1),  -- P2 601  NOME A CONFIRMAR
    CD_STAT_RECOUV  VARCHAR2(1),  -- P2 602  NOME A CONFIRMAR
    IND_MULTI_FIN   VARCHAR2(1),  -- P2 607  NOME A CONFIRMAR
    IND_EXP_FINC    VARCHAR2(1)   -- P2 620  NOME A CONFIRMAR
);

COMMENT ON COLUMN CRR.ENG_CORP_P2.IND_DIFF_AMORT IS 'P2 22.222 - Indicateur differe d''amortissement';
COMMENT ON COLUMN CRR.ENG_CORP_P2.IND_PRES_RECOUV IS 'P2 600 - Indicateur Presence de recouvrement';
COMMENT ON COLUMN CRR.ENG_CORP_P2.CD_TYP_RECOUV IS 'P2 601 - Type de recouvrement a l''amiable ou contentieux';
COMMENT ON COLUMN CRR.ENG_CORP_P2.CD_STAT_RECOUV IS 'P2 602 - Statut de recouvrement';
COMMENT ON COLUMN CRR.ENG_CORP_P2.IND_MULTI_FIN IS 'P2 607 - Indicateur de multi financement par plusieurs entites';
COMMENT ON COLUMN CRR.ENG_CORP_P2.IND_EXP_FINC IS 'P2 620 - Indicateur Exposition financee en devise locale';

-- CRR_2A.HIS_ENG_CORP_P2
ALTER TABLE CRR_2A.HIS_ENG_CORP_P2 ADD
(
    IND_DIFF_AMORT  VARCHAR2(1),  -- P2 22.222
    IND_PRES_RECOUV VARCHAR2(1),  -- P2 600  NOME A CONFIRMAR
    CD_TYP_RECOUV   VARCHAR2(1),  -- P2 601  NOME A CONFIRMAR
    CD_STAT_RECOUV  VARCHAR2(1),  -- P2 602  NOME A CONFIRMAR
    IND_MULTI_FIN   VARCHAR2(1),  -- P2 607  NOME A CONFIRMAR
    IND_EXP_FINC    VARCHAR2(1)   -- P2 620  NOME A CONFIRMAR
);

COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P2.IND_DIFF_AMORT IS 'P2 22.222 - Indicateur differe d''amortissement';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P2.IND_PRES_RECOUV IS 'P2 600 - Indicateur Presence de recouvrement';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P2.CD_TYP_RECOUV IS 'P2 601 - Type de recouvrement a l''amiable ou contentieux';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P2.CD_STAT_RECOUV IS 'P2 602 - Statut de recouvrement';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P2.IND_MULTI_FIN IS 'P2 607 - Indicateur de multi financement par plusieurs entites';
COMMENT ON COLUMN CRR_2A.HIS_ENG_CORP_P2.IND_EXP_FINC IS 'P2 620 - Indicateur Exposition financee en devise locale';

-- CRR_10A.HIS_ENG_CORP_P2
ALTER TABLE CRR_10A.HIS_ENG_CORP_P2 ADD
(
    IND_DIFF_AMORT  VARCHAR2(1),  -- P2 22.222
    IND_PRES_RECOUV VARCHAR2(1),  -- P2 600  NOME A CONFIRMAR
    CD_TYP_RECOUV   VARCHAR2(1),  -- P2 601  NOME A CONFIRMAR
    CD_STAT_RECOUV  VARCHAR2(1),  -- P2 602  NOME A CONFIRMAR
    IND_MULTI_FIN   VARCHAR2(1),  -- P2 607  NOME A CONFIRMAR
    IND_EXP_FINC    VARCHAR2(1)   -- P2 620  NOME A CONFIRMAR
);

COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P2.IND_DIFF_AMORT IS 'P2 22.222 - Indicateur differe d''amortissement';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P2.IND_PRES_RECOUV IS 'P2 600 - Indicateur Presence de recouvrement';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P2.CD_TYP_RECOUV IS 'P2 601 - Type de recouvrement a l''amiable ou contentieux';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P2.CD_STAT_RECOUV IS 'P2 602 - Statut de recouvrement';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P2.IND_MULTI_FIN IS 'P2 607 - Indicateur de multi financement par plusieurs entites';
COMMENT ON COLUMN CRR_10A.HIS_ENG_CORP_P2.IND_EXP_FINC IS 'P2 620 - Indicateur Exposition financee en devise locale';

-- CRR.SURETE_M1
ALTER TABLE CRR.SURETE_M1 ADD
(
    CD_PROD_LIQ VARCHAR2(12)  -- M1 500
);

COMMENT ON COLUMN CRR.SURETE_M1.CD_PROD_LIQ IS 'M1 500 - Plan Produit Liquidite';

-- CRR_2A.HIS_SURETE_M1
ALTER TABLE CRR_2A.HIS_SURETE_M1 ADD
(
    CD_PROD_LIQ VARCHAR2(12)  -- M1 500
);

COMMENT ON COLUMN CRR_2A.HIS_SURETE_M1.CD_PROD_LIQ IS 'M1 500 - Plan Produit Liquidite';

-- CRR_10A.HIS_SURETE_M1
ALTER TABLE CRR_10A.HIS_SURETE_M1 ADD
(
    CD_PROD_LIQ VARCHAR2(12)  -- M1 500
);

COMMENT ON COLUMN CRR_10A.HIS_SURETE_M1.CD_PROD_LIQ IS 'M1 500 - Plan Produit Liquidite';

COMMIT;
