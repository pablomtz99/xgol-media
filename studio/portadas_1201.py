"""xGol — portadas de las 4 ideas del 1 dic. Diseño v7. Sin xgol-data (repo no adjunto en esta corrida); nflverse SÍ (2026 hasta semana 12 completa).
1) Liga MX semifinal ida mié 2 dic 20:00 CDMX, Toluca (5.º) vs Cruz Azul (2.º), Nemesio Diez (Claro Sports). Liga MX v0: TOL 47.6/23.4/28.8; Cruz Azul avanza 55.7% (80%: 37–73).
   P(avanza CAZ | ida): TOL +1 → 44%; TOL +2 → 22.5%; empate → 68%. Altura: localía 0.60 → CAZ 51.7%. (ligamx_tol_caz_1201.py)
2) NFL: Panthers 6-5 lideran NFC Sur por 3. Monte Carlo v0 200k: CAR división 91.2% (80%: 86–96); ESPN Analytics 79% (AP). Histórico 2010-25: líderes por ≥3 con 5-6 por jugar 34 de 34 (IC95 90–100), ninguno con ≤7 victorias.
   CAR +3 de diferencial, Pitágoras 5.6 de 11. Dom 6 en MIN (8-3): CAR 49.6% (80%: 41–59). (models/nfl_car_div_1201.py)
3) NBA mar 1 dic 22:00 CDMX, Timberwolves (15-6, +10.1) en Trail Blazers (14-6, +7.0). v1 simplificado: POR 47.7% (80%: 36–60); sin Edwards (−4 supuesto) 58.5%.
   Subida vs 2025-26: POR +6.6 pts (z = 2.37, p = 0.009); MIN +7.1 (p = 0.004). Récord POR acorde a diferencial (14.6 esperado). (models/nba_min_por_1201.py)
4) Premier J13 mié 2 dic 14:15 CDMX, Newcastle (12.º, 16) vs Man Utd (19.º, 8). Europa v0: NEW 57.5/22.4/20.2 (80% NEW 44–70). MUN 8 pts vs 9.1 por goles (P = 0.63);
   27 GC en 12 vs 16.5 de la liga (p = 0.011, sobrevive BH de 3). (models/epl_new_mun_1201.py)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1201")
LEGAL_NFL = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse; contexto: AP, Sky Sports."
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y diferencial: ESPN; bajas: iHeart, Heavy."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Fechas: Claro Sports; resultados: SI, La Razón."
LEGAL_EPL = "Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla y bajas: ESPN, NBC Sports, Sports Mole."


def covers():
    return {
        "1-ligamx-tol-caz": slide(1, 6, "Liga MX · Semifinal ida · Miércoles 2 dic · 20:00 CDMX · Toluca",
            "Si Toluca gana 1-0 en casa, Cruz Azul todavía pasa 44 de cada 100 veces",
            [Matchup("Toluca", "5.º · 27 pts", "Cruz Azul", "2.º · 32 pts", sep="recibe a · tabla"),
             Stats([("48%", "gana Toluca la ida (80%: 36–60%)", ACC),
                    ("56%", "avanza Cruz Azul (80%: 37–73%)", ACC),
                    ("2 goles", "lo que Toluca necesita para ser favorito claro", AMBER)])],
            takeaway="El empate global es de Cruz Azul por ser mejor ubicado. Simulamos 400,000 series con la altura del Nemesio. ¿Le alcanza a Toluca?",
            style="cover", method=LEGAL_MX, title_size=54),
        "2-nfl-car-division": slide(1, 6, "NFL · NFC Sur · Tras el 38-20 en Tampa · Semana 13",
            "34 de 34 líderes con 3 juegos de ventaja ganaron su división. Ninguno iba 6-5",
            [Matchup("Panthers", "6-5", "Rivales", "3-8 los tres", sep="ventaja · récord"),
             Stats([("91%", "Carolina campeón de división (80%: 86–96%)", ACC),
                    ("+3", "puntos de diferencia en 11 juegos", AMBER),
                    ("50%", "gana Carolina en Minnesota (8-3)", GHOST)])],
            takeaway="Simulamos 200,000 finales de temporada con nuestro modelo. Su récord es real, pero modesto. ¿Campeón con 9 victorias?",
            style="cover", method=LEGAL_NFL, title_size=54),
        "3-nba-min-por": slide(1, 6, "NBA · Martes 1 dic · 22:00 CDMX · Timberwolves en Trail Blazers",
            "Portland sumó 6.6 puntos por partido a su nivel del año pasado. Sin Edwards enfrente, nuestro modelo le da 58%",
            [Matchup("Timberwolves", "15-6", "Trail Blazers", "14-6", sep="visita a · récord"),
             Stats([("48%", "gana Portland si Edwards jugara (80%: 36–60%)", GHOST),
                    ("58%", "gana Portland con Edwards fuera (rodilla)", ACC),
                    ("p = 0.009", "la mejora de Portland no es casualidad", AMBER)])],
            takeaway="Morant llegó en junio y Portland va 14-6, justo lo que dicen sus puntos. Lillard está en duda. ¿Es real el arranque?",
            style="cover", method=LEGAL_NBA, title_size=48),
        "4-epl-new-mun": slide(1, 6, "Premier League · Jornada 13 · Miércoles 2 dic · 14:15 CDMX",
            "Manchester United no tiene mala suerte: sus goles dicen 9 puntos y tiene 8. Su defensa sí es extrema",
            [Matchup("Newcastle", "12.º · 16 pts", "Man United", "19.º · 8 pts", sep="recibe a · tabla"),
             Stats([("57%", "gana Newcastle (80%: 44–70%)", ACC),
                    ("27", "goles recibidos en 12; la media de la liga: 16.5", NEG),
                    ("p = 0.011", "eso no es azar (sobrevive corrección)", AMBER)])],
            takeaway="Pochettino arrancó con dos 0-4 y sin Maguire, Sesko ni Ugarte. ¿Toca fondo en St James' Park?",
            style="cover", method=LEGAL_EPL, title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok", OUT)
