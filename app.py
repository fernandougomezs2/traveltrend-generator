"""TravelTrend Generator - MVP Demo (con modo gratuito)."""

import streamlit as st
from datetime import datetime

from src.config import APP_NAME, APP_ICON, COUNTRIES, CATEGORIES, SERPER_API_KEY, GEMINI_API_KEY
from src.content_generator import ContentGenerator
from src.export import Exporter


# Config
st.set_page_config(page_title=f"{APP_NAME} - Demo", page_icon=APP_ICON, layout="wide")

# CSS
st.markdown("""
<style>
    .title { font-size: 2.5rem; font-weight: bold; color: #1a73e8; text-align: center; }
    .subtitle { text-align: center; color: #666; margin-bottom: 2rem; }
    .stButton>button { width: 100%; height: 3rem; font-size: 1.1rem; font-weight: bold; }
    .demo-badge { background: #34a853; color: white; padding: 5px 15px; border-radius: 20px; font-size: 0.9rem; }
    .real-badge { background: #ea4335; color: white; padding: 5px 15px; border-radius: 20px; font-size: 0.9rem; }
    .idea-box { background: #f8f9fa; padding: 20px; border-radius: 10px; border-left: 4px solid #34a853; margin: 15px 0; }
    .trend-badge { background: #ea4335; color: white; padding: 5px 12px; border-radius: 15px; font-size: 0.8rem; }
    .section-title { font-weight: bold; color: #1a73e8; margin-top: 15px; }
    .copy-box { background: white; padding: 15px; border-radius: 5px; border: 1px solid #ddd; white-space: pre-wrap; }
    .slide { background: white; padding: 10px; margin: 5px 0; border-radius: 5px; border: 1px solid #e0e0e0; }
    .hashtags { color: #1a73e8; background: #e8f0fe; padding: 10px 15px; border-radius: 20px; display: inline-block; }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(f'<div class="title">{APP_ICON} {APP_NAME}</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Ideas virales basadas en tendencias de viajes</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuración")
    
    # MODO DEMO (clave para no gastar)
    st.subheader("🧪 Modo de operación")
    demo_mode = st.checkbox("Usar modo DEMO (gratis)", value=True)
    
    if demo_mode:
        st.markdown('<span class="demo-badge">✅ DEMO: $0 costo</span>', unsafe_allow_html=True)
        st.caption("Usa datos de prueba. 0 API calls.")
    else:
        st.markdown('<span class="real-badge">⚠️ REAL: Consume APIs</span>', unsafe_allow_html=True)
        st.caption("Usa Serper + Gemini. ~5-10 créditos.")
        
        # Verificar keys solo si es modo real
        if not SERPER_API_KEY or not GEMINI_API_KEY:
            st.error("Faltan API keys en secrets.toml")
    
    st.divider()
    
    # Configuración normal
    country = st.selectbox("🌍 País", list(COUNTRIES.keys()))
    category = st.selectbox("✈️ Categoría", CATEGORIES)
    
    st.divider()
    st.info("**Límites:**\n- Demo: Ilimitado\n- Serper: 100 búsquedas/mes\n- Gemini: 60 req/min")

# Botón generar (bloquea si faltan keys en modo real)
missing_keys = (not SERPER_API_KEY or not GEMINI_API_KEY)
disable_generate = (not demo_mode) and missing_keys

# Aviso si el botón está bloqueado
if disable_generate:
    st.warning("Para usar modo REAL, agrega tus API keys en .streamlit/secrets.toml o activa modo DEMO.")

if st.button("✨ GENERAR IDEAS DE HOY", type="primary", disabled=disable_generate):
    with st.spinner("🔍 Analizando tendencias..."):
        try:
            # Pasar modo demo al generador
            gen = ContentGenerator(demo_mode=demo_mode)
            ideas, source = gen.generate(COUNTRIES[country], category, country)
            
            st.session_state['ideas'] = ideas
            st.session_state['demo_mode'] = demo_mode
            st.session_state['source'] = source
            
            mode_text = "DEMO" if demo_mode else "REAL"
            st.success(f"✅ {len(ideas)} ideas generadas ({mode_text})")
            
        except Exception as e:
            st.error(f"Error: {e}")
            if not demo_mode:
                st.info("💡 Tip: Activa modo DEMO para probar sin APIs")

# Mostrar ideas
if 'ideas' in st.session_state:
    ideas = st.session_state['ideas']
    is_demo = st.session_state.get('demo_mode', True)
    source = st.session_state.get('source', "demo" if is_demo else "serper")
    
    st.divider()
    
    # Indicador de modo
    if is_demo:
        st.info("🧪 **Modo Demo**: Estas son tendencias de ejemplo. Activa 'modo real' para datos actuales de Google Trends.")
    else:
        if source == "serper":
            st.success("🔥 **Datos reales**: Tendencias actuales de Google Trends (Serper)")
        elif source.startswith("gtrends_rss"):
            geo = source.split(":", 1)[1] if ":" in source else ""
            geo_text = f" ({geo})" if geo else ""
            st.warning(f"⚠️ **Backup real**: Usando Google Trends RSS{geo_text} porque Serper falló.")
        elif source == "mock":
            st.error("❗ **Fallback**: No se pudieron obtener tendencias reales. Se usaron datos de ejemplo.")
    
    st.subheader("💡 Tus Ideas de Contenido")
    
    tabs = st.tabs([f"Idea {i+1}" for i in range(len(ideas))])
    
    for tab, idea in zip(tabs, ideas):
        with tab:
            t, c = idea['trend'], idea['content']
            
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"### 🔥 {t['term']}")
            with col2:
                st.markdown(f'<span class="trend-badge">📈 {t.get("search_volume", "N/A")}</span>', unsafe_allow_html=True)
            
            with st.expander("🎯 Título Viral", expanded=True):
                st.markdown(f"**{c['titulo']}**")
                st.code(c['titulo'], language=None)
            
            with st.expander("📝 Copy para Post"):
                st.markdown(c['copy'])
                st.code(c['copy'], language=None)
            
            with st.expander("🎠 Estructura del Carrusel"):
                for i, slide in enumerate(c['carrusel'], 1):
                    st.markdown(f'<div class="slide"><b>Diap. {i}:</b> {slide}</div>', unsafe_allow_html=True)
            
            with st.expander("🎬 Guión para Reel"):
                st.text(c['guion'])
            
            with st.expander("#️⃣ Hashtags"):
                st.markdown(f'<div class="hashtags">{c["hashtags"]}</div>', unsafe_allow_html=True)
                st.code(c['hashtags'], language=None)
    
    # Exportación
    st.divider()
    st.subheader("📤 Descargar Ideas")
    
    exporter = Exporter()
    html = exporter.to_html(ideas, country, category)
    txt = exporter.to_txt(ideas, country, category)
    
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.download_button("📄 Descargar HTML", html, 
                          f"ideas_{COUNTRIES[country]}_{datetime.now().strftime('%Y%m%d')}.html",
                          "text/html", use_container_width=True)
        st.caption("Para ver en navegador")
    
    with c2:
        st.download_button("📝 Descargar TXT", txt,
                          f"ideas_{COUNTRIES[country]}_{datetime.now().strftime('%Y%m%d')}.txt",
                          "text/plain", use_container_width=True)
        st.caption("Para copiar y pegar")
    
    with c3:
        if st.button("📋 Copiar todo", use_container_width=True):
            st.code(txt, language=None)
            st.caption("Selecciona y copia con Ctrl+C")

# Footer
st.divider()
st.caption(f"<div style='text-align: center;'>{APP_ICON} {APP_NAME} | Demo gratuita | Modo demo: ilimitado</div>", unsafe_allow_html=True)
