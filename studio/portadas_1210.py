"""xGol — portadas de las 4 ideas del 10 dic. Diseño v7. Sin xgol-data (repo privado no accesible en esta corrida).
1) NFL jue 10 dic 19:15 CDMX, Vikings (9-3) en Patriots (7-5). nfl_capturas_1210.py: capturas esperadas 4.5 (80%: 2–7), P(≥4) 0.65 vs 0.23 equipo promedio; fuera de muestra 2026 n=260, P(mejora) 0.995.
   nfl_min_ne_1210.py: P(MIN) 63.6% (80%: 52–75) con ajuste por mariscal de ambos; v0 sin ajuste 46%. Con ≥4 capturas se gana 71.5% (505 casos, 2023–26). OOS v0 279: 66%, Brier 0.220.
2) Liga MX final ida jue 10 dic 20:00 CDMX (ligamx_ida_1210.py): CAZ campeón 46.6%; si gana la ida por 1: 62% (80%: 49–74), por 2: 81%, empate: 40% (28–53). Chivas visita 3-6-1.
3) NBA jue 10 dic 18:00 CDMX, Pistons (14-8, +5.0) en 76ers (18-6, +1.6) (nba_det_phi_1210.py): PHI 13.2 victorias esperadas, P(≥18) 0.038; pero P(alguno de 30) 0.52. P(PHI) 52.5% (80%: 40–65) con bajas (supuesto).
4) UCL tras J6 (ucl_top8_1210.py, 200,000): Bayern top 8 5% (80%: 3–9), Arsenal 56 (47–63), City 45 (33–54); 15 pts → 70% top 8, 16 → 99%. Fuera de muestra J4–J6 n=54: Brier 0.618 vs 0.667, P(mejora) 0.83."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1210")
IND = "Análisis independiente, no afiliado a {} ni a los {}. No es recomendación de apuesta. "
LEGAL_NFL = IND.format("la NFL", "equipos") + "Datos: nflverse (CC-BY 4.0), 2023–2026. Bajas: NFL.com. Captura = derribar al mariscal antes de que lance."
LEGAL_MX = IND.format("la Liga MX", "clubes") + "Tabla: Infobae, Publimetro; récord de visita: ClaroSports; horario y reglas: El Imparcial, Cinemedios. Empate global: tiempos extra y penales. Rangos de 80%, de arriba a abajo: 71–89, 49–74, 28–53 y 12–31%."
LEGAL_NBA = IND.format("la NBA", "equipos") + "Récords y puntos: CBS Sports, Hoops Nightly (al 10 dic). Bajas: Hoops Nightly, Sixers Wire; su efecto en puntos es un supuesto."
LEGAL_UCL = IND.format("la UEFA", "clubes") + "Resultados y calendario: UEFA.com; tabla: ESPN. 200,000 simulaciones de las jornadas 7 y 8. Fuera de muestra (54 partidos): error 0.62 contra 0.67 de repartir parejo."


def covers():
    return {
        "1-nfl-min-ne": slide(1, 6, "NFL · Semana 14 · Hoy jueves · 19:15 CDMX",
            "La defensa n.º 1 en capturas visita a un suplente: 4 o más, 65 de cada 100 veces",
            [Matchup("Vikings", "9-3", "Patriots", "7-5", sep="visita a · récord"),
             Stats([("4.5", "capturas esperadas (80%: 2–7); lo normal, 2.4", ACC),
                    ("15%", "veces capturan a DeVito al pasar; liga, 7%", NEG),
                    ("64%", "gana Minnesota (80%: 52–75%)", AMBER)])],
            takeaway="Nueva Inglaterra ganó sus 2 juegos con DeVito de titular. ¿Aguanta contra la n.º 1 en capturas?",
            style="cover", method=LEGAL_NFL, title_size=50),
        "2-ligamx-ida": slide(1, 6, "Liga MX · Final de ida · Hoy jueves · 20:00 CDMX",
            "Si Cruz Azul gana hoy, es campeón 3 de cada 4 veces. Si no, 1 de cada 4",
            [Matchup("Cruz Azul", "2.º · 32 pts", "Chivas", "1.º · 33 pts", sep="recibe a · tabla"),
             HBars([("Gana por 2", 81, ACC), ("Gana por 1", 62, ACC), ("Empata", 40, AMBER), ("Pierde por 1", 20, NEG)], 100, "{}%", 290)],
            takeaway="Barra = probabilidad de que Cruz Azul sea campeón según la ida. Chivas solo perdió 1 de 10 visitas. ¿Cuánto necesita?",
            style="cover", method=LEGAL_MX, title_size=52),
        "3-nba-det-phi": slide(1, 6, "NBA · Rompemitos · Hoy jueves · 18:00 CDMX",
            "18-6 con puntos de 13-11. ¿Suerte? En una liga de 30, a alguien le toca 1 de cada 2 veces",
            [Matchup("Pistons", "14-8", "76ers", "18-6", sep="visita a · récord"),
             Stats([("+5.0 vs +1.6", "puntos por partido: Detroit contra Filadelfia", AMBER),
                    ("4 → 52", "de cada 100: que le pase a Filadelfia → que le pase a alguno de los 30", ACC),
                    ("52%", "gana Filadelfia (80%: 40–65%)", GHOST)])],
            takeaway="Detroit llega sin Cunningham ni Duren. ¿Pesa más el récord, los puntos o las bajas?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "4-ucl-top8": slide(1, 6, "Champions League · Tras la jornada 6 · Faltan 2",
            "Bayern recibió 5 goles en casa y hoy entra al top 8 solo 5 de cada 100 veces",
            [HBars([("Liverpool · 12 pts", 87, GHOST), ("Arsenal · 11 pts", 56, AMBER), ("Man City · 10 pts", 45, AMBER), ("Inter · 9 pts", 27, GHOST), ("Bayern · 8 pts", 5, NEG)], 100, "{}%", 330),
             Stats([("3–9%", "rango de 80% para Bayern", NEG),
                    ("16", "puntos: top 8 casi seguro (99%)", ACC),
                    ("84%", "Bayern sigue vivo: termina entre los 24", AMBER)])],
            takeaway="Barra = probabilidad de terminar en el top 8 y saltarse la repesca. ¿Qué grande se queda fuera?",
            style="cover", method=LEGAL_UCL, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
