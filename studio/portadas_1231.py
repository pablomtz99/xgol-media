"""xGol — portadas de las 4 ideas del 31 dic. Diseño v7. Sin xgol-data. Cálculos: models/ideas_1231.py.
1) NFL dom 3 ene 15:25 CDMX, Lions (12-3) en Bears (12-3): el que gana se lleva la NFC Norte (patriots.com escenarios sem 17; SI, A to Z, Sun-Times).
   Nuestro modelo NFL: CHI 52.7% (80%: 45–60); con bajas de DET (Sewell, Miller, Hutchinson, Campbell, Branch; supuesto −2) 58.5%. Ambos pitagórica 9.6 con 12 V.
   Cerrados DET 8-2 (P = 0.055), CHI 7-2 (0.090). Histórico 2010–25: 39 equipos con ≥2 V sobre su pitagórica tras 15 → ganan 44.2% del resto (pitagórica 55.5%).
   Persistencia en cerrados r = 0.04 (p = 0.45, n = 389). Semana 12: CHI 39-35 en DET. CHI 7-1 en casa. P(una posesión) 44.6%.
2) NFL dom 3 ene 19:20 CDMX, Broncos (11-4) en Patriots (8-7). NE 51.2% (80%: 41–61). DEN 14.º por rendimiento neto; pitagórica 8.4; cerrados 8-1 (P = 0.0195).
   MC con su margen (+2.3/p): P(≥11 de 15) = 0.148. DEN ya en playoffs; NE se clasifica con victoria + derrota de CLE (patriots.com). NE perdió 0-34 ante NYJ.
3) Premier dom 3 ene 10:30 CDMX, Man City (2.º, 35) vs Tottenham (12.º, 24). Europa v0: MCI 54 / E 23 / TOT 23 (80% MCI 43–65). Título (Monte Carlo, calendario restante
   aproximado como un cruce por pareja con localía al azar — supuesto): ARS 53%, BHA 30%, MCI 11%; City gana 2-0 → 14%; pierde → 7%. Spurs sin Simons, Odobert, Sávio, Mudryk, Adarabioyo
   (footballdream 26 dic, Squawka 30 dic). City 3 empates en 5: P = 0.079.
4) Premier sáb 2 ene 06:30 CDMX, Brighton (3.º, 34; DG +25, mejor de la liga) vs Man Utd (15.º, 17). BHA 75 / E 15 / MUN 10 (80% BHA 64–84).
   Brighton 34 pts vs 41.2 por goles: P(≤34) = 0.085; con 20 equipos 0.83 → indicio débil, no probado. Menos goles recibidos (12) y más anotados (37)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1231")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: footballwebpages y Sky (tras el 30 dic; 18 partidos por equipo). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango 80% por remuestreo. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–16). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 137 de 206. ")


def covers():
    return {
        "1-nfl-det-chi": slide(1, 6, "NFL · Domingo 3 de enero · 15:25 CDMX · Final de división",
            "Dos 12-3 que juegan como 10-5. Final por la NFC Norte: Chicago gana 53 de cada 100",
            [Matchup("Lions", "12-3", "Bears", "12-3", sep="visitan a · récord"),
             Stats([("9.6", "victorias que dan sus puntos", AMBER),
                    ("44%", "ganan luego equipos así (n=39)", NEG),
                    ("52.7%", "Bears (80%: 45–60)", ACC)])],
            takeaway="Detroit llega sin sus dos tackles, sin Hutchinson y con 3 días menos de descanso. Chicago ganó 39-35 en Detroit. ¿Volado o ventaja clara?",
            style="cover", method=LEGAL_NFL + "Lions 47.3%; con bajas de Detroit (supuesto −2 puntos) Bears 58.5%. Histórico 2010–2025: equipos con 2+ victorias sobre su pitagórica tras 15 partidos "
                                              "ganan 44.2% del resto (su pitagórica: 55.5%). Ganar cerrados no se repite (r = 0.04, p = 0.45). Contexto: patriots.com, SI, A to Z Sports (29 dic).", title_size=42),
        "2-nfl-den-ne": slide(1, 6, "NFL · Domingo 3 de enero · 19:20 CDMX · Récord vs realidad",
            "Denver va 11-4 con números de 8-7. En partidos cerrados: 8-1, algo que pasa 1 de cada 51",
            [Matchup("Broncos", "11-4", "Patriots", "8-7", sep="visitan a · récord"),
             Stats([("14.º", "Denver por jugada, de 32", AMBER),
                    ("8.4", "victorias que dan sus puntos", AMBER),
                    ("51%", "Patriots (80%: 41–61)", ACC)])],
            takeaway="New England se mete a playoffs si gana y pierde Cleveland, pero viene de perder 0-34. ¿Se le acaba la suerte a Denver o la suerte también es talento?",
            style="cover", method=LEGAL_NFL + "Broncos 48.8%. Prueba: binomial, 8+ de 9 cerrados con 50% (P = 0.0195). Monte Carlo con su margen (+2.3 por partido, σ 13.5): 11+ victorias en 15 "
                                              "pasa 15 de cada 100. Histórico: los equipos así ganan 44% del resto. Escenarios: patriots.com (29 dic).", title_size=40),
        "3-pl-mci-tot": slide(1, 6, "Premier League · Domingo 3 · 10:30 CDMX · Carrera por el título",
            "City está a 6 de Arsenal. Si gana, su título pasa de 1 en 9 a 1 en 7. Si pierde, 1 en 15",
            [Matchup("Man City", "2.º · 35 pts", "Tottenham", "12.º · 24 pts", sep="recibe a"),
             Stats([("11%", "City campeón hoy (Arsenal 53%, Brighton 30%)", AMBER),
                    ("3 de 5", "empates de City en sus últimos 5 (P = 0.079)", GHOST),
                    ("54%", "City (80%: 43–65); empate 23%", ACC)])],
            takeaway="Spurs llega sin Simons, Odobert, Sávio ni Mudryk, pero recibe solo 1 gol por partido. ¿Puede City cerrar la brecha de 6?",
            style="cover", method=LEGAL_PL + "Tottenham 23%. Título: Monte Carlo de 20,000 temporadas; calendario restante aproximado (un partido por pareja, localía al azar), no el oficial. "
                                             "Bajas: footballdream (26 dic), Squawka (30 dic).", title_size=40),
        "4-pl-bha-mun": slide(1, 6, "Premier League · Sábado 2 · 06:30 CDMX · ¿Merece más?",
            "La mejor diferencia de goles de la liga va 3.ª. Por sus goles, Brighton tendría 41 puntos, no 34",
            [Matchup("Brighton", "3.º · 34 pts", "Man Utd", "15.º · 17 pts", sep="recibe al"),
             Stats([("+25", "goles: 37 a favor, 12 en contra", ACC),
                    ("1 en 12", "tener 34 o menos con esos goles", AMBER),
                    ("75%", "Brighton (80%: 64–84)", ACC)])],
            takeaway="Con 20 equipos, un caso así aparece seguido por azar: es indicio, no prueba. ¿Brighton es candidato o le falta algo que los goles no ven?",
            style="cover", method=LEGAL_PL + "Empate 15%; Man Utd 10%. Puntos esperados: 400,000 simulaciones de 18 partidos con los goles de Brighton (41.2; 80%: 35–47); P(≤34) = 0.085; con 20 equipos ≈ 0.83: no probado. "
                                             "Man Utd ganó 2-0 a Sunderland el 30 (ESPN).", title_size=40),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
