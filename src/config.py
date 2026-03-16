"""Configuración centralizada."""

import streamlit as st

# API Keys (con fallback seguro)
try:
    SERPER_API_KEY = st.secrets.get("SERPER_API_KEY", "")
    GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", "")
except (FileNotFoundError, AttributeError):
    import os
    SERPER_API_KEY = os.getenv("SERPER_API_KEY", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# App
APP_NAME = "TravelTrend Generator"
APP_ICON = "✈️"

# Países (código ISO para Serper)
COUNTRIES = {
    "México": "mx",
    "Estados Unidos": "us",
    "España": "es",
    "Colombia": "co",
    "Argentina": "ar",
    "Chile": "cl"
}

# Categorías
CATEGORIES = [
    "destinos",
    "visas",
    "tips de viaje",
    "hoteles",
    "vuelos baratos",
    "comida local"
]

NUM_TRENDS = 5
