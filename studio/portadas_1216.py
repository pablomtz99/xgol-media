"""xGol — portadas de las 4 ideas del 16 dic. Diseño v7. Sin xgol-data (repo privado no adjuntado). Cálculos: models/ideas_1216.py.
1) NBA mié 16 18:30 CDMX, Spurs (22-5, 2.ª noche seguida, sin Fox ni K. Johnson) en Raptors (10-15, sin Leonard ni Barrett): SAS 60% (80%: 49–70); 65% sin cansancio.
2) NBA mié 16 18:00 CDMX, Cavaliers (10-16, 2.ª noche) en Magic (13-11, sin Banchero ni F. Wagner): ORL 51% (80%: 40–62). Prueba: CLE nivel −3.1 vs +4.1 en 25-26, z −2.8, p 0.005.
3) NFL jue 17 19:15 CDMX, 49ers (12-1) en Chargers (2-11): SF 78% (80%: 71–83). n.º 1 vs n.º 30 en EPA neta. SF 12 V vs 9.5 pitagórica (P 0.10), 5-0 en partidos de 8 o menos.
4) NBA noche de 13 partidos: favoritos esperados 8.4 (80%: 6–10); 13 de 13 ≈ 1 en 365; nuestros 50-59%: 9 de 21."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1216")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Basketball-Reference "
             "(16 dic). Bajas: TalkBasket, iHeart, Express-News (16 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada "
             "pasada, localía +2, σ 14.7; bajas como supuesto en puntos; segunda noche seguida −2.1 (laboratorio xGol, p = 0.011).")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (semanas 1–14). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5). "
             "Bajas: reportes de Chargers.com y SI (15 dic).")


def covers():
    return {
        "1-nba-sas-tor": slide(1, 6, "NBA · Miércoles 16 · 18:30 CDMX",
            "El mejor equipo de la NBA, en su segunda noche seguida y sin Fox: 60 de cada 100",
            [Matchup("Spurs", "22-5", "Raptors", "10-15", sep="visita a · récord"),
             Stats([("65 → 60%", "San Antonio descansado vs cansado", AMBER),
                    ("49–70%", "rango de 80% para San Antonio", GHOST),
                    ("3-1", "Spurs en 2.ª noche seguida", ACC)])],
            takeaway="Nuestro laboratorio dice que la segunda noche cuesta 2.1 puntos. San Antonio lleva 3 de 4. ¿Quién tiene razón?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "2-nba-cle-orl": slide(1, 6, "NBA · Miércoles 16 · 18:00 CDMX · Prueba de hipótesis",
            "Cleveland no está en mala racha: sus números dicen que es otro equipo",
            [Matchup("Cavaliers", "10-16", "Magic", "13-11", sep="visita a · récord"),
             Stats([("+4.1 → −3.1", "puntos por partido de Cleveland: 2025-26 vs hoy", NEG),
                    ("p = 0.005", "el cambio de nivel no es casualidad", AMBER),
                    ("51%", "Orlando, sin Banchero ni Wagner", GHOST)])],
            takeaway="Perdió 8 de sus últimos 9. Con su nivel del año pasado, eso pasa 3 de cada 1,000 veces. ¿Cuándo deja de ser «racha»?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "3-nfl-sf-lac": slide(1, 6, "NFL · Jueves 17 · 19:15 CDMX · Semana 15",
            "El n.º 1 contra el n.º 30: los 49ers ganan 78 de cada 100",
            [Matchup("49ers", "12-1", "Chargers", "2-11", sep="visita a · récord"),
             Stats([("71–83%", "rango de 80% para San Francisco", GHOST),
                    ("12 vs 9.5", "victorias reales vs las que dan sus puntos", AMBER),
                    ("5-0", "en partidos decididos por 8 o menos", ACC)])],
            takeaway="El mejor equipo por jugada de la NFL también va invicto en finales cerrados. ¿Calidad o suerte?",
            style="cover", method=LEGAL_NFL, title_size=56),
        "4-nba-noche-13": slide(1, 6, "NBA · Miércoles 16 · 13 partidos · Probabilidad compuesta",
            "Si ganan los 13 favoritos, pasa 1 vez cada 365 noches",
            [HBars([("≤ 7 aciertos", 29, NEG), ("8 o 9 aciertos", 45, ACC), ("10 aciertos", 16, GHOST), ("11 o más", 10, AMBER)], 50, "{}%", 330),
             Stats([("8.4", "aciertos esperados (80%: 6–10)", ACC),
                    ("86%", "el más claro: Boston vs Washington", GHOST),
                    ("51%", "el más parejo: Orlando", AMBER)])],
            takeaway="Siete de los 13 están entre 50 y 60%, justo donde vamos 9 de 21. ¿Cuántos atinamos?",
            style="cover", method=LEGAL_NBA, title_size=54),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
