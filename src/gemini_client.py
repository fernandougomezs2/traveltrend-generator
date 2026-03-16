"""Cliente Google Gemini - Generación de contenido."""

import json
from typing import Dict, List
import google.generativeai as genai


class GeminiClient:
    
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("GEMINI_API_KEY está vacío. Configura .streamlit/secrets.toml")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
    
    def generate_content(self, trend: Dict, category: str, country: str) -> Dict:
        """Genera contenido viral para una tendencia."""
        
        prompt = f"""Eres experto en marketing de viajes. Crea contenido viral para Instagram/Facebook.

TENDENCIA: "{trend['term']}"
CATEGORÍA: {category}
PAÍS: {country}

Genera:
1. Título viral (máx 8 palabras, hook irresistible)
2. Copy para post (150 palabras, emojis, CTA)
3. Carrusel de 5 diapositivas
4. Guión de reel (30 segundos)
5. 10 hashtags mixtos

Responde en JSON válido:
{{
    "titulo": "...",
    "copy": "...",
    "carrusel": ["...", "...", "...", "...", "..."],
    "guion": "...",
    "hashtags": "..."
}}"""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config={'temperature': 0.8, 'max_output_tokens': 1200}
            )
            
            # Limpiar y parsear JSON
            text = response.text
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
            
            result = json.loads(text.strip())
            
            # Defaults si faltan campos
            return {
                "titulo": result.get("titulo", f"🔥 {trend['term']}"),
                "copy": result.get("copy", "¡Descubre más! ✈️"),
                "carrusel": result.get("carrusel", ["Slide 1", "Slide 2", "Slide 3", "Slide 4", "Slide 5"]),
                "guion": result.get("guion", "Hook + contenido + CTA"),
                "hashtags": result.get("hashtags", "#viajes #travel")
            }
            
        except json.JSONDecodeError as e:
            print("Error Gemini: respuesta no es JSON válido.")
            print(f"Detalle JSON: {e}")
            print("Texto crudo devuelto por el modelo:")
            print(text[:2000])
            return self._fallback(trend['term'])
        except Exception as e:
            print(f"Error Gemini: {e}")
            return self._fallback(trend['term'])
    
    def _fallback(self, term: str) -> Dict:
        """Contenido de respaldo."""
        return {
            "titulo": f"🔥 {term}: Todo lo que necesitas saber",
            "copy": f"¿Viste que {term} está trending? ✈️\n\nTe tengo la guía completa que nadie más te da. Guarda este post y comparte con tu compa de aventuras. 👇\n\n¿Te animas a ir? Comenta si ya fuiste o planeas ir. 🌍",
            "carrusel": [
                f"📍 {term}",
                "❌ Errores comunes",
                "✅ Tips pros",
                "💰 Presupuesto real",
                "🎯 Checklist final"
            ],
            "guion": f"[0-5s] Texto: 'Nadie te dice esto de {term}'\n[5-15s] Mostrar problema\n[15-25s] Revelar hack\n[25-30s] CTA: Sígueme + link",
            "hashtags": f"#viajes #travel #{term.replace(' ', '')} #traveltips #viajeros #wanderlust #explore #instatravel"
        }
    
    def batch_generate(self, trends: List[Dict], category: str, country: str) -> List[Dict]:
        """Genera contenido para múltiples tendencias."""
        return [
            {"trend": t, "content": self.generate_content(t, category, country)}
            for t in trends
        ]
