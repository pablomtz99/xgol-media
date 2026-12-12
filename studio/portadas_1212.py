"""xGol — portadas de las 4 ideas del 12 dic. Diseño v7. Sin xgol-data ni nflverse (no accesibles en esta corrida). Cálculos: models/ideas_1212.py.
1) NFL dom 13 dic 19:20 CDMX, Bills (10-2) en Packers (7-5): P(BUF) 58% (80%: 48–68); pitagórica BUF 8.4 (P≥10 = 0.26, no significativo); Rousseau (12 capturas) fuera.
2) NFL dom 13 dic 12:00 CDMX, Chiefs (9-3) en Bengals (8-4): 50/50 (80%: 40–60); KC permite 15.5 (z −1.86, p 0.03); P(por 3 o menos) ≈ 20%.
3) NBA dom 13 dic 18:00 CDMX, Clippers (5-17) en Spurs (20-5): P(SAS) 81% con Fox, 75% sin él, 70% además con Wemby limitado (K. Johnson fuera en todos); LAC 5 victorias vs 7.0 por puntos (P≤5 = 0.25).
4) LaLiga: Barça 15-0-1, 45 pts tras 16; MC: 95 pts (80%: 88–102), P(≥100) 22%."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1212")
IND = "Análisis independiente, no afiliado a {} ni a los {}. No es recomendación de apuesta. "
LEGAL_NFL = IND.format("la NFL", "equipos") + "Récords y puntos: champsorchumps.us (al 7 dic, 12 partidos). Bajas: Packers.com, Field Level Media. Nuestro modelo NFL (versión por puntos): margen = ½ × diferencia por partido + 1.5 de localía; σ 13.5."
LEGAL_NBA = IND.format("la NBA", "equipos") + "Récords y puntos: ESPN (al 10 dic; la final de Copa no cuenta). Bajas: Hoops Rumors, Nacionale; Fox en duda (escenarios). Nuestro modelo NBA v1, σ 14.7."
LEGAL_LL = IND.format("LaLiga", "clubes") + "Tabla: VAVEL (11 dic, 16 de 38 jornadas). Modelo xGol LaLiga v0: goles Poisson con regresión de 10 partidos, 100,000 temporadas simuladas."


def covers():
    return {
        "1-nfl-buf-gb": slide(1, 6, "NFL · Semana 14 · Domingo 13 · 19:20 CDMX",
            "El líder de la AFC llega sin su mejor cazador de mariscales: Bills 58 de cada 100",
            [Matchup("Bills", "10-2", "Packers", "7-5", sep="visita a · récord"),
             Stats([("12", "capturas de Rousseau: baja confirmada", NEG),
                    ("48–68%", "rango de 80% para Buffalo", GHOST),
                    ("8.4", "victorias que dan los puntos de Buffalo (tiene 10)", AMBER)])],
            takeaway="Cook corre contra la defensa 29.ª contra la carrera; Love lanza a la secundaria que acaba de ceder 5 jugadas largas. ¿Qué pesa más?",
            style="cover", method=LEGAL_NFL, title_size=50),
        "2-nfl-kc-cin": slide(1, 6, "NFL · Semana 14 · Domingo 13 · 12:00 CDMX",
            "La mejor defensa contra el líder en pases de touchdown: nuestro modelo dice 50 y 50",
            [Matchup("Chiefs", "9-3", "Bengals", "8-4", sep="visita a · récord"),
             Stats([("15.5", "puntos que permite Kansas City: n.º 1", ACC),
                    ("30", "pases de touchdown de Burrow: n.º 1", AMBER),
                    ("1 de 5", "veces se define por 3 puntos o menos", GHOST)])],
            takeaway="Los 5 duelos Burrow–Mahomes se decidieron por 3 o menos. Kansas City lleva 5 partidos seguidos permitiendo 13 o menos. ¿Quién cede?",
            style="cover", method=LEGAL_NFL, title_size=50),
        "3-nba-lac-sas": slide(1, 6, "NBA · Domingo 13 · 18:00 CDMX",
            "Spurs, sin Fox y tras perder la final, siguen ganando 3 de cada 4 contra los Clippers",
            [Matchup("Clippers", "5-17", "Spurs", "20-5", sep="visita a · récord"),
             HBars([("Con Fox", 81, ACC), ("Sin Fox", 75, AMBER), ("Sin Fox, Wemby limitado", 70, NEG)], 100, "{}%", 400)],
            takeaway="Barra = probabilidad de San Antonio según nuestro modelo. Y los Clippers: 5 victorias, pero sus puntos dicen 7. ¿Les toca?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "4-laliga-barca-100": slide(1, 6, "LaLiga · Barcelona tras 16 jornadas",
            "Barça va 45 de 48 puntos. Llegar a 100 ocurre 22 de cada 100 temporadas simuladas",
            [Stats([("15-0-1", "récord; 62 goles a favor, 18 en contra", ACC),
                    ("95", "puntos finales esperados (80%: 88–102)", AMBER),
                    ("2.5", "puntos por partido que necesita para 100 (lleva 2.81)", GHOST)]),
             HBars([("90 o más", 86, ACC), ("100 o más", 22, AMBER)], 100, "{}%", 260)],
            takeaway="Solo dos equipos han hecho 100 en LaLiga. Pero 3.9 goles por partido no se sostienen: el modelo espera 3.0. ¿Llega?",
            style="cover", method=LEGAL_LL, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
