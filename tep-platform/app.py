"""Plateforme pédagogique de traitement et épuration des eaux — UMMTO."""

from __future__ import annotations

import math
import sys
import textwrap
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
import calculations as calc  # noqa: E402

st.set_page_config(page_title="TEP | UMMTO", page_icon="💧", layout="wide")

BLUE = "#045DCA"
CYAN = "#09C3ED"
INK = "#0A1F44"
GREEN = "#1B7F4B"
ORANGE = "#9A5B00"
RED = "#C62828"

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: Montserrat, "Segoe UI", Arial, sans-serif; color:#0A1F44; }
    .stApp { background:#F4F8FD; }
    [data-testid="stHeader"] { background:rgba(244,248,253,.92); }
    .hero { background:linear-gradient(100deg,#045DCA 0%,#079ADF 55%,#27D3EA 100%);
      border-radius:12px; color:white; padding:24px 30px; margin:12px 0 22px; }
    .hero h1 { color:white; margin:0; font-size:30px; }
    .hero p { color:white; margin:6px 0 0; opacity:.95; }
    .panel { background:white; border:1px solid #D9E4F2; border-radius:8px; padding:18px 20px; margin:10px 0; }
    .status { padding:4px 10px; border-radius:20px; color:white; font-size:13px; font-weight:700; display:inline-block; }
    .stMetric { background:white; border:1px solid #D9E4F2; padding:14px; border-radius:8px; }
    div[data-testid="stTabs"] button { font-weight:600; }
    </style>
    """,
    unsafe_allow_html=True,
)


def status_color(status: str) -> str:
    return {"VERT": GREEN, "ORANGE": ORANGE, "ROUGE": RED}.get(status, BLUE)


def assess(value: float, lower: float | None = None, upper: float | None = None) -> str:
    """Statut de conformité, avec une bande de vigilance de 10 % aux limites."""
    if lower is not None and value < lower:
        return "ROUGE"
    if upper is not None and value > upper:
        return "ROUGE"
    if lower is not None and value < lower * 1.1:
        return "ORANGE"
    if upper is not None and value > upper * 0.9:
        return "ORANGE"
    return "VERT"


def badge(label: str, value: Any, unit: str, status: str, progress: float | None = None) -> None:
    st.markdown(
        f'<div class="panel"><b>{label}</b> &nbsp; {value} {unit} '
        f'<span class="status" style="background:{status_color(status)}">{status}</span></div>',
        unsafe_allow_html=True,
    )
    if progress is not None:
        st.progress(min(max(progress, 0.0), 1.0))


def calculation_note(title: str, inputs: list[tuple[str, str]], formula: str, numerical: str, result: str) -> None:
    with st.expander("🧮 Note de calcul détaillée", expanded=True):
        st.markdown(f"### {title}")
        st.markdown("**Données d’entrée**")
        for name, value in inputs:
            st.markdown(f"- {name} : **{value}**")
        st.markdown("**Formule littérale**")
        st.latex(formula)
        st.markdown("**Application numérique / conversions**")
        st.latex(numerical)
        st.success(f"**Résultat final : {result}**")
        note = f"""# Note de calcul — {title}

## Données d'entrée
{chr(10).join(f'- {name} : {value}' for name, value in inputs)}

## Formule littérale
{formula}

## Application numérique
{numerical}

## Résultat final
{result}
"""
        c1, c2 = st.columns(2)
        key = title.lower().replace(" ", "-")
        c1.download_button("Exporter la note de calcul (Markdown)", note, file_name="note_de_calcul.md", mime="text/markdown", use_container_width=True, key=f"note-md-{key}")
        try:
            from fpdf import FPDF

            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Helvetica", size=11)
            cell_width = pdf.w - pdf.l_margin - pdf.r_margin
            for line in note.encode("latin-1", "replace").decode("latin-1").splitlines():
                wrapped = textwrap.wrap(line, width=88, break_long_words=True, break_on_hyphens=False)
                pdf.set_x(pdf.l_margin)
                pdf.multi_cell(cell_width, 7, "\n".join(wrapped) if wrapped else " ")
            c2.download_button("Exporter la note de calcul (PDF)", bytes(pdf.output()), file_name="note_de_calcul.pdf", mime="application/pdf", use_container_width=True, key=f"note-pdf-{key}")
        except ImportError:
            c2.caption("Export PDF disponible après installation de fpdf2.")


def flow_diagram(filiere: str, metrics: dict[str, tuple[str, str]]) -> None:
    blocks = {
        "AEP": ["Prise d’eau", "Coagulation", "Floculation", "Décantation", "Filtration", "Eau potable"],
        "STEP": ["Arrivée EU", "Dégrillage", "Dessablage", "Boues activées", "Clarificateur", "Rejet conforme"],
    }[filiere]
    fig = go.Figure()
    n = len(blocks)
    for i, block in enumerate(blocks):
        x = i / (n - 1)
        label, state = metrics.get(block, ("—", "VERT"))
        color = status_color(state)
        fig.add_shape(type="rect", x0=x - .075, x1=x + .075, y0=.38, y1=.68, line=dict(color=color, width=2), fillcolor="white")
        fig.add_annotation(x=x, y=.55, text=f"<b>{block}</b><br>{label}<br><span style='color:{color}'>{state}</span>", showarrow=False, font=dict(size=10, color=INK))
        if i < n - 1:
            fig.add_annotation(x=x + .1, y=.53, ax=x + .06, ay=.53, xref="x", yref="y", axref="x", ayref="y", text="", showarrow=True, arrowhead=2, arrowcolor=CYAN)
    fig.update_layout(height=190, margin=dict(l=4, r=4, t=4, b=4), xaxis=dict(visible=False, range=[-.1, 1.1]), yaxis=dict(visible=False, range=[0, 1]), plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def document_library() -> None:
    st.subheader("Base documentaire du module")
    folders = {
        "Eau potable — AEP": ROOT / "docs" / "01_eau_potable_aep",
        "Épuration — STEP": ROOT / "docs" / "02_epuration_step",
        "TD et exercices": ROOT / "docs" / "03_td_et_exercices",
    }
    for title, folder in folders.items():
        with st.expander(title):
            files = sorted(folder.glob("*.pdf")) if folder.exists() else []
            if not files:
                st.info("Aucun document PDF trouvé dans ce dossier.")
            for path in files:
                st.download_button(
                    f"Télécharger — {path.name}",
                    data=path.read_bytes(),
                    file_name=path.name,
                    mime="application/pdf",
                    key=f"doc-{folder.name}-{path.name}",
                )


with st.sidebar:
    st.image(str(ROOT / "assets" / "logos" / "logo-alluro.png"), use_container_width=True)
    st.markdown("### Navigation")
    selected = st.radio("Module", ["Tableau de bord", "Qualité & normes", "Coagulation-floculation", "Décantation", "Filtration", "Prétraitements STEP", "Boues activées", "Documents"])
    st.markdown("---")
    st.caption("Support pédagogique — Université Mouloud Mammeri de Tizi-Ouzou")

logo1, head, logo2 = st.columns([1.5, 4, 1.2], vertical_alignment="center")
logo1.image(str(ROOT / "assets" / "logos" / "ummto-logo.png"), use_container_width=True)
head.markdown('<div class="hero"><h1>Traitement & Épuration des Eaux</h1><p>Département d’Hydraulique · UMMTO · Plateforme de calcul et d’aide au dimensionnement</p></div>', unsafe_allow_html=True)
logo2.image(str(ROOT / "assets" / "logos" / "logo-alluro.png"), use_container_width=True)

if selected == "Tableau de bord":
    st.subheader("Vue d’ensemble des filières")
    a, b = st.columns(2)
    with a:
        st.markdown("#### Filière AEP — eau potable")
        flow_diagram("AEP", {"Coagulation": ("dose optimale", "VERT"), "Décantation": ("Hazen", "VERT"), "Filtration": ("Kozeny-Carman", "ORANGE")})
    with b:
        st.markdown("#### Filière STEP — eaux usées")
        flow_diagram("STEP", {"Dégrillage": ("Kirschmer", "VERT"), "Boues activées": ("dimensionnement", "VERT"), "Rejet conforme": ("Décret 06-141", "ORANGE")})
    st.markdown('<div class="panel"><b>Calculs déterministes :</b> toutes les formules proviennent du moteur Python et des fiches métiers du projet. Les valeurs indicatives doivent être vérifiées avec les données du site et le cours de référence.</div>', unsafe_allow_html=True)
    document_library()

elif selected == "Qualité & normes":
    st.subheader("Débits, équivalent-habitant et conformité")
    left, right = st.columns(2)
    with left:
        population = st.number_input("Population raccordée (EH)", 1, 10000000, 10000, 100)
        dotation = st.number_input("Dotation AEP (L/hab/j)", 1.0, 1000.0, 150.0)
        rejet = st.slider("Coefficient de rejet", 0.1, 1.0, 0.8, 0.01)
        flows = calc.calculer_debits_step(population, dotation, rejet)
        st.markdown("#### Débits calculés")
        metrics = st.columns(3)
        for col, key, label, unit in zip(metrics, ["Q_moy_j_m3_j", "Q_moy_h_m3_h", "Q_pointe_m3_h"], ["Q moyen journalier", "Q moyen horaire", "Q de pointe"], ["m³/j", "m³/h", "m³/h"]):
            col.metric(label, f"{flows[key]} {unit}")
        calculation_note("Débit moyen journalier", [("Population", f"{population:,.0f} EH"), ("Dotation", f"{dotation:g} L/hab/j"), ("Coefficient de rejet", f"{rejet:.2f}")], r"Q_{moy,j}=\frac{N \cdot D \cdot T_r}{1000}", rf"Q_{{moy,j}}=\frac{{{population:g}\times {dotation:g}\times {rejet:g}}}{{1000}}", f"{flows['Q_moy_j_m3_j']} m³/j")
    with right:
        st.markdown("#### Caractérisation des eaux usées")
        dco = st.number_input("DCO à l’entrée (mg/L)", 0.0, 5000.0, 600.0)
        dbo = st.number_input("DBO₅ à l’entrée (mg/L)", 0.1, 3000.0, 300.0)
        bio = calc.evaluer_biodegradabilite(dco, dbo)
        eh_dbo = (dbo * flows["Q_moy_j_m3_j"]) / 60.0
        st.metric("EH estimé par la charge DBO₅ (60 g/EH/j)", f"{eh_dbo:,.0f} EH")
        calculation_note("Équivalent-habitant estimé par la charge organique", [("Débit journalier", f"{flows['Q_moy_j_m3_j']} m³/j"), ("DBO₅ entrante", f"{dbo:g} mg/L"), ("Charge spécifique de référence", "60 g DBO₅/EH/j")], r"EH=\frac{Q\cdot C_{DBO_5}}{0.060\ \mathrm{kg/EH/j}}", rf"F_{{DBO_5}}=\frac{{{flows['Q_moy_j_m3_j']:g}\times{dbo:g}}}{{1000}}={flows['Q_moy_j_m3_j']*dbo/1000:g}\ kg/j,\quad EH=\frac{{{flows['Q_moy_j_m3_j']*dbo/1000:g}}}{{0.060}}={eh_dbo:g}", f"{eh_dbo:,.0f} EH (charge spécifique 60 g DBO₅/EH/j)")
        ratio = bio["rapport_DCO_DBO5"]
        ratio_status = "VERT" if ratio <= 2 else ("ORANGE" if ratio < 3 else "ROUGE")
        badge("Rapport DCO/DBO₅", ratio, "—", ratio_status, ratio / 3)
        calculation_note("Rapport de biodégradabilité", [("DCO entrante", f"{dco:g} mg/L"), ("DBO₅ entrante", f"{dbo:g} mg/L")], r"\frac{DCO}{DBO_5}", rf"\frac{{{dco:g}\ \mathrm{{mg/L}}}}{{{dbo:g}\ \mathrm{{mg/L}}}}={ratio:g}", f"DCO/DBO₅ = {ratio:g} ; {bio['diagnostic']}")
        st.info(bio["diagnostic"])
        st.markdown("#### Décret exécutif n° 06-141 — rejet")
        mes = st.number_input("MES en sortie (mg/L)", 0.0, 1000.0, 25.0)
        dbo_out = st.number_input("DBO₅ en sortie (mg/L)", 0.0, 1000.0, 25.0)
        dco_out = st.number_input("DCO en sortie (mg/L)", 0.0, 2000.0, 100.0)
        ph = st.number_input("pH en sortie", 0.0, 14.0, 7.2, 0.1)
        n1, n2, n3, n4 = st.columns(4)
        ntk_out = n1.number_input("NTK en sortie (mg/L)", 0.0, 1000.0, 15.0)
        pt_out = n2.number_input("Phosphore total en sortie (mg/L)", 0.0, 200.0, 1.5)
        oils_out = n3.number_input("Huiles et graisses (mg/L)", 0.0, 200.0, 1.0)
        hydrocarbons_out = n4.number_input("Hydrocarbures totaux (mg/L)", 0.0, 500.0, 5.0)
        reject = calc.verifier_conformite_rejet(mes, dbo_out, dco_out, ntk_out, pt_out, ph, oils_out, hydrocarbons_out)
        for label, val, lim in [
            ("MES", mes, 30),
            ("DBO₅", dbo_out, 35),
            ("DCO", dco_out, 120),
            ("NTK", ntk_out, 25),
            ("Phosphore total", pt_out, 2),
            ("Huiles et graisses", oils_out, 3),
            ("Hydrocarbures totaux", hydrocarbons_out, 20),
        ]:
            badge(f"{label} (max. {lim:g})", val, "mg/L", assess(val, upper=lim), val / lim)
        ph_stat = assess(ph, lower=6.5, upper=8.5)
        badge("pH de rejet", ph, "—", ph_stat, (ph - 6.5) / 2.0)
        overall_status = "VERT" if reject["conforme_global"] else "ROUGE"
        badge("Conformité globale du rejet — Décret 06-141", "Conforme" if reject["conforme_global"] else "Non conforme", "", overall_status)
    with st.expander("Contrôle AEP — Décret exécutif n° 14-96"):
        st.caption("Valeurs de référence reprises de la fiche métier locale. Renseigner les résultats d’analyse.")
        aep_inputs = st.columns(4)
        aep_data = [
            ("pH", aep_inputs[0].number_input("pH eau potable", 0.0, 14.0, 7.2, key="aep_ph"), "6,5–9", 6.5, 9.0, ""),
            ("Turbidité", aep_inputs[1].number_input("Turbidité (NTU)", 0.0, 1000.0, 1.0, key="aep_turb"), "≤5", None, 5.0, "NTU"),
            ("Conductivité", aep_inputs[2].number_input("Conductivité (µS/cm)", 0.0, 10000.0, 500.0, key="aep_cond"), "≤2800", None, 2800.0, "µS/cm"),
            ("TH", aep_inputs[3].number_input("TH (mg/L CaCO₃)", 0.0, 2000.0, 250.0, key="aep_th"), "≤500", None, 500.0, "mg/L"),
        ]
        for label, value, limit_text, lower, upper, unit in aep_data:
            stat = assess(value, lower=lower, upper=upper)
            progress = (value - lower) / (upper - lower) if lower is not None and upper is not None else value / upper
            badge(f"{label} (limite {limit_text})", value, unit, stat, progress)
        trace_inputs = st.columns(4)
        trace_data = [
            ("Aluminium", trace_inputs[0].number_input("Aluminium (mg/L)", 0.0, 10.0, .05, key="aep_al"), .2, "mg/L"),
            ("Ammonium", trace_inputs[1].number_input("Ammonium (mg/L)", 0.0, 10.0, .1, key="aep_nh4"), .5, "mg/L"),
            ("Nitrates", trace_inputs[2].number_input("Nitrates (mg/L)", 0.0, 500.0, 10.0, key="aep_no3"), 50.0, "mg/L"),
            ("Nitrites", trace_inputs[3].number_input("Nitrites (mg/L)", 0.0, 10.0, .02, key="aep_no2"), .2, "mg/L"),
            ("Fer total", trace_inputs[0].number_input("Fer total (mg/L)", 0.0, 10.0, .1, key="aep_fe"), .3, "mg/L"),
            ("Manganèse", trace_inputs[1].number_input("Manganèse (µg/L)", 0.0, 1000.0, 10.0, key="aep_mn"), 50.0, "µg/L"),
            ("E. coli", trace_inputs[2].number_input("E. coli (/100 mL)", 0, 10000, 0, key="aep_ecoli"), 0.0, "/100 mL"),
            ("Entérocoques", trace_inputs[3].number_input("Entérocoques (/100 mL)", 0, 10000, 0, key="aep_enteroc"), 0.0, "/100 mL"),
            ("Spores sulfitoréductrices", trace_inputs[3].number_input("Spores (/20 mL)", 0, 10000, 0, key="aep_spores"), 0.0, "/20 mL"),
        ]
        for label, value, limit, unit in trace_data:
            state = assess(value, upper=limit)
            badge(f"{label} (max. {limit:g})", value, unit, state, value / limit if limit else float(value > 0))
    st.caption("Décret 14-96 : AEP — pH 6,5–9, turbidité ≤5 NTU, conductivité ≤2800 µS/cm, nitrates ≤50 mg/L. Saisir les analyses de laboratoire pour une vérification réglementaire.")
    document_library()

elif selected == "Coagulation-floculation":
    st.subheader("Jar Test et dimensionnement de la floculation")
    with st.expander("Données Jar Test — série mesurée", expanded=True):
        dose_text = st.text_input("Doses coagulant (mg/L, séparées par des virgules)", "0, 10, 20, 30, 40, 50")
        turb_text = st.text_input("Turbidités résiduelles (NTU)", "28, 16, 8, 3.5, 4.2, 7")
        ph_text = st.text_input("pH mesurés", "7.4, 7.2, 7.0, 6.8, 6.5, 6.2")
        try:
            doses = [float(x.strip()) for x in dose_text.split(",")]
            turbidities = [float(x.strip()) for x in turb_text.split(",")]
            phs = [float(x.strip()) for x in ph_text.split(",")]
            jar = calc.evaluer_jar_test(doses, turbidities, phs)
            j1, j2 = st.columns(2)
            j1.metric("Dose optimale mesurée", f"{jar['dose_optimale_mg_L']:g} mg/L")
            j2.metric("Turbidité résiduelle", f"{jar['turbidite_minimale_NTU']:g} NTU")
            turb_status = assess(jar["turbidite_minimale_NTU"], upper=5.0)
            badge("Turbidité au point sélectionné (référence AEP ≤5 NTU)", jar["turbidite_minimale_NTU"], "NTU", turb_status)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=doses, y=turbidities, mode="lines+markers", name="Turbidité (NTU)", line=dict(color=BLUE)))
            fig.add_trace(go.Scatter(x=doses, y=phs, mode="lines+markers", name="pH", yaxis="y2", line=dict(color=CYAN)))
            fig.add_trace(go.Scatter(x=[jar["dose_optimale_mg_L"]], y=[jar["turbidite_minimale_NTU"]], mode="markers", marker=dict(color=GREEN, size=14), name="Optimum mesuré"))
            fig.update_layout(xaxis_title="Dose coagulant (mg/L)", yaxis=dict(title="Turbidité (NTU)"), yaxis2=dict(title="pH", overlaying="y", side="right"), legend=dict(orientation="h"), height=380)
            st.plotly_chart(fig, use_container_width=True)
            calculation_note("Sélection expérimentale de dose Jar Test", [("Doses testées", f"{doses} mg/L"), ("Turbidités mesurées", f"{turbidities} NTU"), ("pH mesurés", str(phs))], r"i^*=\operatorname*{arg\,min}_{i:\,5.8\le pH_i\le7.2}(T_i),\quad D_{opt}=D_{i^*}", rf"D_{{opt}}={doses[jar['index_optimal']]:g}\ \mathrm{{mg/L}},\quad T_{{min}}={turbidities[jar['index_optimal']]:g}\ \mathrm{{NTU}},\quad pH={phs[jar['index_optimal']]:g}", f"Dose {jar['dose_optimale_mg_L']:g} mg/L ; turbidité {jar['turbidite_minimale_NTU']:g} NTU ; pH {jar['ph_associe']:g}")
            if not jar["dans_plage_ph"]:
                st.warning("Aucun essai n’est dans la plage pH 5,8–7,2 ; optimum choisi parmi les essais mesurés, à confirmer.")
        except (ValueError, ZeroDivisionError) as exc:
            st.error(f"Série invalide : {exc}")
    st.markdown("#### Calcul de G et du nombre de Camp")
    c1, c2, c3 = st.columns(3)
    power = c1.number_input("Puissance dissipée (W)", 1.0, 100000.0, 250.0)
    volume = c2.number_input("Volume du floculateur (m³)", 0.1, 100000.0, 100.0)
    flow = c3.number_input("Débit (m³/h)", 0.1, 100000.0, 500.0)
    floc = calc.calculer_floculation(power, volume, flow)
    gstat = "VERT" if 30 <= floc["G_s_1"] <= 60 else "ORANGE" if 24 <= floc["G_s_1"] <= 66 else "ROUGE"
    badge("Gradient de vitesse G", floc["G_s_1"], "s⁻¹", gstat)
    calculation_note("Gradient de vitesse et nombre de Camp", [("Puissance dissipée", f"{power:g} W"), ("Volume", f"{volume:g} m³"), ("Débit", f"{flow:g} m³/h = {flow/3600:g} m³/s"), ("Viscosité dynamique", "0,001 Pa·s (eau, valeur par défaut)")], r"G=\sqrt{\frac{P}{\mu V}},\quad t=\frac{V}{Q},\quad Gt=G\cdot t", rf"G=\sqrt{{\frac{{{power:g}}}{{0.001\times{volume:g}}}}}={floc['G_s_1']:g}\ s^{{-1}},\quad t=\frac{{{volume:g}}}{{{flow:g}/3600}}={floc['temps_sejour_min']:g}\ min,\quad Gt={floc['nombre_de_Camp_Gt']:g}", f"G = {floc['G_s_1']} s⁻¹ ; t = {floc['temps_sejour_min']} min ; Gt = {floc['nombre_de_Camp_Gt']}")
    document_library()

elif selected == "Décantation":
    st.subheader("Décantation discrète et décanteur idéal (Hazen)")
    p1, p2 = st.columns(2)
    with p1:
        st.markdown("#### Vitesse de chute")
        dp_um = st.number_input("Diamètre particule (µm)", 1.0, 10000.0, 100.0)
        rho_p = st.number_input("Masse volumique particule (kg/m³)", 1001.0, 10000.0, 2650.0)
        dp = dp_um / 1e6
        settling = calc.calculer_vitesse_chute_discrete(dp, rho_p)
        badge("Régime", settling["regime"], "", "VERT")
        badge("Vitesse de chute", settling["vitesse_chute_m_h"], "m/h", "VERT")
        calculation_note("Vitesse de chute d’une particule", [("Diamètre", f"{dp_um:g} µm = {dp:.3g} m"), ("Masse volumique particule", f"{rho_p:g} kg/m³"), ("Masse volumique eau", "1000 kg/m³"), ("Viscosité dynamique", "0,001 Pa·s")], r"K=d_p\left[\frac{(\rho_p-\rho_L)g\rho_L}{\mu^2}\right]^{1/3};\quad v_s=f(K)", rf"K={dp:.3g}\left[\frac{{({rho_p:g}-1000)\times9.81\times1000}}{{(0.001)^2}}\right]^{{1/3}}={settling['K']:g},\quad v_s={settling['vitesse_chute_m_s']:g}\ m/s", f"{settling['vitesse_chute_m_s']} m/s ({settling['vitesse_chute_m_h']} m/h), régime {settling['regime']}")
    with p2:
        st.markdown("#### Géométrie Hazen")
        q_ls = st.number_input("Débit (L/s)", 0.1, 10000.0, 25.0)
        detention = st.number_input("Temps de séjour (min)", 1.0, 300.0, 120.0)
        width = st.number_input("Largeur (m)", 0.5, 100.0, 5.0)
        depth = st.number_input("Hauteur d’eau (m)", 0.5, 20.0, 3.0)
        tank = calc.calculer_decanteur_ideal_hazen(q_ls, detention, width, depth)
        st.metric("Longueur calculée", f"{tank['longueur_m']} m")
        st.metric("Volume", f"{tank['volume_m3']} m³")
        calculation_note("Dimensionnement d’un décanteur idéal", [("Débit", f"{q_ls:g} L/s = {q_ls/1000:g} m³/s"), ("Temps de séjour", f"{detention:g} min = {detention*60:g} s"), ("Largeur", f"{width:g} m"), ("Hauteur", f"{depth:g} m")], r"V=Q\,t,\quad L=\frac{V}{lH},\quad v_0=\frac{Q}{L\,l}", rf"V={q_ls/1000:g}\times{detention*60:g}={tank['volume_m3']:g}\ m^3,\quad L=\frac{{{tank['volume_m3']:g}}}{{{width:g}\times{depth:g}}}={tank['longueur_m']:g}\ m,\quad v_0={tank['vitesse_Hazen_m_h']:g}\ m/h", f"L = {tank['longueur_m']} m ; l = {width:g} m ; H = {depth:g} m ; v₀ = {tank['vitesse_Hazen_m_h']} m/h")
        fig = go.Figure()
        fig.add_shape(type="rect", x0=0, y0=0, x1=tank["longueur_m"], y1=depth, fillcolor="#E8F7FC", line=dict(color=BLUE, width=2))
        fig.add_trace(go.Scatter(x=[tank["longueur_m"] * .85, tank["longueur_m"] * .15], y=[depth * .9, depth * .1], mode="lines+markers", name="Particule critique", line=dict(color=ORANGE, dash="dash")))
        fig.add_annotation(x=tank["longueur_m"] / 2, y=depth + .15, text=f"L = {tank['longueur_m']} m · H = {depth:g} m", showarrow=False)
        fig.update_layout(height=250, xaxis_title="Longueur L (m)", yaxis_title="Hauteur H (m)", margin=dict(t=35))
        st.plotly_chart(fig, use_container_width=True)
    document_library()

elif selected == "Filtration":
    st.subheader("Filtration granulaire — Kozeny-Carman")
    c1, c2, c3 = st.columns(3)
    grain = c1.number_input("Diamètre des grains (mm)", 0.1, 5.0, 0.8)
    velocity = c2.number_input("Vitesse de filtration (m/h)", 1.0, 30.0, 5.0)
    porosity = c3.slider("Porosité du lit ε", 0.2, 0.8, 0.40, 0.01)
    depth = st.number_input("Épaisseur du lit (m)", 0.1, 5.0, 0.8)
    result = calc.calculer_perte_charge_kozeny_carman(grain, velocity, porosity)
    headloss = result["perte_charge_unitaire_m_m"] * depth
    status = "VERT" if headloss < .5 else "ORANGE" if headloss < 1 else "ROUGE"
    badge("Perte de charge du lit", round(headloss, 4), "mCE", status)
    fig = go.Figure(go.Indicator(mode="gauge+number", value=headloss, title={"text": "Perte de charge (mCE)"}, gauge={"axis": {"range": [0, max(1.0, headloss * 1.5)]}, "bar": {"color": BLUE}, "steps": [{"range": [0, .5], "color": "#DFF3E8"}, {"range": [.5, 1], "color": "#FFF0D6"}, {"range": [1, max(1.0, headloss * 1.5)], "color": "#FCE4E4"}]}))
    st.plotly_chart(fig, use_container_width=True)
    calculation_note("Perte de charge par Kozeny-Carman", [("Diamètre grain", f"{grain:g} mm = {grain/1000:g} m"), ("Vitesse de filtration", f"{velocity:g} m/h = {velocity/3600:g} m/s"), ("Porosité", f"{porosity:g}"), ("Épaisseur du lit", f"{depth:g} m"), ("Viscosité cinématique", "1,004×10⁻⁶ m²/s"), ("Constante de Kozeny", "5")], r"\frac{\Delta H}{H}=\frac{k\nu}{g}\frac{(1-\varepsilon)^2}{\varepsilon^3}\left(\frac{6}{d}\right)^2v", rf"\frac{{\Delta H}}{{H}}={result['perte_charge_unitaire_m_m']:g}\ m/m,\quad \Delta H={result['perte_charge_unitaire_m_m']:g}\times{depth:g}={headloss:g}\ mCE", f"{headloss:.4f} mCE pour un lit de {depth:g} m")
    document_library()

elif selected == "Prétraitements STEP":
    st.subheader("Dégrillage — Kirschmer et dessableur aéré")
    with st.expander("Dégrilleur", expanded=True):
        col1, col2, col3 = st.columns(3)
        qpeak = col1.number_input("Débit de pointe (m³/s)", .001, 100.0, .05, format="%.3f")
        speed = col2.number_input("Vitesse de passage (m/s)", .1, 3.0, .8)
        angle = col3.number_input("Inclinaison α (°)", 30.0, 90.0, 60.0)
        col4, col5, col6 = st.columns(3)
        bar = col4.number_input("Épaisseur barreau d (cm)", .1, 10.0, 1.0)
        spacing = col5.number_input("Espacement e (cm)", .5, 20.0, 2.0)
        hmax = col6.number_input("Hauteur maximale hmax (m)", .1, 5.0, .5)
        grid = calc.dimensionner_degrilleur_kirschmer(qpeak, speed, bar, spacing, angle, hmax)
        vstat = "VERT" if .6 <= speed <= 1.4 else "ORANGE" if .5 <= speed <= 1.54 else "ROUGE"
        badge("Vitesse de passage", speed, "m/s", vstat)
        g1, g2 = st.columns([1, 1.5])
        g1.metric("Largeur", f"{grid['largeur_grille_m']} m")
        g1.metric("Longueur mouillée L₀", f"{grid['longueur_mouillee_m']} m")
        g1.metric("Perte de charge", f"{grid['perte_charge_m']} m")
        fig = go.Figure()
        a = math.radians(angle)
        fig.add_shape(type="line", x0=0, y0=0, x1=grid["longueur_mouillee_m"] * math.cos(a), y1=hmax, line=dict(color=BLUE, width=6))
        fig.add_shape(type="line", x0=0, y0=0, x1=grid["longueur_mouillee_m"] * math.cos(a), y1=0, line=dict(color=INK, width=2))
        fig.add_shape(type="line", x0=grid["longueur_mouillee_m"] * math.cos(a), y0=0, x1=grid["longueur_mouillee_m"] * math.cos(a), y1=hmax, line=dict(color=CYAN, dash="dash"))
        fig.add_annotation(x=grid["longueur_mouillee_m"] * math.cos(a) / 2, y=hmax + .05, text=f"L₀ = {grid['longueur_mouillee_m']} m · α = {angle:g}°", showarrow=False)
        fig.update_layout(height=260, xaxis_title="Projection horizontale (m)", yaxis_title="hmax (m)", margin=dict(t=35))
        g2.plotly_chart(fig, use_container_width=True)
        calculation_note("Dégrilleur selon Kirschmer", [("Débit de pointe", f"{qpeak:g} m³/s"), ("Vitesse", f"{speed:g} m/s"), ("Barreau d", f"{bar:g} cm"), ("Espacement e", f"{spacing:g} cm"), ("Inclinaison", f"{angle:g}°"), ("hmax", f"{hmax:g} m"), ("EH", "10 000 (défaut)")], r"\beta=\frac{d}{d+e},\quad l=\frac{(Q/V)\sin\alpha}{h_{max}(1-\beta)\sigma},\quad L_0=\frac{h_{max}}{\sin\alpha}", rf"\beta=\frac{{{bar:g}}}{{{bar:g}+{spacing:g}}}={grid['beta_obstruction']:g},\quad l={grid['largeur_grille_m']:g}\ m,\quad L_0=\frac{{{hmax:g}}}{{\sin({angle:g}^\circ)}}={grid['longueur_mouillee_m']:g}\ m", f"Largeur = {grid['largeur_grille_m']} m ; L₀ = {grid['longueur_mouillee_m']} m ; perte de charge = {grid['perte_charge_m']} m ; déchets = {grid['volume_dechets_m3_an']} m³/an")
    with st.expander("Dessableur-déshuileur aéré"):
        d1, d2, d3 = st.columns(3)
        flow = d1.number_input("Débit (m³/h)", 1.0, 100000.0, 50.0)
        ts = d2.number_input("Temps de séjour (min)", 1.0, 10.0, 3.0)
        height = d3.number_input("Hauteur (m)", 1.0, 3.0, 2.0)
        air = st.number_input("Air injecté (m³ air/m³ eau)", 1.0, 1.5, 1.2)
        sand = calc.dimensionner_dessableur_aere(flow, ts, height, air)
        st.metric("Volume hydraulique", f"{sand['volume_m3']} m³")
        st.metric("Débit d’air", f"{sand['debit_air_m3_h']} m³/h")
        calculation_note("Dessableur-déshuileur aéré", [("Débit", f"{flow:g} m³/h"), ("Temps de séjour", f"{ts:g} min"), ("Hauteur", f"{height:g} m"), ("Ratio air/eau", f"{air:g} m³/m³")], r"V=Q\frac{T_s}{60},\quad S=\frac{V}{H},\quad Q_{air}=r_{air/eau}Q", rf"V={flow:g}\times\frac{{{ts:g}}}{{60}}={sand['volume_m3']:g}\ m^3,\quad Q_{{air}}={air:g}\times{flow:g}={sand['debit_air_m3_h']:g}\ m^3/h", f"V = {sand['volume_m3']} m³ ; surface en plan = {sand['surface_plan_m2']} m² ; air = {sand['debit_air_m3_h']} m³/h")
    document_library()

elif selected == "Boues activées":
    st.subheader("Traitement secondaire — boues activées")
    col1, col2, col3 = st.columns(3)
    qj = col1.number_input("Débit journalier (m³/j)", 1.0, 1000000.0, 1200.0)
    dbo_in = col2.number_input("DBO₅ entrée (mg/L)", 1.0, 5000.0, 300.0)
    dbo_out = col3.number_input("DBO₅ sortie (mg/L)", 0.0, 1000.0, 25.0)
    col4, col5, col6 = st.columns(3)
    cm = col4.number_input("Charge massique Cm (kg DBO₅/kg MVS/j)", .01, 2.0, .10, .01)
    xa = col5.number_input("Concentration MVS (g/L)", .1, 20.0, 3.5, .1)
    nk = col6.number_input("NTK entrée (mg/L)", 0.0, 500.0, 50.0)
    col7, col8, col9 = st.columns(3)
    nkout = col7.number_input("NTK rejeté (mg/L)", 0.0, 500.0, 10.0)
    temperature = col8.number_input("Température (°C)", 0.0, 40.0, 20.0)
    cprime = col9.slider("Taux dénitrification c′", 0.0, 1.0, .70, .01)
    ba = calc.dimensionner_boues_activees(qj, dbo_in, dbo_out, cm, xa, nk, nkout, cprime, temperature)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Procédé", ba["type_procede"])
    m2.metric("Volume bassin", f"{ba['volume_bassin_m3']} m³")
    m3.metric("Charge volumique Cv", f"{ba['Cv_kg_m3_j']} kg/m³/j")
    m4.metric("Besoins O₂", f"{ba['qO2_total_kg_j']} kg/j")
    calculation_note("Bassin à boues activées et besoins en oxygène", [("Débit", f"{qj:g} m³/j"), ("DBO₅ entrée / sortie", f"{dbo_in:g} / {dbo_out:g} mg/L"), ("Charge massique", f"{cm:g} kg DBO₅/kg MVS/j"), ("MVS", f"{xa:g} g/L = {xa:g} kg/m³"), ("NTK entrée / rejeté", f"{nk:g} / {nkout:g} mg/L"), ("Température", f"{temperature:g} °C"), ("Dénitrification c′", f"{cprime:g}")], r"L_0=\frac{Q\cdot DBO_{5,e}}{1000},\quad X_a=\frac{L_0}{C_m},\quad V=\frac{X_a}{[MVS]},\quad q_{O_2}=a'L_e+b'X_a+4.3N-2.85c'N", rf"L_0=\frac{{{qj:g}\times{dbo_in:g}}}{{1000}}={ba['L0_DBO5_kg_j']:g}\ kg/j,\quad X_a=\frac{{{ba['L0_DBO5_kg_j']:g}}}{{{cm:g}}}={ba['masse_MVS_kg']:g}\ kg,\quad V=\frac{{{ba['masse_MVS_kg']:g}}}{{{xa:g}}}={ba['volume_bassin_m3']:g}\ m^3,\quad q_{{O_2}}={ba['qO2_total_kg_j']:g}\ kg/j", f"V = {ba['volume_bassin_m3']} m³ ; Cv = {ba['Cv_kg_m3_j']} kg/m³/j ; O₂ = {ba['qO2_total_kg_j']} kg/j ({ba['qO2_horaire_kg_h']} kg/h) ; boues excédentaires = {ba['delta_X_boues_kg_j']} kg/j ; âge = {ba['age_boues_j']} j")
    st.markdown("#### Décantabilité et indice de Mohlman")
    mcol1, mcol2 = st.columns(2)
    sludge_vol = mcol1.number_input("Volume de boue après 30 min (mL/L)", 1.0, 1000.0, 300.0)
    sludge_mes = mcol2.number_input("MES de la boue (g/L)", .1, 20.0, 3.0)
    im = calc.calculer_indice_mohlman(sludge_vol, sludge_mes)
    im_status = "VERT" if 95 <= im["IM_mL_g"] <= 135 else "ORANGE" if 80 <= im["IM_mL_g"] <= 150 else "ROUGE"
    badge("Indice de Mohlman IM", im["IM_mL_g"], "mL/g", im_status)
    calculation_note("Indice de Mohlman", [("Volume de boue après 30 min", f"{sludge_vol:g} mL/L"), ("Concentration MES", f"{sludge_mes:g} g/L")], r"I_M=\frac{V_{30}}{MES}", rf"I_M=\frac{{{sludge_vol:g}}}{{{sludge_mes:g}}}={im['IM_mL_g']:g}\ mL/g", f"{im['IM_mL_g']} mL/g")
    st.markdown("#### Sensibilité au Cm et à la température")
    cms = [round(.05 + i * .025, 3) for i in range(19)]
    fig = go.Figure()
    for temp in (10, 20, 30):
        vols, oxy = [], []
        for cm_i in cms:
            result = calc.dimensionner_boues_activees(qj, dbo_in, dbo_out, cm_i, xa, nk, nkout, cprime, temp)
            vols.append(result["volume_bassin_m3"])
            oxy.append(result["qO2_total_kg_j"])
        fig.add_trace(go.Scatter(x=cms, y=vols, mode="lines", name=f"Volume · {temp} °C", line=dict(dash="solid" if temp == 20 else "dash")))
        fig.add_trace(go.Scatter(x=cms, y=oxy, mode="lines", name=f"O₂ · {temp} °C", yaxis="y2", line=dict(dash="dot" if temp == 20 else "dashdot")))
    fig.update_layout(xaxis_title="Charge massique Cm (kg DBO₅/kg MVS/j)", yaxis=dict(title="Volume bassin (m³)"), yaxis2=dict(title="Besoins O₂ (kg/j)", overlaying="y", side="right"), legend=dict(orientation="h"), height=420)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("#### Schéma fonctionnel boues activées")
    flow_diagram("STEP", {"Boues activées": (f"Bassin {ba['volume_bassin_m3']} m³", "VERT"), "Clarificateur": ("séparation", "VERT"), "Rejet conforme": (f"DBO₅ {dbo_out:g} mg/L", assess(dbo_out, upper=35))})
    st.markdown('<div class="panel">Boucle de recirculation des boues : clarificateur → bassin d’aération. Purge : extraction des boues en excès pour maîtriser l’âge des boues.</div>', unsafe_allow_html=True)
    document_library()

elif selected == "Documents":
    st.subheader("Documents pédagogiques")
    document_library()

