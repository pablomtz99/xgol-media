"""xGol — portadas de las 4 ideas del 19 dic. Diseño v7. Sin xgol-data (repo privado no adjuntado). Cálculos: models/ideas_1219.py.
1) NBA sáb 19 20:00 CDMX, Lakers (21-6) en Denver (14-11): LAL jugó el vie 18 en MIN (131-116) → 2.ª noche seguida + altura. DEN 52% (80%: 38–66)
   con b2b −2.1 (lab xGol, p = 0.011), Dončić en duda (50%, −5) y DEN sin Jones Jr., Hachimura y Dunn (−2). Sin ajustes: LAL 55%. LAL 21 V vs 18.6 por diferencia.
2) NFL dom 20 15:25 CDMX, Cowboys (5-8, 13 días de descanso) en Rams (7-6, 7 días): LA 65% (80%: 54–75). Descanso extra del visitante ≥5 días,
   2010–25: n = 214, margen vs mercado −0.55 (p = 0.51); pendiente por día −0.005 (p = 0.95, n = 4,175). DAL ataque 5.º, defensa 31.ª.
3) LaLiga sáb 19 14:00 CDMX, Real Sociedad (8-1-8, 25 pts) en Barcelona (16-0-1, 68-18): Barça 89% (80%: 79–94), E 7%, V 5%.
   RS 25 pts vs 20.0 por DG (z 1.3); 1 empate en 17 (liga 26.5%): P(≤1 | 25%) = 5%. Barça 48 vs 49.9: sus puntos sí cuadran con sus goles.
4) NFL dom 20 12:00 CDMX, Dolphins (1-12) en Packers (7-6): nuestro modelo GB 72% (80%: 65–78); mercado ≈ 85%. Favoritos de 13.5+ (2010–25): n = 166,
   ganan 90.1% vs 86.4% esperado (p = 0.17); 16 perdieron."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1219")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Basketball-Reference, ESPN, "
             "Reuters (hasta 18 dic). Bajas: iHeart, SportBusy (19 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada pasada, localía +2, "
             "σ 14.7; segunda noche seguida −2.1 (prueba xGol, p = 0.011); bajas como supuesto en puntos.")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (semanas 1–15; "
             "2010–2025 con probabilidad del mercado sin margen). Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
             "× 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap de partidos.")
LEGAL_LL = ("Análisis independiente, no afiliado a LaLiga ni a los clubes. No es recomendación de apuesta. Tabla: Goal, 101greatgoals (18–19 dic). "
            "Modelo xGol Europa v1: ataque y defensa = goles a favor y en contra por partido, encogidos hacia la media (6 partidos); goles Poisson; "
            "localía ×1.15. Puntos esperados: regresión puntos ~ diferencia de goles (r = 0.93, n = 20).")


def covers():
    return {
        "1-nba-lal-den": slide(1, 6, "NBA · Sábado 19 · 20:00 CDMX · Descanso y altura",
            "Lakers 21-6, pero jugaron anoche y hoy suben a 1,600 metros. Nuestro modelo: Denver, 52 de cada 100",
            [Matchup("Lakers", "21-6", "Nuggets", "14-11", sep="visita a · récord"),
             Stats([("−2.1", "puntos que cuesta jugar la 2.ª noche seguida (p = 0.011)", AMBER),
                    ("21 vs 18.6", "victorias de Lakers vs las que da su diferencia de puntos", GHOST),
                    ("38–66%", "rango de 80% para Denver; sin cansancio, Lakers 55%", ACC)])],
            takeaway="Dončić está en duda y a Denver le faltan tres. ¿Pesa más el cansancio o las bajas?",
            style="cover", method=LEGAL_NBA, title_size=48),
        "2-nfl-dal-lar": slide(1, 6, "NFL · Domingo 20 · 15:25 CDMX · Rompemitos",
            "Dallas llega con 13 días de descanso. En 16 años, eso no ha valido ni un punto: 214 partidos",
            [Matchup("Cowboys", "5-8", "Rams", "7-6", sep="visita a · récord"),
             Stats([("p = 0.51", "214 visitantes con 5+ días más de descanso", GHOST),
                    ("5.º vs 31.ª", "ataque y defensa de Dallas (de 32)", AMBER),
                    ("65%", "Rams, nuestro modelo (80%: 54–75%)", ACC)])],
            takeaway="Dallas anota como los mejores y defiende como los peores. ¿El descanso arregla una defensa?",
            style="cover", method=LEGAL_NFL, title_size=50),
        "3-laliga-bar-rso": slide(1, 6, "LaLiga · Sábado 19 · 14:00 CDMX · Regresión a la media",
            "Barcelona ganó 16 de 17 y sus goles lo respaldan. La Real tiene 5 puntos «de más». Modelo xGol: Barça 89%",
            [Matchup("Real Sociedad", "8-1-8", "Barcelona", "16-0-1", sep="visita a · G-E-P"),
             Stats([("68-18", "goles de Barcelona: +50 en 17 partidos", ACC),
                    ("1 de 17", "empates de la Real: pasa 5 de cada 100 veces", AMBER),
                    ("79–94%", "rango de 80% para Barcelona; empate 7%", GHOST)])],
            takeaway="Sin Lamine Yamal en Barcelona. ¿La Real aguanta o le cobran los 5 puntos que no respaldan sus goles?",
            style="cover", method=LEGAL_LL, title_size=46),
        "4-nfl-mia-gb": slide(1, 6, "NFL · Domingo 20 · 12:00 CDMX · Prueba de hipótesis",
            "Miami va 1-12. Aun así, 1 de cada 10 favoritos así de claros ha perdido. Nuestro modelo: Packers 72%",
            [Matchup("Dolphins", "1-12", "Packers", "7-6", sep="visita a · récord"),
             Stats([("16 de 166", "favoritos por 2 touchdowns o más que perdieron (2010–25)", NEG),
                    ("p = 0.17", "¿ganan más de lo esperado? 90% vs 86%: inconcluso", GHOST),
                    ("72% vs 85%", "nuestro modelo vs el mercado para Green Bay", AMBER)])],
            takeaway="Green Bay es 7-6 con una carrera de las peores. ¿Por qué nuestro modelo lo ve menos seguro que el mercado?",
            style="cover", method=LEGAL_NFL, title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
