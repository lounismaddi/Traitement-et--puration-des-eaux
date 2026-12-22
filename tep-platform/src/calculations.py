"""
Moteur de calcul déterministe — Plateforme Traitement et Épuration des Eaux (UMMTO)
Couvre les filières :
  1. Qualité, Débits, Équivalent-Habitant (EH) et Normes algériennes (Décrets 14-96 & 06-141)
  2. Traitement Eau Potable (AEP) : Coagulation-Floculation, Décantation, Filtration
  3. Épuration des Eaux Usées (STEP) : Prétraitements (Kirschmer, Dessableur), Boues activées
"""

import math
from typing import Dict, Any, Tuple


# =============================================================================
# 1. QUALITÉ, DÉBITS, CHARGES POLLUANTES ET NORMES
# =============================================================================

NORMES_AEP_DZ_14_96 = {
    "pH_min": 6.5,
    "pH_max": 9.0,
    "turbidite_NTU": 5.0,
    "conductivite_uS_cm": 2800.0,
    "TH_mg_L_CaCO3": 500.0,
    "aluminium_mg_L": 0.2,
    "ammonium_mg_L": 0.5,
    "nitrates_mg_L": 50.0,
    "nitrites_mg_L": 0.2,
    "fer_total_mg_L": 0.3,
    "manganese_ug_L": 50.0,
    "e_coli_100mL": 0,
    "enterocoques_100mL": 0,
}

NORMES_REJET_DZ_06_141 = {
    "pH_min": 6.5,
    "pH_max": 8.5,
    "MES_mg_L": 30.0,
    "DBO5_mg_L": 35.0,
    "DCO_mg_L": 120.0,
    "NTK_mg_L": 25.0,
    "PT_mg_L": 2.0,
    "huiles_graisses_mg_L": 3.0,
    "hydrocarbures_totaux_mg_L": 20.0,
}


def evaluer_biodegradabilite(dco_mg_L: float, dbo5_mg_L: float) -> Dict[str, Any]:
    """Évalue la biodégradabilité d'une eau usée selon le rapport DCO/DBO5."""
    if dbo5_mg_L <= 0:
        raise ValueError("La DBO5 doit être strictement positive.")
    rapport = dco_mg_L / dbo5_mg_L
    if rapport <= 2.0:
        diagnostic = "Traitement biologique direct"
    elif rapport < 3.0:
        diagnostic = "Traitement biologique avec adaptation de souches"
    else:
        diagnostic = "Traitement physico-chimique (pratiquement non biodégradable)"
    return {"rapport_DCO_DBO5": round(rapport, 2), "diagnostic": diagnostic}


def evaluer_jar_test(
    doses_mg_L: list,
    turbidites_NTU: list,
    ph_mesures: list,
    ph_min: float = 5.8,
    ph_max: float = 7.2,
) -> Dict[str, Any]:
    """Sélectionne la dose mesurée donnant la turbidité minimale dans la plage de pH retenue."""
    if not doses_mg_L or len(doses_mg_L) != len(turbidites_NTU) or len(doses_mg_L) != len(ph_mesures):
        raise ValueError("Les séries de doses, turbidités et pH doivent avoir la même longueur non nulle.")
    if any(dose < 0 for dose in doses_mg_L) or any(turbidite < 0 for turbidite in turbidites_NTU):
        raise ValueError("Les doses et turbidités doivent être positives ou nulles.")

    admissibles = [i for i, ph in enumerate(ph_mesures) if ph_min <= ph <= ph_max]
    candidats = admissibles if admissibles else list(range(len(doses_mg_L)))
    index = min(candidats, key=lambda i: turbidites_NTU[i])
    return {
        "dose_optimale_mg_L": float(doses_mg_L[index]),
        "turbidite_minimale_NTU": float(turbidites_NTU[index]),
        "ph_associe": float(ph_mesures[index]),
        "dans_plage_ph": index in admissibles,
        "index_optimal": index,
    }


def calculer_debits_step(
    population_eh: float,
    dotation_L_hab_j: float = 150.0,
    coef_rejet: float = 0.8,
) -> Dict[str, float]:
    """Calcule Qmoy,j, Qmoy,h, Qd (diurne 16h), Kp et Qp (pointe temps sec)."""
    q_moy_j = (population_eh * dotation_L_hab_j * coef_rejet) / 1000.0  # m3/j
    q_moy_h = q_moy_j / 24.0  # m3/h
    q_d = q_moy_j / 16.0  # m3/h
    q_moy_L_s = (q_moy_j * 1000.0) / 86400.0  # L/s

    if q_moy_L_s >= 2.8:
        kp = 1.5 + 2.5 / math.sqrt(q_moy_L_s)
    else:
        kp = 3.0

    q_p_m3_h = kp * q_moy_h
    q_p_m3_s = q_p_m3_h / 3600.0

    return {
        "Q_moy_j_m3_j": round(q_moy_j, 2),
        "Q_moy_h_m3_h": round(q_moy_h, 2),
        "Q_diurne_m3_h": round(q_d, 2),
        "Q_moy_L_s": round(q_moy_L_s, 3),
        "Kp": round(kp, 3),
        "Q_pointe_m3_h": round(q_p_m3_h, 2),
        "Q_pointe_m3_s": round(q_p_m3_s, 4),
    }


def verifier_conformite_rejet(
    mes: float,
    dbo5: float,
    dco: float,
    ntk: float,
    pt: float,
    ph: float = 7.2,
    huiles_graisses: float = 0.0,
    hydrocarbures: float = 0.0,
) -> Dict[str, Any]:
    """Vérifie la conformité d'un rejet par rapport au Décret exécutif algérien n° 06-141."""
    controles = {
        "pH": (NORMES_REJET_DZ_06_141["pH_min"] <= ph <= NORMES_REJET_DZ_06_141["pH_max"], ph, "6.5 - 8.5"),
        "MES": (mes <= NORMES_REJET_DZ_06_141["MES_mg_L"], mes, f"<= {NORMES_REJET_DZ_06_141['MES_mg_L']} mg/L"),
        "DBO5": (dbo5 <= NORMES_REJET_DZ_06_141["DBO5_mg_L"], dbo5, f"<= {NORMES_REJET_DZ_06_141['DBO5_mg_L']} mg/L"),
        "DCO": (dco <= NORMES_REJET_DZ_06_141["DCO_mg_L"], dco, f"<= {NORMES_REJET_DZ_06_141['DCO_mg_L']} mg/L"),
        "NTK": (ntk <= NORMES_REJET_DZ_06_141["NTK_mg_L"], ntk, f"<= {NORMES_REJET_DZ_06_141['NTK_mg_L']} mg/L"),
        "PT": (pt <= NORMES_REJET_DZ_06_141["PT_mg_L"], pt, f"<= {NORMES_REJET_DZ_06_141['PT_mg_L']} mg/L"),
        "Huiles et graisses": (
            huiles_graisses <= NORMES_REJET_DZ_06_141["huiles_graisses_mg_L"],
            huiles_graisses,
            f"<= {NORMES_REJET_DZ_06_141['huiles_graisses_mg_L']} mg/L",
        ),
        "Hydrocarbures totaux": (
            hydrocarbures <= NORMES_REJET_DZ_06_141["hydrocarbures_totaux_mg_L"],
            hydrocarbures,
            f"<= {NORMES_REJET_DZ_06_141['hydrocarbures_totaux_mg_L']} mg/L",
        ),
    }
    conforme_global = all(v[0] for v in controles.values())
    return {"conforme_global": conforme_global, "details": controles}


# =============================================================================
# 2. FILIÈRE AEP : COAGULATION-FLOCULATION, DÉCANTATION, FILTRATION
# =============================================================================

def calculer_floculation(
    puissance_dissip_W: float,
    volume_bassin_m3: float,
    debit_m3_h: float,
    viscosite_Pa_s: float = 1e-3,
) -> Dict[str, Any]:
    """Calcule le gradient de vitesse G, le temps de séjour et le nombre de Camp (G.t)."""
    debit_m3_s = debit_m3_h / 3600.0
    t_sejour_s = volume_bassin_m3 / debit_m3_s
    g_s_1 = math.sqrt(puissance_dissip_W / (viscosite_Pa_s * volume_bassin_m3))
    camp = g_s_1 * t_sejour_s

    return {
        "G_s_1": round(g_s_1, 2),
        "temps_sejour_min": round(t_sejour_s / 60.0, 2),
        "nombre_de_Camp_Gt": round(camp, 0),
        "plage_optimale_floculation": (30 <= g_s_1 <= 60) and (1e4 <= camp <= 1e5),
    }


def calculer_vitesse_chute_discrete(
    d_p_m: float,
    rho_p: float,
    rho_L: float = 1000.0,
    mu_Pa_s: float = 1e-3,
    g: float = 9.81,
) -> Dict[str, Any]:
    """Détermine le régime (Stokes, Allen, Newton) via le paramètre K et calcule la vitesse de chute."""
    k = d_p_m * (((rho_p - rho_L) * g * rho_L) / (mu_Pa_s ** 2)) ** (1.0 / 3.0)

    if k < 2.62:
        regime = "Stokes (laminaire, Re < 1)"
        v = (g * (rho_p - rho_L) * (d_p_m ** 2)) / (18.0 * mu_Pa_s)
    elif k < 43.5:
        regime = "Allen (intermédiaire, 1 < Re < 500)"
        v = (0.153 * (g ** 0.71) * (d_p_m ** 1.14) * ((rho_p - rho_L) ** 0.71)) / (
            (rho_L ** 0.29) * (mu_Pa_s ** 0.43)
        )
    else:
        regime = "Newton (turbulent, Re > 500)"
        v = 1.74 * math.sqrt((g * d_p_m * (rho_p - rho_L)) / rho_L)

    re = (rho_L * v * d_p_m) / mu_Pa_s
    return {
        "K": round(k, 3),
        "regime": regime,
        "vitesse_chute_m_s": round(v, 6),
        "vitesse_chute_m_h": round(v * 3600.0, 3),
        "Reynolds": round(re, 3),
    }


def calculer_decanteur_ideal_hazen(
    debit_L_s: float,
    temps_sejour_min: float,
    largeur_m: float,
    hauteur_m: float,
) -> Dict[str, float]:
    """Dimensionne la longueur et la vitesse de Hazen d'un décanteur rectangulaire idéal."""
    q_m3_s = debit_L_s / 1000.0
    t_s = temps_sejour_min * 60.0
    volume = q_m3_s * t_s
    longueur = volume / (largeur_m * hauteur_m)
    surface_h = longueur * largeur_m
    v_hazen_m_s = q_m3_s / surface_h

    return {
        "volume_m3": round(volume, 2),
        "longueur_m": round(longueur, 2),
        "surface_horizontale_m2": round(surface_h, 2),
        "vitesse_Hazen_m_s": round(v_hazen_m_s, 6),
        "vitesse_Hazen_m_h": round(v_hazen_m_s * 3600.0, 3),
    }


def calculer_perte_charge_kozeny_carman(
    diametre_grain_mm: float,
    vitesse_filtration_m_h: float,
    porosite: float,
    viscosite_cinematique_m2_s: float = 1.004e-6,
    constante_k: float = 5.0,
    g: float = 9.81,
) -> Dict[str, float]:
    """Calcule la perte de charge par unité d'épaisseur (mCE/m) selon Kozeny-Carman."""
    d_m = diametre_grain_mm / 1000.0
    v_m_s = vitesse_filtration_m_h / 3600.0
    surface_specifique = 6.0 / d_m  # a/v pour grains sphériques

    dH_H = (
        (constante_k * viscosite_cinematique_m2_s / g)
        * (((1.0 - porosite) ** 2) / (porosite ** 3))
        * (surface_specifique ** 2)
        * v_m_s
    )
    return {
        "perte_charge_unitaire_m_m": round(dH_H, 5),
        "perte_charge_cmCE_m": round(dH_H * 100.0, 3),
    }


# =============================================================================
# 3. FILIÈRE STEP : PRÉTRAITEMENTS & BOUES ACTIVÉES
# =============================================================================

def dimensionner_degrilleur_kirschmer(
    q_pointe_m3_s: float,
    vitesse_m_s: float = 0.8,
    epaisseur_barreau_cm: float = 1.0,
    espacement_barreau_cm: float = 2.0,
    angle_deg: float = 60.0,
    h_max_m: float = 0.5,
    mecanique: bool = True,
    forme_barreau: str = "circulaire",
    eh: float = 10000.0,
) -> Dict[str, float]:
    """Dimensionne un dégrilleur par la méthode de Kirschmer."""
    betas_forme = {
        "rectangulaire": 2.42,
        "semi_circulaire_amont": 1.83,
        "arrondi_amont_aval": 1.67,
        "circulaire": 1.79,
    }
    beta_prime = betas_forme.get(forme_barreau, 1.79)
    alpha = math.radians(angle_deg)
    beta = epaisseur_barreau_cm / (epaisseur_barreau_cm + espacement_barreau_cm)
    sigma = 0.5 if mecanique else 0.25

    surface_passage = q_pointe_m3_s / vitesse_m_s
    largeur_grille = (surface_passage * math.sin(alpha)) / (h_max_m * (1.0 - beta) * sigma)
    longueur_mouillee = h_max_m / math.sin(alpha)
    perte_charge_m = (
        beta_prime
        * ((epaisseur_barreau_cm / espacement_barreau_cm) ** (4.0 / 3.0))
        * ((vitesse_m_s ** 2) / (2.0 * 9.81))
        * math.sin(alpha)
    )
    volume_dechets_L_an_eh = 12.0 / espacement_barreau_cm
    volume_dechets_m3_an = (volume_dechets_L_an_eh * eh) / 1000.0

    return {
        "beta_obstruction": round(beta, 3),
        "sigma_colmatage": sigma,
        "surface_passage_m2": round(surface_passage, 3),
        "largeur_grille_m": round(largeur_grille, 3),
        "longueur_mouillee_m": round(longueur_mouillee, 3),
        "perte_charge_m": round(perte_charge_m, 4),
        "volume_dechets_m3_an": round(volume_dechets_m3_an, 2),
    }


def calculer_indice_mohlman(volume_boue_mL_L: float, mes_boue_g_L: float) -> Dict[str, Any]:
    """Calcule l'indice de Mohlman à partir du volume décanté après 30 min et des MES."""
    if volume_boue_mL_L < 0 or mes_boue_g_L <= 0:
        raise ValueError("Le volume doit être positif ou nul et les MES strictement positives.")
    indice = volume_boue_mL_L / mes_boue_g_L
    return {
        "IM_mL_g": round(indice, 2),
        "plage_optimale": 80.0 <= indice <= 150.0,
    }


def dimensionner_dessableur_aere(
    debit_m3_h: float,
    temps_sejour_min: float,
    hauteur_m: float,
    debit_air_m3_m3: float = 1.2,
) -> Dict[str, float]:
    """Évalue le volume hydraulique et le débit d'air d'un dessableur-déshuileur aéré."""
    if debit_m3_h <= 0 or temps_sejour_min <= 0 or hauteur_m <= 0:
        raise ValueError("Le débit, le temps de séjour et la hauteur doivent être strictement positifs.")
    if debit_air_m3_m3 <= 0:
        raise ValueError("Le taux d'injection d'air doit être strictement positif.")
    volume = debit_m3_h * (temps_sejour_min / 60.0)
    surface = volume / hauteur_m
    return {
        "volume_m3": round(volume, 3),
        "surface_plan_m2": round(surface, 3),
        "debit_air_m3_h": round(debit_air_m3_m3 * debit_m3_h, 3),
    }


def dimensionner_boues_activees(
    q_j_m3_j: float,
    dbo5_entree_mg_L: float,
    dbo5_sortie_mg_L: float,
    cm_choisie: float,
    xa_mvs_g_L: float = 3.0,
    nk_entree_mg_L: float = 0.0,
    nk_rejete_mg_L: float = 10.0,
    taux_denitrification_c_prime: float = 0.70,
    temperature_C: float = 20.0,
    heures_aeration_j: float = 20.0,
) -> Dict[str, Any]:
    """Dimensionne un bassin d'aération à boues activées (charge, volume, O2, boues en excès)."""
    l0_kg_j = (dbo5_entree_mg_L * q_j_m3_j) / 1000.0
    lf_kg_j = (dbo5_sortie_mg_L * q_j_m3_j) / 1000.0
    le_kg_j = l0_kg_j - lf_kg_j

    masse_mvs_kg = l0_kg_j / cm_choisie
    volume_bassin_m3 = masse_mvs_kg / xa_mvs_g_L  # 1 g/L = 1 kg/m3
    cv = l0_kg_j / volume_bassin_m3
    rendement_dbo5 = (le_kg_j / l0_kg_j) * 100.0 if l0_kg_j > 0 else 0.0

    # Classification selon le cours
    if cm_choisie < 0.10:
        type_procede = "Aération prolongée"
        a_prime, b_prime = 0.64, 0.07
    elif cm_choisie < 0.15:
        type_procede = "Faible charge"
        a_prime, b_prime = 0.60, 0.07
    elif cm_choisie < 0.40:
        type_procede = "Moyenne charge"
        a_prime, b_prime = 0.57, 0.08
    else:
        type_procede = "Forte charge"
        a_prime, b_prime = 0.52, 0.11

    # Azote à nitrifier
    nk_entree_kg_j = (nk_entree_mg_L * q_j_m3_j) / 1000.0
    nk_rejete_kg_j = (nk_rejete_mg_L * q_j_m3_j) / 1000.0
    nk_ass_kg_j = 0.05 * l0_kg_j
    n_a_nitrifier = max(0.0, nk_entree_kg_j - nk_ass_kg_j - nk_rejete_kg_j)

    # Besoins théoriques en oxygène (kg O2/j)
    q_o2_carbone = a_prime * le_kg_j + b_prime * masse_mvs_kg
    q_o2_nitrif = (4.3 * n_a_nitrifier) - (2.85 * taux_denitrification_c_prime * n_a_nitrifier)
    q_o2_total_kg_j = q_o2_carbone + max(0.0, q_o2_nitrif)
    q_o2_horaire_kg_h = q_o2_total_kg_j / heures_aeration_j

    # Facteur correcteur de température pour K_T
    facteur_k_temp = 1.02 ** (temperature_C - 20.0)

    # Production de boues biologiques simplifiée (am = 0.55)
    am = 0.55
    b_coef = b_prime / 1.42
    delta_x_kg_j = max(0.20 * am * le_kg_j, am * le_kg_j - b_coef * masse_mvs_kg)
    age_boues_j = masse_mvs_kg / delta_x_kg_j if delta_x_kg_j > 0 else 0.0

    return {
        "type_procede": type_procede,
        "L0_DBO5_kg_j": round(l0_kg_j, 2),
        "Le_DBO5_eliminee_kg_j": round(le_kg_j, 2),
        "rendement_DBO5_pct": round(rendement_dbo5, 2),
        "Cm_kg_kg_j": round(cm_choisie, 3),
        "Cv_kg_m3_j": round(cv, 3),
        "masse_MVS_kg": round(masse_mvs_kg, 2),
        "volume_bassin_m3": round(volume_bassin_m3, 2),
        "qO2_carbone_kg_j": round(q_o2_carbone, 2),
        "qO2_total_kg_j": round(q_o2_total_kg_j, 2),
        "qO2_horaire_kg_h": round(q_o2_horaire_kg_h, 2),
        "delta_X_boues_kg_j": round(delta_x_kg_j, 2),
        "age_boues_j": round(age_boues_j, 2),
        "facteur_K_temp": round(facteur_k_temp, 4),
    }


if __name__ == "__main__":
    print("=== Test rapide du moteur de calcul TEP ===")
    print("Débits (10 000 EH) :", calculer_debits_step(10000))
    print("Boues activées :", dimensionner_boues_activees(
        q_j_m3_j=1200, dbo5_entree_mg_L=300, dbo5_sortie_mg_L=25, cm_choisie=0.10, xa_mvs_g_L=3.5, nk_entree_mg_L=50
    ))
