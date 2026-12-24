"""xGol — portadas de las 4 ideas del 24 dic (Navidad). Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1224.py.
1) NBA vie 25 11:00 CDMX, Spurs (26-6, 14-2 fuera) en Knicks (15-15; 3 de sus últimos 12). P(≤3 de 12 | nivel) = 2.3%, pero en algún tramo de 12
   de 30 partidos = 14% → no es prueba de crisis. Knicks: 17.1 V por diferencia (tienen 15). Spurs 14-2 fuera: P = 7%. SAS 56% (80%: 46–67).
   Bajas: SAS sin Fox ni K. Johnson; NYK sin McBride, Shamet, Clarkson (Hoops Nightly 23 dic). Brunson jugó el 23 (29 pts, ESPN).
2) NBA vie 25 19:00 CDMX, Thunder (16-14) en Timberwolves (21-10). Bajas OKC −7 pts (Holmgren, J. Williams, Wallace, Mitchell, Caruso duda),
   MIN −6.5 (Edwards, DiVincenzo). MIN 61% (80%: 51–71) vs 60% sin bajas. MIN casa 10-7 vs fuera 11-3: Fisher p = 0.28.
3) NFL vie 25 12:00 CDMX, Packers (8-6) en Bears (11-3). CHI 6-2 en partidos de una anotación; pitagórica 9.1. 2010–25: equipos con ≥75% en
   cerrados (≥6) en sem. 1–15 ganan después 29 de 52 cerrados (56%, p = 0.41). CHI 56% (80%: 47–64). GB playoffs 36%/6% (NGS vía Yahoo) → 19%.
4) NBA vie 25, 5 partidos. Favoritos: SAS 56, BOS 71, LAL 72 (Dončić duda), MIN 61, DEN 65. Esperados 3.26; P(los 5) = 11.5%.
   BOS 10 seguidas: P(racha ≥ 10 en 30 | nivel) = 20%. LAL sin Dončić: 60%."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1224")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y marcadores: ESPN, NBA.com "
             "(hasta 23 dic); bajas: Hoops Nightly y Rotowire (23 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada "
             "pasada, localía +2, σ 14.7; bajas como supuesto en puntos. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (2026, semanas 1–15; 2010–2025). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); "
             "rango por bootstrap. ")


def covers():
    return {
        "1-nba-sas-nyk": slide(1, 6, "NBA · Viernes 25 · 11:00 CDMX · Prueba de hipótesis",
            "Los Knicks ganaron 3 de sus últimos 12. A un equipo de su nivel le pasa 1 de cada 7 veces",
            [Matchup("Spurs", "26-6", "Knicks", "15-15", sep="visitan a · récord"),
             Stats([("14%", "de un bache así por puro azar", AMBER),
                    ("17 vs 15", "victorias por sus puntos vs reales", GHOST),
                    ("56%", "Spurs (80%: 46–67)", ACC)])],
            takeaway="Revancha de la Final. San Antonio va 14-2 de visita (pasa 7 de cada 100). ¿Crisis en Nueva York o mala racha?",
            style="cover", method=LEGAL_NBA + "Azar: Monte Carlo de 30 partidos con el nivel de Nueva York; algún tramo de 12 con ≤ 3 victorias. "
                                              "SAS sin Fox ni K. Johnson; NYK sin McBride, Shamet ni Clarkson.", title_size=48),
        "2-nba-okc-min": slide(1, 6, "NBA · Viernes 25 · 19:00 CDMX · Modelo con bajas",
            "Faltan hasta 7 jugadores entre los dos. Nuestro modelo apenas se mueve: 60% → 61%",
            [Matchup("Thunder", "16-14", "Timberwolves", "21-10", sep="visita a · récord"),
             Stats([("−7 / −6.5", "puntos de nivel que pierde cada uno", AMBER),
                    ("p = 0.28", "10-7 en casa vs 11-3 fuera: no es real", GHOST),
                    ("61%", "Timberwolves (80%: 51–71)", ACC)])],
            takeaway="Oklahoma City sin Holmgren, J. Williams, Wallace, Mitchell y Caruso en duda; Minnesota sin Edwards ni DiVincenzo. ¿Qué banca aguanta más?",
            style="cover", method=LEGAL_NBA + "Bajas en puntos: OKC −7, MIN −6.5. Localía: prueba exacta de Fisher.", title_size=48),
        "3-nfl-gb-chi": slide(1, 6, "NFL · Viernes 25 · 12:00 CDMX · Prueba de hipótesis",
            "Chicago va 6-2 en partidos cerrados. En 16 años, esa racha no se sostiene: después ganan 56%",
            [Matchup("Packers", "8-6", "Bears", "11-3", sep="visitan a · récord"),
             Stats([("9.1 vs 11", "victorias por puntos vs reales", AMBER),
                    ("p = 0.41", "después: 29 de 52 cerrados", GHOST),
                    ("56%", "Bears (80%: 47–64)", ACC)])],
            takeaway="Con victoria, Chicago asegura playoffs. Green Bay: 36% si gana, 6% si pierde. ¿Pesa más la urgencia o la racha?",
            style="cover", method=LEGAL_NFL + "Cerrados: diferencia ≤ 8. 2010–2025: 53 equipos con ≥ 75% en ≥ 6 cerrados (semanas 1–15). "
                                              "Playoffs: Next Gen Stats vía Yahoo (23 dic).", title_size=46),
        "4-nba-navidad": slide(1, 6, "NBA · Viernes 25 · 5 partidos · Probabilidad compuesta",
            "Cinco partidos de NBA en Navidad. Que ganen los cinco favoritos: 1 de cada 9",
            [HBars([("Spurs en NY", 56, ACC), ("Celtics vs Heat", 71, ACC), ("Lakers vs 76ers", 72, AMBER),
                    ("Wolves vs Thunder", 61, ACC), ("Nuggets en GS", 65, ACC)], 100, "{}%", 330),
             Stats([("3.3", "favoritos ganan, en promedio", ACC),
                    ("11%", "de que ganen los cinco", AMBER),
                    ("60%", "Lakers si Dončić no juega", GHOST)])],
            takeaway="Boston llega con 10 seguidas: a un equipo de su nivel le pasa en 1 de cada 5 arranques de 30 partidos. ¿Cuál será la sorpresa de Navidad?",
            style="cover", method=LEGAL_NBA + "Dončić y James: 50% de jugar cada uno. Juegos independientes. Rangos 80%.", title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
