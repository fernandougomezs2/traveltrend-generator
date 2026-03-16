"""Exportación a HTML y TXT."""

from typing import List, Dict
from datetime import datetime


class Exporter:
    
    def to_html(self, ideas: List[Dict], country: str, category: str) -> str:
        """Genera HTML descargable."""
        html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Ideas - {country}</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 700px; margin: 40px auto; padding: 20px; background: #f5f5f5; }}
        .box {{ background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        h1 {{ color: #1a73e8; border-bottom: 2px solid #1a73e8; }}
        h2 {{ color: #ea4335; margin-top: 30px; font-size: 1.3em; }}
        .meta {{ color: #666; font-size: 14px; margin-bottom: 20px; }}
        .idea {{ background: #f8f9fa; padding: 20px; margin: 20px 0; border-left: 4px solid #34a853; border-radius: 5px; }}
        .section {{ margin: 15px 0; }}
        .label {{ font-weight: bold; color: #1a73e8; }}
        .copy {{ background: white; padding: 15px; border-radius: 5px; white-space: pre-wrap; }}
        .slide {{ background: white; padding: 10px; margin: 5px 0; border-radius: 3px; border: 1px solid #ddd; }}
        .hashtags {{ color: #1a73e8; background: #e8f0fe; padding: 10px; border-radius: 20px; display: inline-block; }}
        .badge {{ background: #ea4335; color: white; padding: 3px 10px; border-radius: 12px; font-size: 12px; }}
        hr {{ border: none; border-top: 1px solid #ddd; margin: 20px 0; }}
    </style>
</head>
<body>
    <div class="box">
        <h1>✈️ Ideas de Contenido</h1>
        <div class="meta">{country} | {category} | {datetime.now().strftime('%d/%m/%Y')}</div>
"""
        
        for i, idea in enumerate(ideas, 1):
            t = idea['trend']
            c = idea['content']
            
            html += f"""
        <div class="idea">
            <h2>💡 Idea #{i}: {t['term']} <span class="badge">{t.get('search_volume', 'N/A')}</span></h2>
            
            <div class="section"><span class="label">🎯 Título:</span><div class="copy">{c['titulo']}</div></div>
            
            <div class="section"><span class="label">📝 Copy:</span><div class="copy">{c['copy']}</div></div>
            
            <div class="section"><span class="label">🎠 Carrusel:</span>
                {''.join(f'<div class="slide"><b>Diap. {j}:</b> {s}</div>' for j, s in enumerate(c['carrusel'], 1))}
            </div>
            
            <div class="section"><span class="label">🎬 Guión:</span><div class="copy">{c['guion']}</div></div>
            
            <div class="section"><span class="label">#️⃣ Hashtags:</span><div class="hashtags">{c['hashtags']}</div></div>
        </div>
        <hr>
"""
        
        html += """
        <div style="text-align: center; color: #999; font-size: 12px; margin-top: 30px;">
            TravelTrend Generator | Demo gratuita
        </div>
    </div>
</body>
</html>"""
        return html
    
    def to_txt(self, ideas: List[Dict], country: str, category: str) -> str:
        """Genera TXT descargable."""
        txt = f"""🎯 IDEAS DE CONTENIDO - {country.upper()}
Categoría: {category}
Fecha: {datetime.now().strftime('%d/%m/%Y')}
{'='*60}

"""
        for i, idea in enumerate(ideas, 1):
            t = idea['trend']
            c = idea['content']
            
            txt += f"""
💡 IDEA #{i}: {t['term']}
📈 Volumen: {t.get('search_volume', 'N/A')}
{'─'*60}

🎯 TÍTULO:
{c['titulo']}

📝 COPY:
{c['copy']}

🎠 CARRUSEL:
{chr(10).join(f'{j}. {s}' for j, s in enumerate(c['carrusel'], 1))}

🎬 GUIÓN:
{c['guion']}

#️⃣ HASHTAGS:
{c['hashtags']}

{'='*60}

"""
        return txt