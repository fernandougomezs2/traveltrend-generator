# ✈️ TravelTrend Generator

Genera ideas de contenido viral de viajes basadas en tendencias reales.

## Setup

1. Clonar repo
2. Crear `.streamlit/secrets.toml`:
   ```toml
   SERPER_API_KEY = "tu_key"
   GEMINI_API_KEY = "tu_key"
   ```
3. Crear entorno virtual e instalar dependencias
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Mac/Linux:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```
4. Ejecutar la app
   ```bash
   streamlit run app.py
   ```

## Producción (Streamlit Cloud)

1. Sube el repo a GitHub (sin secretos).
2. En Streamlit Cloud, agrega en **Settings → Secrets**:
   ```toml
   SERPER_API_KEY = "tu_key"
   GEMINI_API_KEY = "tu_key"
   ```
3. Deploy con `app.py` como entrypoint.
