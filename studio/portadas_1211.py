"""xGol — portadas de las 4 ideas del 11 dic. Diseño v7. Sin xgol-data (repo privado no accesible en esta corrida).
1) NBA Final Copa vie 11 dic 19:00 CDMX, Spurs–Celtics, Indianápolis (nba_copa_sab_1211.py): P(SAS) 55.5% (80%: 44–66); calidad #1 y #2; MC: 26% se decide por 5 o menos.
2) Liga MX vuelta dom 13 dic 20:07 CDMX (ligamx_vuelta_1211.py): CAZ campeón 62.4% (80%: 49–74); Chivas gana la vuelta 47.6%, por 2+ 25.6%, por 1 22.0%; sin el 2-1 sería 39.5%.
3) NBA sáb 12 dic, 8 partidos (nba_copa_sab_1211.py): favoritos esperados 5.0 (80%: 3–7), P(8 de 8) 2.2%; MIN sin Edwards 64→53%.
4) NFL dom 13 dic 15:25 CDMX, Rams (7-5) en 49ers (11-1) (nfl_lar_sf_1211.py): P(SF) 61% (80%: 49–70); pitagórica 8.7; cerrados 5-0, p=0.031; OOS 129: 66%, Brier 0.224."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1211")
IND = "Análisis independiente, no afiliado a {} ni a los {}. No es recomendación de apuesta. "
LEGAL_COPA = IND.format("la NBA", "equipos") + "Récords y puntos: ESPN (al 10 dic). Semifinales y duelo previo: NBA.com, ClutchPoints. Nuestro modelo: puntos por partido + nivel de la temporada pasada; sede neutral; σ 14.7 puntos."
LEGAL_MX = IND.format("la Liga MX", "clubes") + "Ida: Cinemedios, ClaroSports, ESPN Deportes. Sin gol de visitante; empate global: tiempos extra y penales (Cinemedios). Modelo xGol Liga MX v0, Poisson, 400,000 simulaciones."
LEGAL_SAB = IND.format("la NBA", "equipos") + "Calendario: Sports Media Watch; récords: ESPN (al 10 dic). El efecto de las bajas en puntos es un supuesto; las bajas se confirman el sábado. Suma: Poisson-binomial."
LEGAL_NFL = IND.format("la NFL", "equipos") + "Datos: nflverse (CC-BY 4.0), temporada 2026 hasta la semana 14. Partido cerrado = 8 puntos o menos. Puntos pitagóricos: exponente 2.37."


def covers():
    return {
        "1-nba-copa-final": slide(1, 6, "NBA · Final de la Copa NBA · Hoy viernes · 19:00 CDMX",
            "Los 2 mejores equipos de nuestro ranking, en una final casi de moneda: Spurs 56 de cada 100",
            [Matchup("Spurs", "20-5", "Celtics", "16-8", sep="vs · récord · cancha neutral"),
             Stats([("+10.6 vs +8.6", "puntos por partido: San Antonio contra Boston", AMBER),
                    ("44–66%", "rango de 80% para San Antonio", GHOST),
                    ("1 de 4", "finales así se deciden por 5 puntos o menos", ACC)])],
            takeaway="San Antonio ganó el único duelo por 21. Boston ganó 2.7 partidos menos de lo que dicen sus puntos. ¿Quién levanta la copa?",
            style="cover", method=LEGAL_COPA, title_size=50),
        "2-ligamx-vuelta": slide(1, 6, "Liga MX · Final de vuelta · Domingo 13 · 20:07 CDMX",
            "Chivas gana la vuelta 48 de cada 100 veces… y es campeón solo 38",
            [Matchup("Chivas", "pierde 1-2", "Cruz Azul", "en la ida", sep="recibe a · global"),
             HBars([("Gana por 2+", 26, ACC), ("Gana por 1", 22, AMBER), ("Empata", 23, GHOST), ("Pierde", 29, NEG)], 100, "{}%", 290)],
            takeaway="Barra = cómo termina la vuelta para Chivas. Por 1, hay tiempos extra. El gol de Ibáñez vale 23 puntos: sin él, Cruz Azul sería campeón 40 de cada 100.",
            style="cover", method=LEGAL_MX, title_size=54),
        "3-nba-sabado": slide(1, 6, "NBA · Sábado 12 de diciembre · 8 partidos",
            "Que ganen los 8 favoritos del sábado: 2 de cada 100",
            [HBars([("Memphis", 80, ACC), ("Cleveland", 69, ACC), ("Filadelfia", 67, ACC), ("Denver", 64, AMBER), ("Portland", 59, AMBER),
                    ("Nueva York", 57, AMBER), ("Minnesota", 53, GHOST), ("Charlotte", 52, GHOST)], 100, "{}%", 230),
             Stats([("5 de 8", "favoritos ganan en promedio", ACC),
                    ("64→53%", "Minnesota sin Edwards", NEG)])],
            takeaway="Barra = probabilidad del favorito según nuestro modelo, con bajas. Rango: de 3 a 7 aciertos. ¿Cuál es la sorpresa?",
            style="cover", method=LEGAL_SAB, title_size=52),
        "4-nfl-lar-sf": slide(1, 6, "NFL · Semana 14 · Domingo 13 · 15:25 CDMX",
            "11-1, pero sus puntos dicen 9-3: San Francisco ganó sus 5 partidos cerrados",
            [Matchup("Rams", "7-5", "49ers", "11-1", sep="visita a · récord"),
             Stats([("8.7", "victorias que dan sus puntos", AMBER),
                    ("3 de 100", "veces se gana 5 de 5 cerrados por puro azar", NEG),
                    ("61%", "gana San Francisco (80%: 49–70%)", ACC)])],
            takeaway="Los Rams van 2-4 en partidos cerrados y son 4.º en rendimiento por jugada. ¿El 11-1 es real?",
            style="cover", method=LEGAL_NFL, title_size=52),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
