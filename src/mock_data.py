"""Datos de prueba - 0 API calls, 0 costo."""

MOCK_TRENDS = [
    {
        "rank": 1,
        "term": "vuelos baratos a Cancún",
        "search_volume": "100K+",
        "related_queries": ["hoteles Cancún", "qué hacer en Cancún"]
    },
    {
        "rank": 2,
        "term": "mejores playas de México",
        "search_volume": "50K+",
        "related_queries": ["playas económicas", "playas sin turistas"]
    },
    {
        "rank": 3,
        "term": "visa para Europa 2025",
        "search_volume": "40K+",
        "related_queries": ["requisitos visa Schengen", "cita embajada"]
    },
    {
        "rank": 4,
        "term": "airbnb vs hotel",
        "search_volume": "30K+",
        "related_queries": ["mejor opción", "ahorrar en hospedaje"]
    },
    {
        "rank": 5,
        "term": "maleta de mano perfecta",
        "search_volume": "25K+",
        "related_queries": ["qué llevar", "tamaño permitido"]
    }
]


def get_mock_content(trend_term: str, category: str) -> dict:
    """Genera contenido mock variado según la tendencia."""
    
    templates = {
        "destinos": {
            "titulo": f"🔥 {trend_term}: Guía 2025 que nadie te da",
            "copy": f"""¿Planeas ir a {trend_term}? ✈️

Te tengo la guía que me hubiera ahorrado $3,000 y 5 horas de investigación.

Lo que incluye:
✅ Mejores fechas (no, no es en verano)
✅ Zonas donde sí quedan hoteles baratos
✅ El error #1 que cometen todos los turistas

👉 Guarda este post
👉 Etiqueta a tu compa de viaje
👉 Comenta si ya fuiste o planeas ir

¿Dudas? Mándame DM y te ayudo 💬""",
            "carrusel": [
                f"📍 {trend_term}: Lo básico",
                "❌ Errores que cuestan caro",
                "✅ Tips que solo saben locales",
                "💰 Presupuesto real 2025",
                "🎯 Tu checklist final"
            ],
            "guion": "\n".join([
                f'[0-3s] Texto: "Me estafaron en {trend_term}"',
                "[3-10s] Mostrar el error común con cara de decepción",
                "[10-20s] Revelar el tip secreto que cambia todo",
                '[20-25s] Mostrar resultado: "Así ahorré $2,000"',
                '[25-30s] CTA: "Sígueme + link en bio para la guía completa"'
            ]),
            "hashtags": f"#viajes #{trend_term.replace(' ', '')} #travel #mexico #wanderlust #traveltips #viajeros #explore #instatravel #vacaciones2025"
        },
        
        "tips de viaje": {
            "titulo": f"😎 {trend_term}: El hack que las aerolíneas odian",
            "copy": f"""¿Cansado de pagar de más por {trend_term}? 💸

Este truco me ha ahorrado $15,000 en el último año. Y no, no es usar incógnito (eso ya todos lo saben).

Lo mejor: toma 2 minutos y funciona en cualquier aerolínea.

Pasos:
1️⃣ [Paso revelado en el carrusel]
2️⃣ [Segundo paso]
3️⃣ Listo, precio más bajo garantizado

💬 ¿Te funcionó? Cuéntame en comentarios
📌 Guarda para tu próximo viaje
👥 Comparte con tu compa ahorrador""",
            "carrusel": [
                f"🎯 El problema: {trend_term} caro",
                "🔍 Paso 1: Buscar en [secreto]",
                "⚡ Paso 2: El truco del VPN",
                "💰 Resultado: 40% menos",
                "📲 Guarda y comparte"
            ],
            "guion": "\n".join([
                '[0-3s] Texto grande: "Me bloquearon por esto"',
                "[3-8s] Mostrar precio normal: $8,500 😰",
                "[8-15s] Hacer el truco en pantalla (rápido)",
                "[15-22s] Mostrar nuevo precio: $4,200 🤯",
                '[22-30s] CTA: "Sígueme para más hacks ilegales (legalmente)"'
            ]),
            "hashtags": f"#viajes #travelhacks #{trend_term.replace(' ', '')} #ahorro #vuelosbaratos #traveltips #wanderlust #viajeros #tipsdeviaje #instatravel"
        },
        
        "default": {
            "titulo": f"🔥 {trend_term}: Todo lo que necesitas saber en 2025",
            "copy": f"""¿Viste que {trend_term} está trending ahora? 📈

Te tengo la guía completa que nadie más te da. Guarda este post y comparte con tu compa de aventuras.

¿Te animas a probarlo? Comenta si ya fuiste o planeas ir 🌍

#viajes #travel #{trend_term.replace(' ', '')}""",
            "carrusel": [
                f"📍 {trend_term}",
                "❌ Errores comunes",
                "✅ Tips pros",
                "💰 Presupuesto real",
                "🎯 Checklist final"
            ],
            "guion": f"""[0-5s] Texto: "Nadie te dice esto de {trend_term}"
[5-15s] Mostrar problema común
[15-25s] Revelar solución/hack
[25-30s] CTA: Sígueme para más""",
            "hashtags": f"#viajes #travel #{trend_term.replace(' ', '')} #traveltips #viajeros #wanderlust #explore #travelgram #instatravel #viajaresvivir"
        }
    }
    
    # Seleccionar template según categoría
    if category in templates:
        return templates[category].copy()
    return templates["default"].copy()
