"""Tableau de bord du projet solaire de Safi.

Lancer avec : streamlit run app/app.py
Une page par membre ; chacun complète la sienne.
"""
import streamlit as st

st.set_page_config(page_title="Solaire Safi", layout="wide")
st.title("Prévision photovoltaïque et détection d'anomalies — Safi")

page = st.sidebar.radio("Page", ["Prévision", "Alertes", "Journées types"])

if page == "Prévision":
    st.header("Production prévue vs réelle")
    st.caption("Responsable : Ali KHARBOUCHE")
    st.info("À compléter : courbe prévu / réel, erreur MAE, explication SHAP.")

elif page == "Alertes":
    st.header("Alertes de panne")
    st.caption("Responsable : Yasser EL-ABBADI")
    st.info("À compléter : liste des alertes, détection supervisée vs Isolation Forest, explication SHAP.")

else:
    st.header("Journées types")
    st.caption("Responsable : Yasser OURAHOU")
    st.info("À compléter : groupes de journées (K-Means, DBSCAN), projection ACP, risque de journée faible.")
