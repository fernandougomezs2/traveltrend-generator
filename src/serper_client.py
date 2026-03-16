"""Cliente Serper API - Google Trends."""

import requests
from typing import List, Dict, Tuple
import xml.etree.ElementTree as ET


class SerperClient:
    BASE_URL = "https://google.serper.dev"
    
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("SERPER_API_KEY está vacío. Configura .streamlit/secrets.toml")
        self.api_key = api_key
        self.headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json"
        }
    
    def get_trending_searches(self, country_code: str = "mx", limit: int = 5) -> Tuple[List[Dict], str]:
        """Obtiene tendencias de búsqueda para un país.
        Retorna (trends, source) donde source es: serper | gtrends_rss | mock.
        """
        endpoint = f"{self.BASE_URL}/trends/trending-searches"
        
        payload = {
            "country": country_code,
            "type": "trending-searches"
        }
        
        try:
            response = requests.post(
                endpoint,
                headers=self.headers,
                json=payload,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            trends = data.get("trendingSearches", [])[:limit]
            
            return ([
                {
                    "rank": i,
                    "term": t.get("title", "Sin título"),
                    "search_volume": t.get("searchVolume", "N/A"),
                    "related_queries": t.get("relatedQueries", [])[:3]
                }
                for i, t in enumerate(trends, 1)
            ], "serper")
            
        except Exception as e:
            print(f"Error Serper: {e}")
            try:
                rss_trends, geo = self._get_trends_rss(country_code, limit)
                if rss_trends:
                    return (rss_trends, f"gtrends_rss:{geo}")
            except Exception as rss_err:
                print(f"Error Google Trends RSS: {rss_err}")
            return (self._mock_trends(limit), "mock")
    
    def _get_trends_rss(self, country_code: str, limit: int) -> Tuple[List[Dict], str]:
        """Backup real: Google Trends RSS (sin API key)."""
        geo = (country_code or "US").upper()
        url = f"https://trends.google.com/trending/rss?geo={geo}"
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        root = ET.fromstring(response.text)
        items = root.findall(".//item")[:limit]
        
        trends = []
        for i, item in enumerate(items, 1):
            title = item.findtext("title") or "Sin título"
            trends.append({
                "rank": i,
                "term": title,
                "search_volume": "N/A",
                "related_queries": []
            })
        return trends, geo
    
    def _mock_trends(self, limit: int) -> List[Dict]:
        """Tendencias de respaldo si falla la API."""
        mocks = [
            {"rank": 1, "term": "vuelos baratos a Cancún", "search_volume": "100K+"},
            {"rank": 2, "term": "mejores playas de México", "search_volume": "50K+"},
            {"rank": 3, "term": "visa Europa 2025", "search_volume": "40K+"},
            {"rank": 4, "term": "airbnb vs hotel", "search_volume": "30K+"},
            {"rank": 5, "term": "maleta perfecta", "search_volume": "25K+"}
        ]
        return mocks[:limit]
