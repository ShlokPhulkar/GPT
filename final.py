class extract:
    def __init__(self, tag_list_df, base_ip, username, password):
        self.tag_list_df = tag_list_df
        self.base_ip = base_ip
        self.username = username
        self.password = password
        self.auth = HTTPBasicAuth(username, password)
        self.feature_tag_mapping = {

    "LAB_CS_SSA_TR1": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_CORSE_SEED_SLURY_TRAIN_01_SSA",
    "LAB_CS_SSA_TR2": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_CORSE_SEED_SLURY_TRAIN_02_SSA",
    "LAB_CS_SSA_TR3": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_EXPN_CORSE_SEED_SLURY_TRAIN_03_SSA",
    "DCS_CSR_DEN_TR1_1A": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_CORS_SEED_TNK_TK335_101A/101B_DEN_1A",  
    "DCS_CSR_DEN_TR1_1B": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_CORS_SEED_TNK_TK335_101A/101B_DEN_1B",  
    "DCS_CSR_DEN_TR1_1C": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_CORS_SEED_TNK_TK335_101A/101B_DEN_1C",  
    "DCS_CSR_DEN_TR1_2A": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_CORS_SEED_TNK_TK335_101A/101B_DEN_2A",  
    "DCS_CSR_DEN_TR1_2B": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_CORS_SEED_TNK_TK335_101A/101B_DEN_2B",  
    "DCS_CSR_DEN_TR1_2C": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_CORS_SEED_TNK_TK335_101A/101B_DEN_2C",  
    "DCS_CSR_DEN_TR3_308A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_CORSE_SEED_RE_SLURY_TNK_TK335_308A_CORSE_SEED_PMP_DEN",  
    "DCS_CSR_DEN_TR3_308B_A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_CORSE_SEED_RE_SLURY_TNK_TK335_308B_CORSE_SEED_PMP_DEN_A",  
    "DCS_CSR_DEN_TR3_308B_B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_CORSE_SEED_RE_SLURY_TNK_TK335_308B_CORSE_SEED_PMP_DEN_B",  
    "DCS_FS_FLOW_TR1_A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_1_2_FINE_SEED_RE_SLURY_TNK_TK335_101A_PMP_SLURY_FL_PV",     
    "DCS_FS_FLOW_TR1_B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_1_2_FINE_SEED_RE_SLURY_TNK_TK335_101B_PMP_SLURY_FL_PV",     
    "DCS_FS_FLOW_TR3_A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_FINE_SEED_RE_SLURY_TNK_TK335_301_FINE_SEED_RE_SLURY_FL_A",
    "DCS_FS_FLOW_TR3_B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_FINE_SEED_RE_SLURY_TNK_TK335_301_FINE_SEED_RE_SLURY_FL_B",  
    "LAB_FS_SSA_TR1": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_FINE_SEED_FLTR_FD_TRAIN_01_SSA",
    "LAB_FS_SSA_TR2": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_FINE_SEED_FLTR_FD_TRAIN_02_SSA",
    "LAB_FS_SSA_TR3": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_EXPN_FINE_SEED_FLTR_TRAIN_03_SSA",
    "LAB_AGGLO_AC_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_WA_AGGL_TRAIN_01_A_C",
    "LAB_AGGLO_AC_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_WA_AGGL_TRAIN_02_A_C",
    "LAB_AGGLO_AC_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_WA_EXPN_AGGL_TRAIN_03_A_C",
    "LAB_CS_AC_TR1": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_CORSE_SEED_SLURY_TRAIN_01_A_C",
    "LAB_CS_AC_TR2": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_CORSE_SEED_SLURY_TRAIN_02_A_C",
    "LAB_CS_AC_TR3": "HIL_AL_UTKL_LAB_WA_SEED_PREP_IN_PROC_WA_EXPN_CORSE_SEED_SLURY_TRAIN_03_A_C",
    "LAB_AGGLO_SSA_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_AGGL_TRAIN_01_SSA",
    "LAB_AGGLO_SSA_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_AGGL_TRAIN_02_SSA",
    "LAB_AGGLO_SSA_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_AGGL_TRAIN_03_SSA",
    "LAB_PGL_NA2CO3": "HIL_AL_UTKL_LAB_RA_SECRTY_FLTRN_IN_PROC_RA_FLTRAT_PGL_TNK_FLTRAT_TNK_PGL_NA2CO3",
    "LAB_PGL_AC": "HIL_AL_UTKL_LAB_RA_SECRTY_FLTRN_IN_PROC_RA_FLTRAT_PGL_TNK_FLTRAT_TNK_PGL_A_C",
    "LAB_PGL_CS": "HIL_AL_UTKL_LAB_RA_SECRTY_FLTRN_IN_PROC_RA_FLTRAT_PGL_TNK_FLTRAT_TNK_PGL_C_S",    
    "DCS_TR1_TK332_103_LEAD_TEMP": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_PPT_GWRTH_TNK_TK332_103_LEAD_TEMP",
    "DCS_TR1_TK332_202_LEAD_TEMP_A": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_1_2_PPT_GWRTH_TNK_TK332_202_LEAD_TEMP_A",
    "DCS_TR3_TK332_307_TEMP": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_3_PPT_GWRTH_TNK_TK332_307_TEMP",
    "DCS_TR3_TK332_308_TEMP": "HIL_AL_UTKL_REF_WA_PPT_TRAIN_3_PPT_GWRTH_TNK_TK332_308_TEMP",
    "TR01_CGM_DOSING_START": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_01_CGM_DOSNG_STRT_TIME",
    "TR01_CGM_DOSING_END": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_01_CGM_DOSNG_END_TIME",
    "TR02_CGM_DOSING_START": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_02_CGM_DOSNG_STRT_TIME",
    "TR02_CGM_DOSING_END": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_02_CGM_DOSNG_END_TIME",
    "TR03_CGM_DOSING_START": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_03_CGM_DOSNG_STRT_TIME",
    "TR03_CGM_DOSING_END": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_03_CGM_DOSNG_END_TIME",
    "TR01_VIB_MILL_START": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_01_VIB_MILL_STRT_TIME",
    "TR01_VIB_MILL_END": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_01_VIB_MILL_END_TIME",
    "TR02_VIB_MILL_START": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_02_VIB_MILL_STRT_TIME",
    "TR02_VIB_MILL_END": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_02_VIB_MILL_END_TIME",
    "TR03_VIB_MILL_START": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_03_VIB_MILL_STRT_TIME",
    "TR03_VIB_MILL_END": "HIL_AL_REF_RA_BX_GRD_MNUL_ENTRY_PROCES_OVR_TR_03_VIB_MILL_END_TIME",
    "DCS_CSR_FLOW_TR1_A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_1_CORSE_SEED_RE_SLURY_TNK_TK335_108A_PMP_FL_A",  
    "DCS_CSR_FLOW_TR1_B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_1_CORSE_SEED_RE_SLURY_TNK_TK335_108A_PMP_FL_B",  
    "DCS_CSR_FLOW_TR1_C": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_1_CORSE_SEED_RE_SLURY_TNK_TK335_108A_PMP_FL_C",  
    "DCS_CSR_FLOW_TR2_A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_2_CORSE_SEED_RE_SLURY_TNK_TK335_208A_CORSE_SEED_RE_SLURY_PMP_FL_A",  
    "DCS_CSR_FLOW_TR2_B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_2_CORSE_SEED_RE_SLURY_TNK_TK335_208A_CORSE_SEED_RE_SLURY_PMP_FL_B",  
    "DCS_CSR_FLOW_TR2_C": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_2_CORSE_SEED_RE_SLURY_TNK_TK335_208A_CORSE_SEED_RE_SLURY_PMP_FL_C",  
    "DCS_CSR_FLOW_TR3_A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_CORSE_SEED_RE_SLURY_TNK_TK335_308A_CORSE_SEED_RE_SLURY_PMP_FL_A",
    "DCS_CSR_FLOW_TR3_B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_CORSE_SEED_RE_SLURY_TNK_TK335_308A_CORSE_SEED_RE_SLURY_PMP_FL_B",  
    "DCS_CSR_FLOW_TR3_C": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_CORSE_SEED_RE_SLURY_TNK_TK335_308A_CORSE_SEED_RE_SLURY_PMP_FL_C",  
    "LAB_2ND_GROWTH_N15_PREV_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01_PREV",
    "LAB_2ND_GROWTH_N15_PREV_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01_PREV", 
    "LAB_2ND_GROWTH_N15_PREV_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01_PREV",
    "LAB_2ND_GROWTH_N15_ACTUAL_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01?21738",
    "LAB_2ND_GROWTH_N15_ACTUAL_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01?21739",
    "LAB_2ND_GROWTH_N15_ACTUAL_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01?21740",
    "IN_PROC_ACCUSIZER_N15_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_AGGL_TRAIN_01_SIZE_01",
    "IN_PROC_ACCUSIZER_N15_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_AGGL_TRAIN_02_SIZE_01",
    "IN_PROC_ACCUSIZER_N15_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_AGGL_TRAIN_03_SIZE_01",
    "TR01_N_1_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR01_PSDM_CALC_N_1.5_PRED",
    "TR01_N_2_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR01_PSDM_CALC_N_2.5_PRED",
    "TR02_N_1_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR02_PSDM_CALC_N_1.5_PRED",
    "TR02_N_2_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR02_PSDM_CALC_N_2.5_PRED",
    "TR03_N_1_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CALC_N_1.5_PRED",
    "TR03_N_2_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CALC_N_2.5_PRED",
    "TR01_AGGL_STOPPAGE_START": "HIL_AL_UTKL_REF_MNUL_ENTRY_PROCES_OVR_TR_01_AGLO_STOPAGE_STRT_TIME",
    "TR02_AGGL_STOPPAGE_START": "HIL_AL_UTKL_REF_MNUL_ENTRY_PROCES_OVR_TR_02_AGLO_STOPAGE_STRT_TIME",
    "TR03_AGGL_STOPPAGE_START": "HIL_AL_UTKL_REF_MNUL_ENTRY_PROCES_OVR_TR_03_AGLO_STOPAGE_STRT_TIME",
    "TR01_AGGL_STOPPAGE_END": "HIL_AL_UTKL_REF_MNUL_ENTRY_PROCES_OVR_TR_01_AGLO_STOPAGE_END_TIME",
    "TR02_AGGL_STOPPAGE_END": "HIL_AL_UTKL_REF_MNUL_ENTRY_PROCES_OVR_TR_02_AGLO_STOPAGE_END_TIME",
    "TR03_AGGL_STOPPAGE_END": "HIL_AL_UTKL_REF_MNUL_ENTRY_PROCES_OVR_TR_03_AGLO_STOPAGE_END_TIME",
    "DCS_FS_DENSITY_TR1_101A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_1_2_FINE_SEED_RE_SLURY_TNK_TK335_101A_FINE_SEED_SLURY_DEN",
    "DCS_FS_DENSITY_TR1_101B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_1_2_FINE_SEED_RE_SLURY_TNK_TK335_101B_FINE_SEED_SLURY_DEN",
    "DCS_FS_DENSITY_TR3_301A": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_FINE_SEED_RE_SLURY_TNK_TK335_301_FINE_SEED_RE_SLURY_PMP_DEN_A",
    "DCS_FS_DENSITY_TR3_301B": "HIL_AL_UTKL_REF_WA_SEED_PREP_TRAIN_3_FINE_SEED_RE_SLURY_TNK_TK335_301_FINE_SEED_RE_SLURY_PMP_DEN_B",
    "TR01_N_1_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR01_PSDM_CALC_N_1.5_PRED",
    "TR02_N_1_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR02_PSDM_CALC_N_1.5_PRED",
    "TR03_N_1_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CALC_N_1.5_PRED",
    "TR01_N_2_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR01_PSDM_CALC_N_2.5_PRED",
    "TR02_N_2_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR02_PSDM_CALC_N_2.5_PRED",
    "TR03_N_2_5_PREDICTION": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CALC_N_2.5_PRED",
    "TR01_N_10_PREDICTION": "HIL_AL_UTKL_REF_WA_TR01_PSDM_CALC_N_10_PRED",
    "TR02_N_10_PREDICTION": "HIL_AL_UTKL_REF_WA_TR02_PSDM_CALC_N_10_PRED",
    "TR03_N_10_PREDICTION": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CALC_N_10_PRED",
    "TR01_N_45_PREDICTION": "HIL_AL_UTKL_REF_WA_TR01_PSDM_CALC_N_45_PRED",
    "TR02_N_45_PREDICTION": "HIL_AL_UTKL_REF_WA_TR02_PSDM_CALC_N_45_PRED",
    "TR03_N_45_PREDICTION": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CALC_N_45_PRED",
    "LAB_2ND_GROWTH_N15_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01_PREV",
    "LAB_2ND_GROWTH_N15_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01_PREV", 
    "LAB_2ND_GROWTH_N15_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01_PREV",
    "CSR_DEN_TRAIN_1": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CSR_DEN_1",
    "CSR_DEN_TRAIN_2": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CSR_DEN_2",
    "CSR_DEN_TRAIN_3": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CSR_DEN_3",
    "CSR_FLOW_TRAIN_1": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CSR_FLOW_1",
    "CSR_FLOW_TRAIN_2": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CSR_FLOW_2",
    "CSR_FLOW_TRAIN_3": "HIL_AL_UTKL_REF_WA_TR03_PSDM_CSR_FLOW_3",
    "FS_DEN_TRAIN_1": "HIL_AL_UTKL_REF_WA_TR03_PSDM_FS_DEN_TRAIN_1",
    "FS_DEN_TRAIN_2": "HIL_AL_UTKL_REF_WA_TR03_PSDM_FS_DEN_TRAIN_2",
    "FS_DEN_TRAIN_3": "HIL_AL_UTKL_REF_WA_TR03_PSDM_FS_DEN_TRAIN_3",
    "FS_FLOW_TRAIN_1": "HIL_AL_UTKL_REF_WA_TR03_PSDM_FS_FLOW_TRAIN_1",
    "FS_FLOW_TRAIN_2": "HIL_AL_UTKL_REF_WA_TR03_PSDM_FS_FLOW_TRAIN_2",
    "FS_FLOW_TRAIN_3": "HIL_AL_UTKL_REF_WA_TR03_PSDM_FS_FLOW_TRAIN_3",
    "LEAD_GROWTH_TEMP_TRAIN_1": "HIL_AL_UTKL_REF_WA_TR03_PSDM_LEAD_GROWTH_TEMP_TRAIN_1",
    "LEAD_GROWTH_TEMP_TRAIN_2": "HIL_AL_UTKL_REF_WA_TR03_PSDM_LEAD_GROWTH_TEMP_TRAIN_2",
    "LEAD_GROWTH_TEMP_TRAIN_3": "HIL_AL_UTKL_REF_WA_TR03_PSDM_LEAD_GROWTH_TEMP_TRAIN_3",
    "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01?21738",
    "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01?21739",
    "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01?21740",
    "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01_PREV": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01_PREV",
    "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01_PREV": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01_PREV",
    "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01_PREV": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01_PREV",
    "N_2_5_ACTUAL_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_02",
    "N_2_5_ACTUAL_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_02", 
    "N_2_5_ACTUAL_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_02",
    "N_10_ACTUAL_TR1": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_04",
    "N_10_ACTUAL_TR2": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_04", 
    "N_10_ACTUAL_TR3": "HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_04",
}
        self.models = {}
        self.attr_id_map = {}
        self.historical_attr_id_map = {}

    def post_predictions_to_api(self, predictions_dict):
        """Post model outputs to PI Web API"""
        # Map prediction keys to correct tag names for posting
        prediction_tag_map = {
            "N_1_5_Train_1": "TR01_N_1_5_PREDICTION",
            "N_1_5_Train_2": "TR02_N_1_5_PREDICTION",
            "N_1_5_Train_3": "TR03_N_1_5_PREDICTION",
            "N_2_5_Train_1": "TR01_N_2_5_PREDICTION",
            "N_2_5_Train_2": "TR02_N_2_5_PREDICTION",
            "N_2_5_Train_3": "TR03_N_2_5_PREDICTION",
            "N_10_Train_1": "TR01_N_10_PREDICTION",
            "N_10_Train_2": "TR02_N_10_PREDICTION",
            "N_10_Train_3": "TR03_N_10_PREDICTION",
            "Micron_45_Train_1": "TR01_N_45_PREDICTION",
            "Micron_45_Train_2": "TR02_N_45_PREDICTION",
            "Micron_45_Train_3": "TR03_N_45_PREDICTION",
        }
        for pred_name, value in predictions_dict.items():
            try:
                tag_key = prediction_tag_map.get(pred_name)
                if not tag_key:
                    print(f"Prediction key not mapped: {pred_name}")
                    continue
                tag_name = self.feature_tag_mapping.get(tag_key)
                if tag_name:
                    row = self.tag_list_df[self.tag_list_df['Tag'].str.strip() == tag_name.strip()]
                    if not row.empty:
                        base_url = row.iloc[0]['Value'].replace("localhost", self.base_ip).strip()
                        if "/piwebapi/" in base_url.lower():
                            base_url = base_url.replace("/piwebapi/", "/PIWEBAPI/")
                        payload = {
                            "Value": float(value),
                            "Timestamp": datetime.now().isoformat()
                        }
                        response = requests.post(
                            base_url,
                            data=json.dumps(payload),
                            headers={"Content-Type": "application/json"},
                            auth=self.auth,
                            verify=False,
                            timeout=30
                        )
                        if response.status_code in [200, 201, 202, 204]:
                            print(f"Successfully posted {pred_name}: {value}")
                        else:
                            print(f"Failed to post {pred_name}. Status: {response.status_code}")
                    else:
                        print(f"Tag not found in CSV for {pred_name} (mapped to {tag_key})")
                else:
                    print(f"Tag mapping not found for {tag_key}")
            except requests.exceptions.RequestException as e:
                print(f"Error posting {pred_name}: {e}")

    def is_system_error_response(self, value):
        if value is None:
            return True
        
        # Check for system error responses
        if isinstance(value, dict):
            # Check for 'Good' flag - if False, data is bad
            if 'Good' in value and not value['Good']:
                return True
            # Check for system error indicators in the dictionary
            if 'Name' in value and isinstance(value['Name'], str):
                error_names = ['Scan Off', 'Pt Created', 'I/O timeout', 'Bad', 'Uncertain', 'No Data']
                if any(error_name.lower() in value['Name'].lower() for error_name in error_names):
                    return True
            # Check for system error values
            if 'Value' in value and isinstance(value['Value'], (int, float)):
                # Common system error codes
                error_codes = [238, 253, 255, -999, -1]
                if value['Value'] in error_codes:
                    return True
            # Check for IsSystem flag
            if value.get('IsSystem', False):
                return True
        
        # Check for string error messages
        if isinstance(value, str):
            error_strings = ['scan off', 'pt created', 'i/o timeout', 'bad', 'uncertain', 'no data', 'error']
            if any(error_str in value.lower() for error_str in error_strings):
                return True
        
        return False

    def fetch_all_feature_values(self):
        batch_payload = self.build_pi_batch_payload()
        batch_response = self.send_pi_batch_request(batch_payload)
        if batch_response is not None:
            return self.parse_batch_response(batch_response)
        else:
            return {attr: 0 for attr in self.feature_tag_mapping.keys()}

    def fetch_historical_feature_values(self, minutes_ago=1):
        """Fetch historical tag values"""
        try:
            batch_payload = self.build_historical_batch_payload(minutes_ago)
            batch_response = self.send_pi_batch_request(batch_payload)
            if batch_response is not None:
                historical_values = self.parse_historical_batch_response(batch_response)
                # Ensure all attributes have a value
                for attr in self.feature_tag_mapping.keys():
                    if attr not in historical_values:
                        historical_values[attr] = 0
                        print(f"{attr}: Historical value not found, using 0")
                return historical_values
            else:
                print(f"Historical batch request failed for {minutes_ago} minute(s) ago, using default values of 0")
                return {attr: 0 for attr in self.feature_tag_mapping.keys()}
        except Exception as e:
            print(f"Error fetching historical values: {e}")
            return {attr: 0 for attr in self.feature_tag_mapping.keys()}

    def fetch_n25_historical_data_for_lags(self, lags=[3, 4, 5, 6, 7]):
        from datetime import timedelta
        current_time = datetime.now()
        lag_data = {}

        for lag in lags:
            start_time = current_time - timedelta(days=lag)
            end_time = start_time - timedelta(days=1)
            for train_no in [1, 2, 3]:
                try:
                    tag_name = f"N_2_5_ACTUAL_TR{train_no}"
                    pi_tag = self.feature_tag_mapping.get(tag_name)
                    if not pi_tag:
                        # print(f"  Train {train_no}: Tag mapping not found for {tag_name}")
                        lag_data[f"N_2_5_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                        continue
                    row = self.tag_list_df[self.tag_list_df['Tag'].str.strip() == pi_tag.strip()]
                    if row.empty:
                        # print(f"  Train {train_no}: Tag not found in CSV: {pi_tag}")
                        lag_data[f"N_2_5_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                        continue
                    base_url = row.iloc[0]['Value'].replace("localhost", self.base_ip).strip()
                    if "/piwebapi/" in base_url.lower():
                        base_url = base_url.replace("/piwebapi/", "/PIWEBAPI/")
                    if "/value" in base_url:
                        base_url = base_url.replace("/value", "")
                    start_time_str = start_time.strftime("%Y-%m-%dT%H:%M:%SZ")
                    end_time_str = end_time.strftime("%Y-%m-%dT%H:%M:%SZ")
                    interpolated_url = f"{base_url}/interpolated?startTime={end_time_str}&endTime={start_time_str}&interval=1h"
                    recorded_url = f"{base_url}/recorded?startTime={end_time_str}&endTime={start_time_str}"
                    # print(f"  Train {train_no}: Trying interpolated endpoint...")  # <-- REMOVE or COMMENT THIS
                    response = requests.get(
                        interpolated_url,
                        auth=self.auth,
                        verify=False,
                        timeout=30
                    )
                    if response.status_code != 200:
                        # print(f"  Train {train_no}: Interpolated failed, trying recorded endpoint...")  # <-- REMOVE or COMMENT THIS
                        response = requests.get(
                            recorded_url,
                            auth=self.auth,
                            verify=False,
                            timeout=30
                        )
                    if response.status_code == 200:
                        data = response.json()
                        if 'Items' in data and len(data['Items']) > 0:
                            values = []
                            for item in data['Items']:
                                if 'Value' in item and item['Value'] is not None:
                                    try:
                                        value = float(item['Value'])
                                        if not pd.isna(value) and value != 0:
                                            values.append(value)
                                    except (ValueError, TypeError):
                                        continue
                            if values:
                                mean_value = sum(values) / len(values)
                                lag_data[f"N_2_5_ACTUAL_TR{train_no}_lag_{lag}"] = mean_value
                                # print(f"  Train {train_no}: Mean N(2.5) = {mean_value} (from {len(values)} data points)")  # <-- REMOVE or COMMENT THIS
                            else:
                                # print(f"  Train {train_no}: No valid data points in time window")  # <-- REMOVE or COMMENT THIS
                                lag_data[f"N_2_5_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                        else:
                            # print(f"  Train {train_no}: No data in time window")  # <-- REMOVE or COMMENT THIS
                            lag_data[f"N_2_5_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                    else:
                        # print(f"  Train {train_no}: HTTP {response.status_code} - {response.text}")  # <-- REMOVE or COMMENT THIS
                        lag_data[f"N_2_5_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                except Exception as e:
                    # print(f"  Train {train_no}: Exception - {e}")  # <-- REMOVE or COMMENT THIS
                    lag_data[f"N_2_5_ACTUAL_TR{train_no}_lag_{lag}"] = 0
        return lag_data

    def fetch_n10_historical_data_for_lags(self, lags=[15, 16, 17, 18, 19, 20, 21, 22, 23]):
        from datetime import datetime, timedelta
        import pandas as pd
        current_time = datetime.now()
        lag_data = {}

        for lag in lags:
            start_time = current_time - timedelta(days=lag)
            end_time = start_time - timedelta(days=1)
            for train_no in [1, 2, 3]:
                try:
                    tag_name = f"N_10_ACTUAL_TR{train_no}"
                    pi_tag = self.feature_tag_mapping.get(tag_name)
                    if not pi_tag:
                        lag_data[f"N_10_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                        continue
                    row = self.tag_list_df[self.tag_list_df['Tag'].str.strip() == pi_tag.strip()]
                    if row.empty:
                        lag_data[f"N_10_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                        continue
                    base_url = row.iloc[0]['Value'].replace("localhost", self.base_ip).strip()
                    if "/piwebapi/" in base_url.lower():
                        base_url = base_url.replace("/piwebapi/", "/PIWEBAPI/")
                    if "/value" in base_url:
                        base_url = base_url.replace("/value", "")
                    start_time_str = start_time.strftime("%Y-%m-%dT%H:%M:%SZ")
                    end_time_str = end_time.strftime("%Y-%m-%dT%H:%M:%SZ")
                    interpolated_url = f"{base_url}/interpolated?startTime={end_time_str}&endTime={start_time_str}&interval=1h"
                    recorded_url = f"{base_url}/recorded?startTime={end_time_str}&endTime={start_time_str}"
                    # print(f"  Train {train_no}: Trying interpolated endpoint...")  # <-- REMOVE or COMMENT THIS
                    response = requests.get(
                        interpolated_url,
                        auth=self.auth,
                        verify=False,
                        timeout=30
                    )
                    if response.status_code != 200:
                        response = requests.get(
                            recorded_url,
                            auth=self.auth,
                            verify=False,
                            timeout=30
                        )
                    if response.status_code == 200:
                        data = response.json()
                        if 'Items' in data and len(data['Items']) > 0:
                            values = []
                            for item in data['Items']:
                                if 'Value' in item and item['Value'] is not None:
                                    try:
                                        value = float(item['Value'])
                                        if not pd.isna(value) and value != 0:
                                            values.append(value)
                                    except (ValueError, TypeError):
                                        continue
                        if values:
                            mean_value = sum(values) / len(values)
                            lag_data[f"N_10_ACTUAL_TR{train_no}_lag_{lag}"] = mean_value
                            # print(f"  Train {train_no}: Mean N(2.5) = {mean_value} (from {len(values)} data points)")  # <-- REMOVE or COMMENT THIS
                        else:
                            lag_data[f"N_10_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                    else:
                        lag_data[f"N_10_ACTUAL_TR{train_no}_lag_{lag}"] = 0
                except Exception as e:
                    lag_data[f"N_10_ACTUAL_TR{train_no}_lag_{lag}"] = 0
        return lag_data

    # Helper methods that would be needed for the above methods to work
    def build_pi_batch_payload(self):
        """Build a PI Web API batch request payload"""
        batch_payload = {}
        self.attr_id_map = {}
        missing_tags = []
        
        def normalize_url(url, base_ip):
            """Normalize URL with correct IP and PIWEBAPI case"""
            url = url.replace("localhost", base_ip).strip()
            if "/piwebapi/" in url.lower():
                url = url.replace("/piwebapi/", "/PIWEBAPI/")
            return url
        
        def build_resource_url(base_url):
            """Build the resource URL with proper /value endpoint"""
            if "/value" in base_url:
                return base_url  # Already has /value
            return f"{base_url}/value"  # Add /value
        
        def create_batch_request(resource_url):
            """Create a batch request entry"""
            return {
                "Method": "GET",
                "Resource": resource_url,
                "Headers": {"Cache-Control": "no-cache"}
            }
        
        # Process each feature tag mapping
        for id_counter, (attr_name, tag_name) in enumerate(self.feature_tag_mapping.items(), 1):
            # Find matching tag in tag_list_df
            row = self.tag_list_df[self.tag_list_df['Tag'].str.strip() == tag_name.strip()]
            
            if not row.empty:
                # Get and normalize the base URL
                base_url = normalize_url(row.iloc[0]['Value'], self.base_ip)
                resource_url = build_resource_url(base_url)
                
                # Add to batch payload
                batch_payload[str(id_counter)] = create_batch_request(resource_url)
                self.attr_id_map[str(id_counter)] = f"{attr_name}_latest"
            else:
                missing_tags.append(tag_name)
        
        return batch_payload

    def build_historical_batch_payload(self, minutes_ago=1):
        """Build a PI Web API batch request payload for historical data"""
        from datetime import datetime, timedelta
        
        batch_payload = {}
        id_counter = 1
        self.historical_attr_id_map = {}
        missing_tags = []
        
        # Calculate the timestamp for X minutes ago
        target_time = datetime.now() - timedelta(minutes=minutes_ago)
        target_time_str = target_time.strftime("%Y-%m-%dT%H:%M:%SZ")
        
        for attr_name, tag_name in self.feature_tag_mapping.items():
            row = self.tag_list_df[self.tag_list_df['Tag'].str.strip() == tag_name.strip()]
            if not row.empty:
                base_url = row.iloc[0]['Value'].replace("localhost", self.base_ip).strip()
                
                # Ensure the URL uses the correct case for PIWEBAPI
                if "/piwebapi/" in base_url.lower():
                    base_url = base_url.replace("/piwebapi/", "/PIWEBAPI/")
                
                # Remove /value if present to get base URL
                if "/value" in base_url:
                    base_url = base_url.replace("/value", "")
                
                # Add request for historical value at specific time
                historical_url = f"{base_url}/value?time={target_time_str}"
                batch_payload[str(id_counter)] = {
                    "Method": "GET",
                    "Resource": historical_url,
                    "Headers": {"Cache-Control": "no-cache"}
                }
                self.historical_attr_id_map[str(id_counter)] = f"{attr_name}_historical"
                id_counter += 1
                
            else:
                missing_tags.append(tag_name)
        
        return batch_payload

    def send_pi_batch_request(self, batch_payload):
        """Send the batch request to PI Web API"""
        # Try both uppercase and lowercase versions
        batch_urls = [
            f"https://{self.base_ip}/PIWEBAPI/batch",
            f"https://{self.base_ip}/piwebapi/batch"
        ]
        
        for batch_url in batch_urls:
            try:
                response = requests.post(
                    batch_url,
                    data=json.dumps(batch_payload),
                    headers={"Content-Type": "application/json"},
                    auth=self.auth,
                    verify=False,
                    timeout=30  # Add timeout
                )
                if response.status_code in [200, 207]:
                    return response.json()
                else:
                    continue
            except requests.exceptions.ConnectionError as e:
                print(f"Connection Error for {batch_url}: {e}")
                continue
            except requests.exceptions.Timeout as e:
                print(f"Timeout Error for {batch_url}: {e}")
                continue
            except Exception as e:
                print(f"Unexpected error for {batch_url}: {e}")
                continue

    def parse_batch_response(self, batch_response):
        """Parse batch response and extract feature values"""
        feature_values = {}
        latest_values = {}
        errors = []
        
        # First pass: extract latest values only
        for batch_id, result in batch_response.items():
            attr_name = self.attr_id_map.get(batch_id)
            if attr_name is not None:
                if result.get('Status') == 200:
                    content = result['Content']
                    
                    # Extract value from /value endpoint
                    if isinstance(content, dict) and 'Value' in content:
                        value = content['Value']
                    else:
                        value = content
                    
                    # Check if the value is a system error response
                    if self.is_system_error_response(value):
                        value = None  # Mark as invalid, do not print anything
                    
                    # Store in latest values dictionary
                    if attr_name.endswith('_latest'):
                        base_attr = attr_name.replace('_latest', '')
                        latest_values[base_attr] = value
                        
                else:
                    # Suppress HTTP error messages
                    if attr_name.endswith('_latest'):
                        base_attr = attr_name.replace('_latest', '')
                        latest_values[base_attr] = None
            else:
                # Suppress unknown batch ID print
                pass
        
        # Second pass: use latest values only
        for attr_name in self.feature_tag_mapping.keys():
            latest_val = latest_values.get(attr_name)
            
            # Use latest value if available and valid
            if latest_val is not None and not self.is_system_error_response(latest_val):
                feature_values[attr_name] = latest_val
                # print(f"{attr_name}: Using latest value: {latest_val}")  # Commented out
            else:
                # Latest value failed, use 0
                feature_values[attr_name] = 0
                # print(f"{attr_name}: Latest value failed, using 0")  # Commented out
        
        return feature_values

    def parse_historical_batch_response(self, batch_response):
        """Parse historical batch response and extract feature values"""
        feature_values = {}
        historical_values = {}
        errors = []
        
        # First pass: extract historical values
        for batch_id, result in batch_response.items():
            attr_name = self.historical_attr_id_map.get(batch_id)
            if attr_name is not None:
                if result.get('Status') == 200:
                    content = result['Content']
                    
                    # Extract value from historical endpoint
                    if isinstance(content, dict) and 'Value' in content:
                        value = content['Value']
                    else:
                        value = content
                    
                    # Check if the value is a system error response
                    if self.is_system_error_response(value):
                        value = None  # Mark as invalid
                    
                    # Store in historical values dictionary
                    if attr_name.endswith('_historical'):
                        base_attr = attr_name.replace('_historical', '')
                        historical_values[base_attr] = value
                        
                else:
                    # Suppress HTTP error messages
                    if attr_name.endswith('_historical'):
                        base_attr = attr_name.replace('_historical', '')
                        historical_values[base_attr] = None
        
        # Second pass: use historical values
        for attr_name in self.feature_tag_mapping.keys():
            historical_val = historical_values.get(attr_name)
            
            # Use historical value if available and valid
            if historical_val is not None and not self.is_system_error_response(historical_val):
                feature_values[attr_name] = historical_val
                # print(f"{attr_name}: Historical value: {historical_val}")
            else:
                # Historical value failed, use 0
                feature_values[attr_name] = 0
                # print(f"{attr_name}: Historical value failed, using 0")
        
        return feature_values


class transform:
    def __init__(self, feature_tag_mapping):
        """Constructor for transform class"""
        self.feature_tag_mapping = feature_tag_mapping
        self.required_columns = list(self.feature_tag_mapping.keys())

    def safe_parse_datetime(self, val):
        """Handle the missing values and values related to datetime"""
        try:
            if pd.isna(val) or val is None or val == 0:
                return None
            if isinstance(val, datetime):
                return val
            return pd.to_datetime(val)
        except Exception:
            return None

    def _check_process_active(self, row, train_no, process_type, active_value=None, inactive_value=0, inverted_logic=False):
        """Base logic for active state"""
        try:
            # Construct tag names based on process type
            start_tag = f'TR0{train_no}_{process_type}_START'
            end_tag = f'TR0{train_no}_{process_type}_END'
            
            # Get start and end values
            start_val = row.get(start_tag)
            end_val = row.get(end_tag)
            
            # Check if start value is valid (not 0 or None)
            if start_val == 0 or start_val is None:
                return inactive_value if not inverted_logic else active_value
            
            # Parse timestamps
            start = self.safe_parse_datetime(start_val)
            end = self.safe_parse_datetime(end_val)
            
            # Determine if process is active
            is_active = start and (not end or start > end)
            
            # Apply inverted logic if needed
            if inverted_logic:
                is_active = not is_active
            
            # Return appropriate value
            if is_active:
                if active_value is not None:
                    return active_value
                else:
                    # For CGM dosing, get the dosing value from row
                    if process_type == 'CGM_DOSING':
                        return row.get(f'TR0{train_no}_CGM_DOSING_VALUE', 1)
                    else:
                        return 1  # Default active value
            else:
                return inactive_value
                
        except Exception:
            return inactive_value if not inverted_logic else active_value

    def compute_vib_active(self, row, train_no):
        """Vibrating mill state logic"""
        return self._check_process_active(
            row, train_no, 'VIB_MILL', 
            active_value=1, inactive_value=0
        )

    def compute_cgm(self, row, train_no):
        """CGM dosing logic"""
        return self._check_process_active(
            row, train_no, 'CGM_DOSING', 
            active_value=None, inactive_value=0  # active_value=None means use row value
        )

    def compute_agglo_state(self, row, train_no):
        """Agglomerator stoppage logic"""
        return self._check_process_active(
            row, train_no, 'AGGL_STOPPAGE', 
            active_value=0, inactive_value=1, inverted_logic=True
        )

    def calculate_csr_density_for_trains(self, df, cutoff=1.5):
        """Calculate CSR density for trains"""
        train_pump_columns = {
            "Train1": ["DCS_CSR_DEN_TR1_1A", "DCS_CSR_DEN_TR1_1B", "DCS_CSR_DEN_TR1_1C"],
            "Train2": ["DCS_CSR_DEN_TR1_2A", "DCS_CSR_DEN_TR1_2B", "DCS_CSR_DEN_TR1_2C"],
            "Train3": ["DCS_CSR_DEN_TR3_308A", "DCS_CSR_DEN_TR3_308B_A", "DCS_CSR_DEN_TR3_308B_B"],
        }
        for train, pump_cols in train_pump_columns.items():
            csr_density_list = df[pump_cols].values.tolist()
            densities = []
            for row in csr_density_list:
                # Filter out None, NaN, 0, and values below cutoff
                temp_list = [x for x in row if pd.notna(x) and x is not None and x != 0 and x > cutoff]
                if len(temp_list) == 0:
                    densities.append(0)
                else:
                    densities.append(np.mean(temp_list))
            df[f"{train}_CSR_Density"] = densities
        return df

    def calculate_csr_flow_for_trains(self, df, cutoff=400):
        """Calculate CSR flow for trains"""
        df["Train1_CSR_Flow"] = df[["DCS_CSR_FLOW_TR1_A", "DCS_CSR_FLOW_TR1_B", "DCS_CSR_FLOW_TR1_C"]].apply(
            lambda row: sum(x for x in row if pd.notna(x) and x is not None and x != 0 and x > cutoff), axis=1)
        df["Train2_CSR_Flow"] = df[["DCS_CSR_FLOW_TR2_A", "DCS_CSR_FLOW_TR2_B", "DCS_CSR_FLOW_TR2_C"]].apply(
            lambda row: sum(x for x in row if pd.notna(x) and x is not None and x != 0 and x > cutoff), axis=1)
        df["Train3_CSR_Flow"] = df[["DCS_CSR_FLOW_TR3_A", "DCS_CSR_FLOW_TR3_B", "DCS_CSR_FLOW_TR3_C"]].apply(
            lambda row: sum(x for x in row if pd.notna(x) and x is not None and x != 0 and x > cutoff), axis=1)
        return df

    def get_fs_flow_only(self, row, flow_cols, fs_flow_cutoff=100):
        """Extract fine seed flow"""
        FS_flow_list = row[flow_cols].tolist()
        # Filter out None, NaN, and 0 values
        valid_flows = [x for x in FS_flow_list if pd.notna(x) and x is not None and x != 0]
        
        if len(valid_flows) == 0:
            return 0
        
        if sum(x > fs_flow_cutoff for x in valid_flows) == len(valid_flows):
            fs_flow = valid_flows[0]
        else:
            fs_flow = max(valid_flows)
        return fs_flow

    def calculate_fs_density_train1_2(self, row, fs_flow_cutoff=100):
        """FS density for TR1 & TR2"""
        fs_flow_1 = row["DCS_FS_FLOW_TR1_A"]
        fs_flow_2 = row["DCS_FS_FLOW_TR1_B"]
        fs_density_1 = row["DCS_FS_DENSITY_TR1_101A"]  # DI335-470
        fs_density_2 = row["DCS_FS_DENSITY_TR1_101B"]  # DI335-471
        
        # Check if flows are valid (not None, not 0, not NaN)
        if (pd.notna(fs_flow_1) and fs_flow_1 is not None and fs_flow_1 != 0 and 
            pd.notna(fs_flow_2) and fs_flow_2 is not None and fs_flow_2 != 0 and 
            fs_flow_1 > fs_flow_cutoff and fs_flow_2 > fs_flow_cutoff):
            fs_density = fs_density_1
        else:
            # Filter out invalid density values
            valid_densities = [d for d in [fs_density_1, fs_density_2] if pd.notna(d) and d is not None and d != 0]
            if len(valid_densities) == 0:
                fs_density = 0
            else:
                fs_density = max(valid_densities)
        return fs_density

    def calculate_fs_density_train3(self, row, fs_flow_cutoff=100):
        """FS density for TR3"""
        fs_flow_1 = row["DCS_FS_FLOW_TR3_A"]
        fs_flow_2 = row["DCS_FS_FLOW_TR3_B"]
        fs_density_1 = row["DCS_FS_DENSITY_TR3_301A"]  # Train 3 density A
        fs_density_2 = row["DCS_FS_DENSITY_TR3_301B"]  # Train 3 density B
        
        # Check if flows are valid (not None, not 0, not NaN)
        if (pd.notna(fs_flow_1) and fs_flow_1 is not None and fs_flow_1 != 0 and 
            pd.notna(fs_flow_2) and fs_flow_2 is not None and fs_flow_2 != 0 and 
            fs_flow_1 > fs_flow_cutoff and fs_flow_2 > fs_flow_cutoff):
            fs_density = fs_density_1
        else:
            # Filter out invalid density values
            valid_densities = [d for d in [fs_density_1, fs_density_2] if pd.notna(d) and d is not None and d != 0]
            if len(valid_densities) == 0:
                fs_density = 0
            else:
                fs_density = max(valid_densities)
        return fs_density

    def calculate_super_saturation_with_train_temp(self, row, train_no):
        """Supersaturation calc"""
        try:
            C = row["LAB_PGL_NA2CO3"] 
            B = row["LAB_PGL_AC"]
            E = row["LAB_PGL_CS"]
            
            # Check if required values are valid (not None, not 0, not NaN)
            if (pd.isna(C) or C is None or C == 0 or 
                pd.isna(B) or B is None or B == 0 or 
                pd.isna(E) or E is None or E == 0):
                return 0
            
            # Select temperature based on train number
            if train_no == 1:
                primary_temp = row["DCS_TR1_TK332_103_LEAD_TEMP"]
                fallback_temp = row["DCS_TR1_TK332_202_LEAD_TEMP_A"]
            elif train_no == 2:
                # For Train 2, use the same logic as Train 1 (same equipment)
                primary_temp = row["DCS_TR1_TK332_103_LEAD_TEMP"]
                fallback_temp = row["DCS_TR1_TK332_202_LEAD_TEMP_A"]
            elif train_no == 3:
                primary_temp = row["DCS_TR3_TK332_307_TEMP"]
                fallback_temp = row["DCS_TR3_TK332_308_TEMP"]
            else:
                raise ValueError(f"Invalid train number: {train_no}. Must be 1, 2, or 3.")
            
            # Check if temperatures are valid
            if (pd.isna(primary_temp) or primary_temp is None or primary_temp == 0 or
                pd.isna(fallback_temp) or fallback_temp is None or fallback_temp == 0):
                return 0
            
            # Apply temperature selection logic
            if (primary_temp > 65) and (primary_temp < 73):
                D = primary_temp
            else:
                D = fallback_temp
            
            A = C * B
            F = C / E
            term1 = (C) + 0.787 * (F) / 2 + 1 * (5) / 53 + 0.717 * (1) / 58.5 + 0.77 * (1) / 142
            sqrt_term1 = term1 ** 0.5
            subterm = (term1 / 53) + (0.717 * 1 / 58.5) + (0.77 * 1 / 142)
            sqrt_subterm = subterm ** 0.5
            denom = (
                0.96197 * C /
                (
                    1 + 10 ** (
                        (-8.9134 * sqrt_subterm) /
                        (1 + sqrt_subterm) +
                        (0.744581 * subterm) -
                        (0.189901 * (subterm) ** (3 / 2))
                    ) /
                    (np.exp((-31658.8 / (8.3 * (273 + D)))))
                )
            )
            super_saturation = (A) / denom * 100 - 101
        except Exception as e:
            super_saturation = 0  # Return 0 instead of np.nan
        return super_saturation

    def build_input_dataframe(self, feature_values):
        """Build base DF"""
        row_data = {}
        for col in self.required_columns:
            value = feature_values.get(col, 0)  # Default to 0 instead of np.nan
            # Replace None values with 0
            if value is None:
                value = 0
            row_data[col] = value
        return pd.DataFrame([row_data], columns=self.required_columns)

    def build_final_dataframe(self, input_df):
        """Final DF with lags and preprocessing"""
        # Calculate CSR densities for each train
        input_df = self.calculate_csr_density_for_trains(input_df)
        
        # Calculate CSR flows for each train
        input_df = self.calculate_csr_flow_for_trains(input_df)
        
        # Calculate FS flows for each train
        input_df["FS_Flow_Train1"] = input_df.apply(lambda row: self.get_fs_flow_only(row, ["DCS_FS_FLOW_TR1_A", "DCS_FS_FLOW_TR1_B"]), axis=1)
        input_df["FS_Flow_Train2"] = input_df.apply(lambda row: self.get_fs_flow_only(row, ["DCS_FS_FLOW_TR1_A", "DCS_FS_FLOW_TR1_B"]), axis=1)
        input_df["FS_Flow_Train3"] = input_df.apply(lambda row: self.get_fs_flow_only(row, ["DCS_FS_FLOW_TR3_A", "DCS_FS_FLOW_TR3_B"]), axis=1)
        
        # Calculate FS density for each train
        input_df["FS_Density_Train1"] = input_df.apply(self.calculate_fs_density_train1_2, axis=1)
        input_df["FS_Density_Train2"] = input_df.apply(self.calculate_fs_density_train1_2, axis=1)
        input_df["FS_Density_Train3"] = input_df.apply(self.calculate_fs_density_train3, axis=1)
        
        # Calculate supersaturation for each train
        input_df["Super_Saturation_TR1"] = input_df.apply(lambda row: self.calculate_super_saturation_with_train_temp(row, 1), axis=1)
        input_df["Super_Saturation_TR2"] = input_df.apply(lambda row: self.calculate_super_saturation_with_train_temp(row, 2), axis=1)
        input_df["Super_Saturation_TR3"] = input_df.apply(lambda row: self.calculate_super_saturation_with_train_temp(row, 3), axis=1)
        
        # Train mapping for final dataframe
        train_map = {
            1: {
                "CSR_Density": "Train1_CSR_Density",
                "FS_Flow": "FS_Flow_Train1",
                "FS_Density": "FS_Density_Train1",
                "LAB_CS_SSA": "LAB_CS_SSA_TR1",
                "LAB_CS_AC": "LAB_CS_AC_TR1",
                "LAB_AGGLO_AC": "LAB_AGGLO_AC_TR1",
                "LAB_AGGLO_SSA": "LAB_AGGLO_SSA_TR1",
                "LAB_FS_SSA": "LAB_FS_SSA_TR1"
            },
            2: {
                "CSR_Density": "Train2_CSR_Density",
                "FS_Flow": "FS_Flow_Train2",
                "FS_Density": "FS_Density_Train2",
                "LAB_CS_SSA": "LAB_CS_SSA_TR2",
                "LAB_CS_AC": "LAB_CS_AC_TR2",
                "LAB_AGGLO_AC": "LAB_AGGLO_AC_TR2",
                "LAB_AGGLO_SSA": "LAB_AGGLO_SSA_TR2",
                "LAB_FS_SSA": "LAB_FS_SSA_TR2"
            },
            3: {
                "CSR_Density": "Train3_CSR_Density",
                "FS_Flow": "FS_Flow_Train3",
                "FS_Density": "FS_Density_Train3",
                "LAB_CS_SSA": "LAB_CS_SSA_TR3",
                "LAB_CS_AC": "LAB_CS_AC_TR3",
                "LAB_AGGLO_AC": "LAB_AGGLO_AC_TR3",
                "LAB_AGGLO_SSA": "LAB_AGGLO_SSA_TR3",
                "LAB_FS_SSA": "LAB_FS_SSA_TR3"
            }
        }
        
        all_trains = []
        for train_no, col_map in train_map.items():
            # Use train-specific supersaturation column
            super_sat_col = f"Super_Saturation_TR{train_no}"
            cols = [super_sat_col] + list(col_map.values())
            temp_df = input_df[cols].copy()
            temp_df.rename(columns={v: k for k, v in col_map.items()}, inplace=True)
            temp_df.rename(columns={super_sat_col: "Super_Saturation"}, inplace=True)
            temp_df["Train_No"] = train_no
            # Add the corresponding CSR_Flow column for this train
            csr_flow_col = f"Train{train_no}_CSR_Flow"
            temp_df["CSR_Flow"] = input_df[csr_flow_col]
            # Add the corresponding N_1_5_prev column for this train
            if train_no == 1:
                temp_df["N_1_5_prev"] = input_df["HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_01_SIZE_01_PREV"]
            elif train_no == 2:
                temp_df["N_1_5_prev"] = input_df["HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_02_SIZE_01_PREV"]
            elif train_no == 3:
                temp_df["N_1_5_prev"] = input_df["HIL_AL_UTKL_LAB_WA_PPT_IN_PROC_ACC_SEC_GRWTH_TNK_TRAIN_03_SIZE_01_PREV"]
            else:
                temp_df["N_1_5_prev"] = np.nan  # Fallback
            # Add Vib(Active/not) and CGM for this train
            temp_df["Vib(Active/not)"] = input_df.apply(lambda row: self.compute_vib_active(row, train_no), axis=1)
            temp_df["CGM"] = input_df.apply(lambda row: self.compute_cgm(row, train_no), axis=1)
            # Add Agglo(in/out) for this train
            temp_df["Agglo(in/out)"] = input_df.apply(lambda row: self.compute_agglo_state(row, train_no), axis=1)
            # Add In Process Accusizer N(1.5) for this train
            temp_df["LAB_Agglo_N_1_5"] = input_df[f"IN_PROC_ACCUSIZER_N15_TR{train_no}"]
            all_trains.append(temp_df)
        
        final_df = pd.concat(all_trains, ignore_index=True)
        return final_df

    def build_model_input_dataframe(self, final_df):
        """Final ML-ready input DF"""
        model_input_df = pd.DataFrame({
            'Super_Saturation': final_df['Super_Saturation'],
            'Vib(Active/not)': final_df['Vib(Active/not)'],
            'CGM': final_df['CGM'],
            'LAB_CS_A/C': final_df['LAB_CS_AC'],
            'LAB_CS_SSA': final_df['LAB_CS_SSA'],
            'LAB_Agglo_A/C': final_df['LAB_AGGLO_AC'],
            'LAB_Agglo_ssa': final_df['LAB_AGGLO_SSA'],
            'LAB_FS_ssa': final_df['LAB_FS_SSA'],
            'CSR_Density': final_df['CSR_Density'],
            'FS_Flow': final_df['FS_Flow'],
            'FS_Density': final_df['FS_Density'],
            'CSR Flow': final_df['CSR_Flow'],
            'Train_No': final_df['Train_No'],
            'Agglo(in/out)': final_df['Agglo(in/out)'],
            'N_1_5_prev': final_df['N_1_5_prev'],
            'LAB_Agglo_N_1_5': final_df['LAB_Agglo_N_1_5']
        })
        
        # Ensure all columns are float (if required by the model)
        model_input_df = model_input_df.astype(float)
        return model_input_df

    def build_comprehensive_dataframe(self, final_df, calculated_values_dict, delta_values_dict, feature_values):
        """DF with deltas and more"""
        comprehensive_data = []
        # List of metrics and their keys in calculated_values_dict/delta_values_dict
        metrics = [
            ('Lead_Growth_Temp', 'LEAD_GROWTH_TEMP_TRAIN_{}'),
            ('CSR_Density', 'CSR_DEN_TRAIN_{}'),
            ('FS_Flow', 'FS_FLOW_TRAIN_{}'),
            ('FS_Density', 'FS_DEN_TRAIN_{}'),
            ('CSR Flow', 'CSR_FLOW_TRAIN_{}'),
        ]
        for train_no in [1, 2, 3]:
            train_data = final_df[final_df['Train_No'] == train_no].iloc[0]
            row = {
                'Vib(Active/not)': train_data['Vib(Active/not)'],
                'N(1.5)_Actual': feature_values.get(f'LAB_2ND_GROWTH_N15_ACTUAL_TR{train_no}', 0),
                'Train_No': train_no
            }
            # Add current values
            for col_name, key_fmt in metrics:
                key = key_fmt.format(train_no)
                row[col_name] = calculated_values_dict.get(key, 0)  # Default to 0 if key doesn't exist
            # Add delta values for each metric and train
            for col_name, key_fmt in metrics:
                for tn in [1, 2, 3]:
                    delta_col = f"{col_name}_Delta_{tn}"
                    key = key_fmt.format(tn)
                    row[delta_col] = delta_values_dict.get(key, 0) if train_no == tn else 0
            comprehensive_data.append(row)
        return pd.DataFrame(comprehensive_data)

    def build_n10_input_dataframe(self, lag_data, lags=[3, 4, 5, 6, 7]):
        """N(10)-specific DF"""
        n10_data = []
        
        for train_no in [1, 2, 3]:
            row = {
                'Train_No': train_no
            }
            
            # Add lag features
            for lag in lags:
                feature_name = f'N(2.5)_Actual_Lag_{lag}'
                data_key = f'N_2_5_ACTUAL_TR{train_no}_lag_{lag}'
                row[feature_name] = lag_data.get(data_key, 0)
            
            n10_data.append(row)
        
        n10_df = pd.DataFrame(n10_data)
        
        expected_order = [f'N(2.5)_Actual_Lag_{lag}' for lag in lags] + ['Train_No']
        n10_df = n10_df[expected_order]
        
        return n10_df

    def build_45micron_input_dataframe(self, lag_data, lags=[15, 16, 17, 18, 19, 20, 21, 22, 23]):
        micron_data = []
        
        for train_no in [1, 2, 3]:
            row = {
                'Train_No': train_no
            }
            
            # Add lag features
            for lag in lags:
                feature_name = f'N(10)_Actual_Lag_{lag}'
                data_key = f'N_10_ACTUAL_TR{train_no}_lag_{lag}'
                row[feature_name] = lag_data.get(data_key, 0)
            
            micron_data.append(row)
        
        micron_df = pd.DataFrame(micron_data)
        
        # Ensure correct column order as expected by the model
        expected_order = [f'N(10)_Actual_Lag_{lag}' for lag in lags] + ['Train_No']
        micron_df = micron_df[expected_order]
        
        return micron_df


class load:
    def __init__(self, tag_list_df, base_ip, username, password, feature_tag_mapping, models, extractor=None, transformer=None):
        """Constructor for load class"""
        self.tag_list_df = tag_list_df
        self.base_ip = base_ip
        self.username = username
        self.password = password
        self.auth = HTTPBasicAuth(username, password)
        self.feature_tag_mapping = feature_tag_mapping
        self.models = models
        self.extractor = extractor
        self.transformer = transformer
        self.attr_id_map = {}
        self.historical_attr_id_map = {}

    def predict_and_post(self):
        """Main method to execute prediction and posting"""
        # print("\n=== STARTING PREDICTION AND POSTING WORKFLOW ===")
        
        # 1. Fetch current feature values using extractor
        if self.extractor:
            feature_values = self.extractor.fetch_all_feature_values()
            # print(f"Fetched {len(feature_values)} current feature values")
        else:
            feature_values = {attr: 0 for attr in self.feature_tag_mapping.keys()}
            # print("Using default feature values (extractor not available)")
        
        # 2. Build input dataframes using transformer
        if self.transformer:
            input_df = self.transformer.build_input_dataframe(feature_values)
            final_df = self.transformer.build_final_dataframe(input_df)
            model_input_df = self.transformer.build_model_input_dataframe(final_df)
            # print(f"Built model input dataframe: {model_input_df.shape}")
        else:
            print("Transformer not available, cannot build dataframes")
            return {}
        
        # 3. Make predictions with each model
        all_predictions = {}
        
        try:
            # N(1.5) Predictions
            if 'model_1_5' in self.models and self.models['model_1_5'] is not None:
                # print("\n--- N(1.5) Model Predictions ---")
                df_with_pred, preds = self.predict_with_model(
                    self.models['model_1_5'], 
                    model_input_df.copy(), 
                    'N_1_5_Prediction'
                )
                n15_predictions = self.extract_predictions(df_with_pred, 'N_1_5_Prediction', 'N_1_5')
                all_predictions.update(n15_predictions)
                print(f"N(1.5) predictions: {n15_predictions}")
            else:
                print("N(1.5) model not available")
            
            # N(2.5) Predictions  
            if 'model_2_5' in self.models and self.models['model_2_5'] is not None:
                # print("\n--- N(2.5) Model Predictions ---")
                df_with_pred, preds = self.predict_with_model(
                    self.models['model_2_5'], 
                    model_input_df.copy(), 
                    'N_2_5_Prediction'
                )
                n25_predictions = self.extract_predictions(df_with_pred, 'N_2_5_Prediction', 'N_2_5')
                all_predictions.update(n25_predictions)
                print(f"N(2.5) predictions: {n25_predictions}")
            else:
                print("N(2.5) model not available")
            
            # N(10) Predictions - requires lag data
            if 'model_10' in self.models and self.models['model_10'] is not None:
                # print("\n--- N(10) Model Predictions ---")
                # Fetch N(2.5) lag data for N(10) model
                if self.extractor:
                    n25_lag_data = self.extractor.fetch_n25_historical_data_for_lags([3, 4, 5, 6, 7])
                    n10_input_df = self.transformer.build_n10_input_dataframe(n25_lag_data)
                    # print(f"Built N(10) input dataframe: {n10_input_df.shape}")
                    
                    df_with_pred, preds = self.predict_with_model(
                        self.models['model_10'], 
                        n10_input_df.copy(), 
                        'N_10_Prediction'
                    )
                    n10_predictions = self.extract_predictions(df_with_pred, 'N_10_Prediction', 'N_10')
                    all_predictions.update(n10_predictions)
                    print(f"N(10) predictions: {n10_predictions}")
                else:
                    print("Cannot fetch lag data for N(10) model")
            else:
                print("N(10) model not available")
            
            # 45-micron Predictions - requires N(10) lag data
            if 'model_45' in self.models and self.models['model_45'] is not None:
                # print("\n--- 45-micron Model Predictions ---")
                if self.extractor:
                   
                    micron_input_df = self.transformer.build_45micron_input_dataframe(n10_lag_data)
                    # print(f"Built 45-micron input dataframe: {micron_input_df.shape}")
                    
                    df_with_pred, preds = self.predict_with_model(
                        self.models['model_45'], 
                        micron_input_df.copy(), 
                        'Micron_45_Prediction'
                    )
                    micron_predictions = self.extract_predictions(df_with_pred, 'Micron_45_Prediction', 'Micron_45')
                    all_predictions.update(micron_predictions)
                    print(f"45-micron predictions: {micron_predictions}")
                else:
                    print("Cannot fetch lag data for 45-micron model")
            else:
                print("45-micron model not available")
        
        except Exception as e:
            print(f"Error during predictions: {e}")
            import traceback
            traceback.print_exc()
        
        # 4. Post predictions to PI Web API
        if all_predictions:
            # print(f"\n--- Posting {len(all_predictions)} Predictions to API ---")
            try:
                self.extractor.post_predictions_to_api(all_predictions)
                print("Successfully posted predictions to API")
            except Exception as e:
                print(f"Error posting predictions: {e}")
        else:
            print("No predictions to post")
        
        # print("\n=== PREDICTION AND POSTING WORKFLOW COMPLETED ===")
        return all_predictions

    @staticmethod
    def create_batch_request(resource_url):
            """Create a batch request entry"""
            return {
                "Method": "GET",
                "Resource": resource_url,
                "Headers": {"Cache-Control": "no-cache"}
            }

    @staticmethod
    def extract_predictions(df, target_col, model_name):
            """Extract predictions for each train from dataframe as a DataFrame"""
            result_rows = []
            for train_no in [1, 2, 3]:
                pred = df[df['Train_No'] == train_no][target_col].iloc[0]
                result_rows.append({
                    "Train_No": train_no,
                    f"{model_name}_Prediction": pred
                })
            return pd.DataFrame(result_rows)

    @staticmethod
    def predict_with_model(model, df, target_col):
            # Reorder columns if possible
            if hasattr(model, 'feature_names_in_'):
                expected_features = list(model.feature_names_in_)
                
                # Create a mapping for misspelled column names
                column_mapping = {
                    'CSR_Denisty': 'CSR_Density',  # Fix the typo
                    'CSR_Denisty_Delta_1': 'CSR_Density_Delta_1',
                    'CSR_Denisty_Delta_2': 'CSR_Density_Delta_2', 
                    'CSR_Denisty_Delta_3': 'CSR_Density_Delta_3'
                }
                
                # First, rename columns in the dataframe to match model expectations
                reverse_mapping = {v: k for k, v in column_mapping.items()}
                df_renamed = df.copy()
                for correct_name, misspelled_name in reverse_mapping.items():
                    if correct_name in df_renamed.columns:
                        df_renamed = df_renamed.rename(columns={correct_name: misspelled_name})
                
                # Map expected feature names to actual column names (now using misspelled names)
                mapped_features = []
                for feature in expected_features:
                    if feature in column_mapping:
                        mapped_features.append(column_mapping[feature])
                    else:
                        mapped_features.append(feature)
                
                # Check which columns are available in the renamed dataframe
                available_columns = df_renamed.columns.tolist()
                final_features = []
                
                for feature in expected_features:  # Use original expected features
                    if feature in available_columns:
                        final_features.append(feature)
                    else:
                        # Add a default value column if missing
                        df_renamed[feature] = 0
                        final_features.append(feature)
                
                df_renamed = df_renamed[final_features]
                preds = model.predict(df_renamed)
                df[target_col] = preds
                return df, preds
            else:
                preds = model.predict(df)
                df[target_col] = preds
                return df, preds

    def calculate_and_print_deltas_from_api(self, current_values_dict):
        """
        Build comprehensive dataframe with current values and deltas using dictionary-driven logic.
        """
        delta_values_dict = {}

        # Define metric groups for easy extension
        metric_groups = {
            'CSR Density': ['CSR_DEN_TRAIN_1', 'CSR_DEN_TRAIN_2', 'CSR_DEN_TRAIN_3'],
            'CSR Flow': ['CSR_FLOW_TRAIN_1', 'CSR_FLOW_TRAIN_2', 'CSR_FLOW_TRAIN_3'],
            'FS Density': ['FS_DEN_TRAIN_1', 'FS_DEN_TRAIN_2', 'FS_DEN_TRAIN_3'],
            'FS Flow': ['FS_FLOW_TRAIN_1', 'FS_FLOW_TRAIN_2', 'FS_FLOW_TRAIN_3'],
            'Lead Growth Temp': ['LEAD_GROWTH_TEMP_TRAIN_1', 'LEAD_GROWTH_TEMP_TRAIN_2', 'LEAD_GROWTH_TEMP_TRAIN_3']
        }

        try:
            # Fetch historical values (replace with your actual fetching logic)
            historical_calculated_values = self.extractor.fetch_historical_feature_values()
            
            for metric_type, keys in metric_groups.items():
                for key in keys:
                    current_value = current_values_dict.get(key)
                    historical_value = historical_calculated_values.get(key)

                    if current_value is not None and historical_value is not None:
                        delta = current_value - historical_value
                        delta_values_dict[key] = delta
                    else:
                        delta_values_dict[key] = 0

        except Exception as e:
            print(f"Error calculating deltas from API: {e}")
            print("Delta calculation failed - no historical data available")
            # Initialize delta values to 0 if calculation fails
            for key in current_values_dict.keys():
                delta_values_dict[key] = 0

        return delta_values_dict

def main():
    """
    Main function to demonstrate the complete ETL workflow using extract, transform, and load classes.
    """
    try:
        # print("=== PSDM Target Prediction ETL Workflow ===")
        
        # Use the configuration from the top of the file
        base_ip = "10.36.42.59"
        username = "nilima.gautam-v@adityabirla.com"
        password = "Modern@4321"

        
        # Use the tag_list_df that was loaded in the main block
        # print(f"   Using {len(tag_list_df)} tags from MinIO")
        
        # print("\n1. Initializing Extract Class...")
        extractor = extract(tag_list_df, base_ip, username, password)
        
        # Get feature tag mapping from the extractor class
        feature_tag_mapping = extractor.feature_tag_mapping
        
        # print("\n2. Loading ML Models...")
        extractor.initialize_models()
        
        # print("\n3. Initializing Transform Class...")
        transformer = transform(feature_tag_mapping)
        
        # print("\n4. Initializing Load Class...")
        loader = load(tag_list_df, base_ip, username, password, feature_tag_mapping, extractor.models, extractor, transformer)
        
        # print("\n5. Starting Data Extraction...")
        # Fetch current feature values
        current_feature_values = extractor.fetch_all_feature_values()
        # print(f"   Extracted {len(current_feature_values)} current feature values")
        
        # Fetch historical feature values
        historical_feature_values = extractor.fetch_historical_feature_values(minutes_ago=1)
        # print(f"   Extracted {len(historical_feature_values)} historical feature values")
        
        # Fetch N(2.5) historical data for lags
        n25_lag_data = extractor.fetch_n25_historical_data_for_lags(lags=[3, 4, 5, 6, 7])
        # print(f"   Extracted N(2.5) lag data for {len(n25_lag_data)} features")
        
        # Fetch N(10) historical data for lags
        n10_lag_data = extractor.fetch_n10_historical_data_for_lags(lags=[15, 16, 17, 18, 19, 20, 21, 22, 23])
        # print(f"   Extracted N(10) lag data for {len(n10_lag_data)} features")
        
        # print("\n6. Starting Data Transformation...")
        # Build input dataframe
        input_df = transformer.build_input_dataframe(current_feature_values)
        # print(f"   Built input dataframe with {len(input_df)} rows and {len(input_df.columns)} columns")
        
        # Build final dataframe with all transformations
        final_df = transformer.build_final_dataframe(input_df)
        # print(f"   Built final dataframe with {len(final_df)} rows and {len(final_df.columns)} columns")
        
        # Build model input dataframe
        model_input_df = transformer.build_model_input_dataframe(final_df)
        # print(f"   Built model input dataframe with {len(model_input_df)} rows and {len(model_input_df.columns)} columns")
        
        # Build comprehensive dataframe
        calculated_values_dict = {}  # This would be populated with actual calculated values
        delta_values_dict = {}       # This would be populated with actual delta values
        comprehensive_df = transformer.build_comprehensive_dataframe(
            final_df, calculated_values_dict, delta_values_dict, current_feature_values
        )
        # print(f"   Built comprehensive dataframe with {len(comprehensive_df)} rows")
        
        # Build N(10) input dataframe
        n10_input_df = transformer.build_n10_input_dataframe(n25_lag_data)
        # print(f"   Built N(10) input dataframe with {len(n10_input_df)} rows")
        
        # Build 45-micron input dataframe
        micron_input_df = transformer.build_45micron_input_dataframe(n10_lag_data)
        # print(f"   Built 45-micron input dataframe with {len(micron_input_df)} rows")
        
        # Display the four dataframes for modeling
        print("Model Input DataFrame (N1.5):")
        print(model_input_df)
        print("Comprehensive DataFrame (N2.5):")
        print(comprehensive_df)
        print("N(10) Input DataFrame:")
        print(n10_input_df)
        print("45-micron Input DataFrame:")
        print(micron_input_df)
        
        
        predictions = loader.predict_and_post()
        
        
        print("\nModel Predictions and Posting Status:")
        print(predictions)
        
        # Calculate and print deltas
        deltas = loader.calculate_and_print_deltas_from_api(calculated_values_dict)
        # print(f"   Calculated deltas for {len(deltas)} metrics")
        
        # print("\n=== ETL Workflow Completed Successfully ===")
        
        return {
            'extractor': extractor,
            'transformer': transformer,
            'loader': loader,
            'current_values': current_feature_values,
            'historical_values': historical_feature_values,
            'final_df': final_df,
            'model_input_df': model_input_df,
            'predictions': predictions,
            'deltas': deltas
        }
        
    except Exception as e:
        print(f"\n=== ERROR in ETL Workflow ===")
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    import time
    from datetime import datetime
    
    # Initialize MinIO client and load configuration
    minio_client = init_minio_client()
    tag_list_path = "bronze_data_layer/refinery/white_area/PSDM/Tag_list/tag_attrubute_webapi_mapping_V4.csv"
    tag_list_df = load_csv_from_minio(minio_client, tag_list_path)
    
    model_paths = {
        "model_1_5": "silver_data_layer/Refinery/PSDM/Models/N_1_5_all_trains.pkl",
        "model_2_5": "silver_data_layer/Refinery/PSDM/Models/N_2_5_all_trains.pkl",
        "model_10":  "silver_data_layer/Refinery/PSDM/Models/N_10_all_trains.pkl",
        "model_45":  "silver_data_layer/Refinery/PSDM/Models/45_micron_all_trains.pkl"
    }
    
    if tag_list_df is None or tag_list_df.empty:
        print("Error: tag_list_df is empty or None")
        print("Please check MinIO connection and tag list path")
        exit(1)
    
    # Run the main workflow
    result = main()
    
    # Only report prediction posting success
    if result and result['predictions']:
        print("Predictions posted successfully")
    elif result:
        print("Prediction posting failed")
    else:
        print("Workflow failed")
