"""Orquestador con modo DEMO gratuito."""

from typing import List, Dict, Tuple
from .config import NUM_TRENDS, SERPER_API_KEY, GEMINI_API_KEY
from .mock_data import MOCK_TRENDS, get_mock_content


class ContentGenerator:
    """Genera ideas: modo demo (gratis) o modo real (APIs)."""
    
    def __init__(self, demo_mode: bool = True):
        self.demo_mode = demo_mode
        
        if not demo_mode:
            # Solo cargar APIs si es modo real
            from .serper_client import SerperClient
            from .gemini_client import GeminiClient
            self.serper = SerperClient(SERPER_API_KEY)
            self.gemini = GeminiClient(GEMINI_API_KEY)
    
    def generate(self, country_code: str, category: str, country_name: str) -> Tuple[List[Dict], str]:
        """Genera ideas según el modo. Retorna (ideas, source)."""
        if self.demo_mode:
            return (self._generate_demo(category), "demo")
        
        # Modo real: consume APIs
        trends, source = self.serper.get_trending_searches(country_code, NUM_TRENDS)
        return (self.gemini.batch_generate(trends, category, country_name), source)
    
    def _generate_demo(self, category: str) -> List[Dict]:
        """Modo demo: 0 API calls, contenido realista."""
        ideas = []
        
        for trend in MOCK_TRENDS:
            content = get_mock_content(trend["term"], category)
            
            # Personalizar según la tendencia específica
            content["titulo"] = content["titulo"].replace(
                trend["term"].split()[-1],  # Última palabra
                trend["term"]
            )
            
            ideas.append({
                "trend": trend,
                "content": content
            })
        
        return ideas
