--------------------------------------------------------------------------------
-- CAL-Version : 1.0                                                         --
--------------------------------------------------------------------------------
--------------------------------------------------------------------------------
-- Script        : 030_alter_table_MERCA.sql                                  --
-- Objet         : Colonnes MERCA du flux CRR ADAPTE - SFG PACT 4.5           --
--                                                                            --
-- Type          : Script ALTER TABLE Oracle                                  --
--------------------------------------------------------------------------------
-- Domaine       : RINT                                                       --
-- Application   : 030  - Declarations Des Risques                            --
--------------------------------------------------------------------------------
-- Creation      : le 23/12/2026 par KLx Risque                               --
--                                                                            --
-- Modifications                                                              --
-- -------------                                                              --
-- 23/12/2026 CUNHAVI : SFG PACT 4.5 V3.0 - 8 colonnes MERCA                  --
--                                                                            --
-- GENERE por gen_merca_pact45.py -- VERSAO 2026-12-23c                       --
-- NAO EDITAR A MAO: correr o gerador outra vez.                              --
--------------------------------------------------------------------------------

-- A A1_DEGRADE_GMBH e a tabela de integracao do ficheiro MERCA: e a unica dos
-- tres blocos do fluxo ADAPTE que poe 'A_MERCA' no campo 0.3.
--
-- As larguras batem com os RPAD que ja estao no spool, vazios.
--------------------------------------------------------------------------------

ALTER TABLE A1_DEGRADE_GMBH ADD
(
    IND_TIERS_CONNU   VARCHAR2(1) ,   -- A1 523, 1 car. -- NOME A CONFIRMAR: o SFG deixa-o em branco
    CD_TYPE_RISQUE    VARCHAR2(6) ,   -- A1 2.0, 6 car.
    REF_ID_TIERS_CORP VARCHAR2(2) ,   -- A1 86.2, 2 car.
    ID_TIERS_CORP     VARCHAR2(20),   -- A1 86.3, 20 car.
    CD_PROD_LIQ       VARCHAR2(12),   -- A1 500, 12 car. -- NOME A CONFIRMAR: o SFG deixa-o em branco
    DT_ENGAGEMENT     DATE        ,   -- A1 29, 8 car.
    DT_VAL_PRIS_EFF   DATE        ,   -- A1 30, 8 car.
    DT_MATURITE       DATE           -- A1 31, 8 car.
);

COMMENT ON COLUMN A1_DEGRADE_GMBH.IND_TIERS_CONNU IS 'A1 523';
COMMENT ON COLUMN A1_DEGRADE_GMBH.CD_TYPE_RISQUE IS 'A1 2.0 - do campo RISKTYPE do ficheiro MERCA (coluna AY)';
COMMENT ON COLUMN A1_DEGRADE_GMBH.REF_ID_TIERS_CORP IS 'A1 86.2 - do campo REFERENCEOFNATIONALID do ficheiro MERCA (coluna BA)';
COMMENT ON COLUMN A1_DEGRADE_GMBH.ID_TIERS_CORP IS 'A1 86.3 - do campo NATIONALID do ficheiro MERCA (coluna AZ)';
COMMENT ON COLUMN A1_DEGRADE_GMBH.CD_PROD_LIQ IS 'A1 500';
COMMENT ON COLUMN A1_DEGRADE_GMBH.DT_ENGAGEMENT IS 'A1 29 - do campo COMMITMENTDATE do ficheiro MERCA (coluna BD)';
COMMENT ON COLUMN A1_DEGRADE_GMBH.DT_VAL_PRIS_EFF IS 'A1 30 - do campo CONTRACTVALUEDATE do ficheiro MERCA (coluna BC)';
COMMENT ON COLUMN A1_DEGRADE_GMBH.DT_MATURITE IS 'A1 31 - do campo MATURITYDATE do ficheiro MERCA (coluna BB)';
COMMIT;

-- A CONFIRMAR COM A MOA
--   1. A1 31: o SFG diz CONTRACTVALUEDATE (coluna BC), o mesmo do
--      A1 30. A notice com mapeamento V2 diz MATURITYDATE, coluna BB.
--      Seguiu-se a notice.
--   2. Os nomes IND_TIERS_CONNU e CD_PROD_LIQ sao derivados: o SFG
--      deixa o COLUMN_NAME em branco nesses dois.
--   3. A1 500: sem valor na tabela, o spool vai buscar a
--      RE_PLANPRODUIT_LIQUIDITE pelo CD_TYPE_RISQUE. A
--      notice V2 da a regra mas chama-lhe provisoria.
--   4. A1 523: sai sempre N. Falta confirmar se a coluna e precisa.

