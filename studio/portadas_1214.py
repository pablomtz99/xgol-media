"""xGol — portadas de las 4 ideas del 14 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1214.py.
1) NBA lun 14 dic 21:00 CDMX, Pelicans (8-18, jugaron anoche en SAC) en Lakers (18-6), Dončić fuera: P(LAL) 74% (80%: 64–82); completo 80%; LAL 18 V vs 16.2 por puntos (P=0.29).
2) NBA lun 14 dic 19:00 CDMX, Warriors (14-10) en Grizzlies (17-9): P(MEM) 62% (80%: 51–72), 66% sin Green; dif/p +7.3 vs +0.7; MEM 17 V vs 19.2 por puntos.
3) NBA mar 15 dic 19:00 CDMX, Spurs (21-5) en Cavaliers (10-15): P(SAS) 70% (80%: 59–79); CLE 2-8 en 10: P=0.06 con su nivel (0.16 con su diferencia).
4) Premier: Man United 19.º (2-5-8, −13): 11 pts vs 12.8 por goles (z −0.65, p 0.26); MC solo esta temporada: descenso 55%; sáb 19 Arsenal 70%; Arsenal +6.3 sobre lo esperado (p≈0.01)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1214")
IND = "Análisis independiente, no afiliado a {} ni a los {}. No es recomendación de apuesta. "
LEGAL_NBA = IND.format("la NBA", "equipos") + ("Récords y puntos: CBS Sports (13 dic) + NBA.com. Bajas: TalkBasket, Heavy, iHeart (14 dic). Nuestro modelo NBA v1: "
             "puntos por partido + nivel de la temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos; segundo día seguido −2.1 (laboratorio xGol, p = 0.011).")
LEGAL_EPL = IND.format("la Premier League", "clubes") + ("Tabla: legz (jornada 15). Modelo xGol Premier v0: puntos esperados por diferencia de goles (r = 0.91, 20 equipos); "
             "Monte Carlo de 20,000 temporadas con goles Poisson y fuerza = ½ de la diferencia por partido. Solo usa esta temporada: no ve plantilla ni historia.")


def covers():
    return {
        "1-nba-nop-lal": slide(1, 6, "NBA · Lunes 14 · 21:00 CDMX",
            "Sin Dončić, Los Ángeles sigue siendo favorito: 74 de cada 100",
            [Matchup("Pelicans", "8-18", "Lakers", "18-6", sep="visita a · récord"),
             Stats([("80→74%", "Lakers con y sin Dončić (fuera por la pantorrilla)", AMBER),
                    ("64–82%", "rango de 80% para Los Ángeles", GHOST),
                    ("16.2", "victorias que dan los puntos de Los Ángeles (tiene 18)", ACC)])],
            takeaway="Nueva Orleans ganó anoche en Sacramento y juega dos días seguidos: −2.1 puntos. ¿Alcanza Los Ángeles sin Luka?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "2-nba-gsw-mem": slide(1, 6, "NBA · Lunes 14 · 19:00 CDMX",
            "El récord dice parejo, los puntos dicen Memphis: 62 de cada 100 con Curry de vuelta",
            [Matchup("Warriors", "14-10", "Grizzlies", "17-9", sep="visita a · récord"),
             Stats([("+7.3 vs +0.7", "diferencia de puntos por partido: Memphis vs Golden State", ACC),
                    ("19.2", "victorias que dan los puntos de Memphis (tiene 17)", AMBER),
                    ("51–72%", "rango de 80% para Memphis; 66% si Green no juega", GHOST)])],
            takeaway="Memphis les ganó los 2 duelos del año y viene de ganar por 33. Golden State, 3 seguidas. ¿Quién tiene razón: récord o puntos?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "3-nba-sas-cle": slide(1, 6, "NBA · Martes 15 · 19:00 CDMX",
            "El n.º 1 de nuestro ranking visita al que perdió 8 de 10: Spurs 70 de cada 100",
            [Matchup("Spurs", "21-5", "Cavaliers", "10-15", sep="visita a · récord"),
             Stats([("6 de 100", "veces pierde 8 de 10 un equipo con el nivel de Cleveland", NEG),
                    ("59–79%", "rango de 80% para San Antonio", GHOST),
                    ("46", "puntos de Wembanyama el domingo", ACC)])],
            takeaway="Cleveland ganó 52 el año pasado; hoy sus puntos dicen 10 victorias. ¿Mala racha o equipo distinto?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "4-epl-man-united": slide(1, 6, "Premier League · tras 15 jornadas · sáb 19: Arsenal vs Man United",
            "Man United, 19.º: no es mala suerte, sus goles dicen 13 puntos y tiene 11",
            [HBars([("Gana Arsenal (sáb)", 70, ACC), ("United desciende*", 55, NEG), ("Gana United (sáb)", 12, AMBER)], 100, "{}%", 380),
             Stats([("P = 0.26", "la brecha de 1.8 puntos es ruido", GHOST),
                    ("+6.3", "puntos de Arsenal sobre lo que dan sus goles (P = 0.01)", AMBER)])],
            takeaway="*Si su nivel de estas 15 jornadas fuera el real (rango de puntos finales: 25–44). El líder, al revés: le sobran puntos. ¿Quién regresa a la media?",
            style="cover", method=LEGAL_EPL, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
