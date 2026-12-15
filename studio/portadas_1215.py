"""xGol — portadas de las 4 ideas del 15 dic. Diseño v7. Sin xgol-data (repo privado no adjuntado). Cálculos: models/ideas_1215.py.
1) NBA mar 15 22:00 CDMX, Nuggets (13-10) en Trail Blazers (15-10): POR 57% completo → 50% sin Holiday ni Sharpe → 48% con Lillard 50/50 (MC). DEN 13 V vs 10.9 por puntos (P=0.25).
2) NBA mié 16 20:30 CDMX, Lakers (19-6) en Timberwolves (20-7, sin Edwards desde 29 oct): MIN 60% con Dončić, 72% sin, 66% MC; LAL 19 V vs 17.0 por puntos (P=0.26).
3) NBA mié 16 19:00 CDMX, Heat (17-8) en Grizzlies (18-9): MEM 57%; rompemitos: MEM casa 7-6 vs visita 11-3, Fisher p=0.24 → no probado. MIA 17 V vs 14.5 (P=0.21).
4) NBA ranking semanal + Monte Carlo 20,000 temporadas: SAS 59% 1.º del Oeste, BOS 67% 1.º del Este; MIN 4.º sin Edwards."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1215")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Champs or Chumps (13 dic) + "
             "resultados del 14 (AP, NBA.com). Bajas: ESPN, iHeart, Heavy (14–15 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada "
             "pasada, localía +2, σ 14.7; bajas como supuesto en puntos.")


def covers():
    return {
        "1-nba-den-por": slide(1, 6, "NBA · Martes 15 · 22:00 CDMX",
            "Sin Holiday ni Sharpe, Portland pasa de favorito a moneda al aire",
            [Matchup("Nuggets", "13-10", "Trail Blazers", "15-10", sep="visita a · récord"),
             Stats([("57 → 48%", "Portland completo vs sin Holiday ni Sharpe (Lillard en duda)", AMBER),
                    ("36–59%", "rango de 80% para Portland", GHOST),
                    ("10.9", "victorias que dan los puntos de Denver (tiene 13)", ACC)])],
            takeaway="Denver gana más de lo que anota y Portland pierde a dos titulares. ¿Quién llega peor a la noche?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "2-nba-lal-min": slide(1, 6, "NBA · Miércoles 16 · 20:30 CDMX",
            "Minnesota no tiene a Edwards desde octubre y aun así es 4.º de nuestro ranking",
            [Matchup("Lakers", "19-6", "Timberwolves", "20-7", sep="visita a · récord"),
             Stats([("+8.9 vs +5.5", "diferencia de puntos por partido: Minnesota vs Los Ángeles", ACC),
                    ("60 → 72%", "Minnesota si Dončić juega vs si no juega", AMBER),
                    ("17.0", "victorias que dan los puntos de los Lakers (tienen 19)", GHOST)])],
            takeaway="Dos de los mejores récords del Oeste. Los puntos dicen que uno está inflado. ¿Cuál?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "3-nba-mia-mem": slide(1, 6, "NBA · Miércoles 16 · 19:00 CDMX · Rompemitos",
            "¿Memphis juega mejor de visita? 11-3 fuera, 7-6 en casa",
            [Matchup("Heat", "17-8", "Grizzlies", "18-9", sep="visita a · récord"),
             Stats([("P = 0.24", "la diferencia casa-visita de Memphis puede ser casualidad", GHOST),
                    ("57%", "Memphis en casa según nuestro modelo (80%: 46–68)", ACC),
                    ("14.5", "victorias que dan los puntos de Miami (tiene 17)", AMBER)])],
            takeaway="27 partidos no bastan para decir que Memphis es «mejor de visita». Lo pusimos a prueba.",
            style="cover", method=LEGAL_NBA, title_size=54),
        "4-nba-ranking": slide(1, 6, "NBA · Ranking semanal · 15 de diciembre",
            "San Antonio, 59 de cada 100 para terminar 1.º del Oeste",
            [HBars([("Spurs (Oeste)", 59, ACC), ("Celtics (Este)", 67, ACC), ("Rockets (Oeste)", 17, GHOST),
                    ("Pistons (Este)", 18, GHOST), ("Wolves (Oeste)", 15, AMBER)], 100, "{}%", 330),
             Stats([("20,000", "temporadas simuladas con el nivel de cada equipo", GHOST),
                    ("+9.5", "puntos por partido de Boston, 2.º de la liga", AMBER)])],
            takeaway="Probabilidad de acabar 1.º de su conferencia. Minnesota, sin Edwards, sigue en el top 4. ¿Quién está más inflado?",
            style="cover", method=LEGAL_NBA, title_size=52),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
