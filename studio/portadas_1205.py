"""xGol — portadas de las 4 ideas del 5 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1205.py (nflverse pbp 2026 sem 1–13).
1) NFL sem 13 dom 6 dic 12:00 CDMX, Jaguars (8-3) en Bears (9-2). v0: JAX 58.9% (80%: 49–68). JAX EPA neta 3.º, CHI 8.º; def carrera JAX 1.º, CHI 28.º. CHI P(≥9 vict | diferencial +6.3) = 0.26. v0 2026 fuera de muestra: 88 de 131 (67%), Brier 0.221.
2) Premier J14 dom 6 dic 10:30 CDMX, Tottenham vs Arsenal. Europa v0: TOT 36.3 / E 25.5 / ARS 38.1 (80% ARS 28–48). Arsenal ganó los últimos 5 derbis (ESPN): con P de hoy, 5 seguidos = 0.008. ARS 30 pts vs 25.0 esperados por goles (P = 0.16).
3) LaLiga J15 dom 6 dic 14:00 CDMX, Atlético vs Betis. Europa v0: ATM 56.5 / E 21.9 / BET 21.6 (80% ATM 45–68). Betis 27 pts vs 22.0 esperados por goles (P = 0.18); 5.º por diferencia de goles ajustada.
4) NFL rompemitos: partidos cerrados (≤8 pts). 2010–2025, 74 equipos con ≥75% en ≥4 cerrados hasta sem 12: después 57.4% (127 de 223; IC95 50–64%). r antes–después 0.11; con diferencial en la regresión, t = 0.34.
   Denver 8-3 con +4 de diferencia total, 6-0 en cerrados; P(≥8 vict | dif) = 0.13. Dom 6 dic 15:05 CDMX vs Miami (1-10): v0 DEN 66.1% (80%: 59–73)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1205")
LEGAL_NFL = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0); contexto: SI, Bears Wire, Bear Goggles."
LEGAL_NFL4 = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0), temporadas 2010–2026."
LEGAL_PL = "Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: VAVEL, fpldave, worldinsport; contexto: ESPN."
LEGAL_LL = "Análisis independiente, no afiliado a LaLiga ni a los clubes. No es recomendación de apuesta. Tabla: My Football Facts (4 dic); horario: Sport News Africa, Starting 11."


def covers():
    return {
        "1-nfl-jax-chi": slide(1, 6, "NFL · Semana 13 · Domingo 6 dic · 12:00 CDMX · Chicago",
            "Chicago va 9-2, pero nuestro modelo ve mejor a Jacksonville: 59 de cada 100",
            [Matchup("Jaguars", "8-3", "Bears", "9-2", sep="visita a · récord"),
             Stats([("59%", "Jacksonville (80%: 49–68%)", ACC),
                    ("3.º vs 8.º", "puntos que suma cada jugada, neto: Jaguars vs Bears", GHOST),
                    ("26 de 100", "veces un equipo con los puntos de Chicago ganaría 9 de 11", AMBER)])],
            takeaway="Defensa contra la carrera: Jaguars n.º 1, Bears n.º 28. Chicago va 5-1 en partidos cerrados. ¿Récord o realidad?",
            style="cover", method=LEGAL_NFL, title_size=52),
        "2-pl-tot-ars": slide(1, 6, "Premier League · Jornada 14 · Domingo 6 dic · 10:30 CDMX",
            "Arsenal ganó los últimos 5 derbis de Londres. Con el nivel de hoy, eso pasaría menos de 1 vez en 100",
            [Matchup("Tottenham", "8.º · 19 pts", "Arsenal", "1.º · 30 pts", sep="recibe a · tabla"),
             Stats([("38%", "Arsenal (80%: 28–48%); Spurs 36%", ACC),
                    ("30 vs 25", "puntos de Arsenal vs los que valen sus goles (P = 0.16)", AMBER),
                    ("5", "bajas de Tottenham en ataque y banda (ESPN)", NEG)])],
            takeaway="El líder llega como favorito ligero, no claro: el modelo xGol casi lo ve parejo. ¿Pesa la historia o la casa?",
            style="cover", method=LEGAL_PL, title_size=46),
        "3-ll-atm-bet": slide(1, 6, "LaLiga · Jornada 15 · Domingo 6 dic · 14:00 CDMX · Madrid",
            "Betis es 4.º con 27 puntos, pero sus goles valen 22. El Atlético lo recibe con 57%",
            [Matchup("Atlético", "3.º · 34 pts", "Betis", "4.º · 27 pts", sep="recibe a · tabla"),
             Stats([("57%", "Atlético (80%: 45–68%); Betis 22%", ACC),
                    ("18 de 100", "veces sumaría 27+ un equipo con los goles de Betis (21-17)", AMBER),
                    ("0.93", "goles recibidos por partido del Atlético; la liga: 1.48", GHOST)])],
            takeaway="Por diferencia de goles, Betis es el 5.º mejor, no el 4.º. ¿Le alcanza para sacar algo del Metropolitano?",
            style="cover", method=LEGAL_LL, title_size=50),
        "4-nfl-cerrados": slide(1, 6, "NFL · Rompemitos · Dom 6 dic · Miami en Denver · 15:05 CDMX",
            "Denver va 6-0 en partidos cerrados. Desde 2010, los equipos así ganan solo 57% de los siguientes",
            [Hero("6-0", "Denver en partidos decididos por 8 o menos; va 8-3 con +4 puntos en total", ACC),
             Stats([("83% → 57%", "74 equipos 'clutch' (2010–2025): antes y después de la semana 12", AMBER),
                    ("13 de 100", "veces un equipo con +4 de diferencia ganaría 8 de 11", GHOST),
                    ("66%", "Denver el domingo (80%: 59–73%)", ACC)])],
            takeaway="Ganar cerrados se parece más a lanzar monedas que a un talento: la diferencia de puntos predice más del doble. ¿Se acaba la magia?",
            style="cover", method=LEGAL_NFL4, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
