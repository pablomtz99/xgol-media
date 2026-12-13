"""xGol — portadas de las 4 ideas del 13 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1213.py.
1) NFL lun 14 dic 19:15 CDMX, Steelers (8-4) en Jaguars (8-4): P(JAX) 64% (80%: 54–73); dif/p +9.9 vs +3.2 (d=1.07); pitagórica PIT 7.1, JAX 8.9.
2) NBA Celtics campeón de Copa: dom en Brooklyn (14:00 CDMX) 78%, lun en Washington (back-to-back −2.1) 75%; P(2-0) 58% (MC), P(0-2) 5%.
3) NBA lun 14 dic, 76ers (18-8) en Magic, revancha 48 h después del 118-100: P(ORL) 54% completo, 46% sin F. Wagner; MC Wagner 70% fuera 49%. PHI: 18 V vs 13.1 por puntos (P=0.04), mayor brecha de la liga.
4) Liga MX final vuelta dom 13 dic 20:07 CDMX, Akron: CAZ campeón 62% (80%: 49–74); remates ida 21-6; Chivas por 3+ (como 1987) 11%; tiempos extra 22%."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1213")
IND = "Análisis independiente, no afiliado a {} ni a los {}. No es recomendación de apuesta. "
LEGAL_NFL = IND.format("la NFL", "equipos") + "Puntos: champsorchumps.us (12 partidos). Récords, QB y bajas: Statchasers, Still Curtain (Yahoo). Nuestro modelo NFL (versión por puntos): margen = ½ × diferencia por partido + 1.5 de localía; σ 13.5."
LEGAL_NBA = IND.format("la NBA", "equipos") + "Récords y puntos: ESPN (al 10 dic) + resultados del 12 (ESPN, AP). Bajas: Athlon, ESPN, TalkBasket. Nuestro modelo NBA v1, σ 14.7; segundo partido en días seguidos −2.1 (laboratorio xGol, p = 0.011)."
LEGAL_MX = IND.format("la Liga MX", "clubes") + "Ida y bajas: ESPN Deportes, CineMedios (FotMob/Opta). Modelo xGol Liga MX v0, Poisson, 400,000 simulaciones."


def covers():
    return {
        "1-nfl-pit-jax": slide(1, 6, "NFL · Semana 14 · Lunes 14 · 19:15 CDMX",
            "Mismo 8-4, distinta historia: los puntos dicen Jaguars 64 de cada 100",
            [Matchup("Steelers", "8-4", "Jaguars", "8-4", sep="visita a · récord"),
             Stats([("+9.9 vs +3.2", "diferencia de puntos por partido: Jaguars vs Steelers", ACC),
                    ("7.1", "victorias que dan los puntos de Pittsburgh (tiene 8)", AMBER),
                    ("54–73%", "rango de 80% para Jacksonville", GHOST)])],
            takeaway="La defensa que menos yardas por tierra permite contra el 5.º ataque que más anota. ¿Pesa el récord o los puntos?",
            style="cover", method=LEGAL_NFL, title_size=50),
        "2-nba-bos-doble": slide(1, 6, "NBA · Domingo 13 (14:00 CDMX) y lunes 14",
            "Campeón de Copa, dos visitas a colistas en dos días: Boston gana las dos 58 de cada 100",
            [HBars([("En Brooklyn (hoy)", 78, ACC), ("En Washington (lunes)", 75, AMBER), ("Las dos", 58, ACC), ("Ninguna", 5, NEG)], 100, "{}%", 380),
             Stats([("2.º", "mejor equipo de nuestro ranking", ACC),
                    ("27.º y 28.º", "Brooklyn y Washington", GHOST)])],
            takeaway="Barra = probabilidad según nuestro modelo. Jugar dos días seguidos le resta 2.1 puntos. ¿Hay resaca de campeón?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "3-nba-phi-orl": slide(1, 6, "NBA · Lunes 14 · 18:00 CDMX · Revancha",
            "El líder del Este gana como grande y anota como promedio: en Orlando, casi 50 y 50",
            [Matchup("76ers", "18-8", "Magic", "118-100 el sáb", sep="visita a · récord / último duelo"),
             Stats([("13.1", "victorias que dan los puntos de Filadelfia (tiene 18)", AMBER),
                    ("4 de 100", "veces pasa eso por azar", NEG),
                    ("54→46%", "Orlando con y sin Franz Wagner", GHOST)])],
            takeaway="La mayor brecha récord-puntos de la NBA, 3 derrotas seguidas y un rival que ya los venció por 18. ¿Se corrige?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "4-ligamx-final": slide(1, 6, "Liga MX · Final de vuelta · Hoy · 20:07 CDMX",
            "Chivas necesita repetir 1987: Cruz Azul es campeón 62 de cada 100",
            [Matchup("Cruz Azul", "2-1 en la ida", "Chivas", "local", sep="global · sede"),
             Stats([("21 vs 6", "remates en la ida (FotMob/Opta)", ACC),
                    ("49–74%", "rango de 80% para Cruz Azul", GHOST),
                    ("22%", "se va a tiempos extra (Chivas gana por 1)", AMBER)])],
            takeaway="En 1987 Chivas perdió 2-1 la ida y ganó 3-0 la vuelta. Hoy eso pasa 11 de cada 100 veces. Sin Govea. ¿Hay remontada?",
            style="cover", method=LEGAL_MX, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
