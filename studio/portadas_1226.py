"""xGol — portadas de las 4 ideas del 26 dic (para el domingo 27). Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1226.py.
1) NBA dom 27 14:30 CDMX, Thunder (17-14) en Rockets (22-8; SportBusy). OKC ganó 64 en 2025-26: con ese nivel, P(≤17 de 31) = 3.2% (binomial).
   Bajas (SportBusy, sin fecha): OKC sin Jalen Williams, Holmgren, Wallace, Mitchell, Jaylin Williams, Sorber (supuesto −7); HOU sin Jabari Smith Jr. (−1.5).
   HOU 76% (80%: 67–84); sin bajas 63%. OKC ganó en MIN el 25 (114-107) con las bajas.
2) NFL dom 27 15:25 CDMX, 49ers (13-1) en Chiefs (9-5). SF pitagórica 10.3; 5-0 en cerrados (P = 1/32 con moneda). 2010–25: 21 equipos con ≥12 V en sus
   primeros 14: después ganan 29 de 48 (60%) vs 73% pitagórico y 88% récord (z = −1.95, p = 0.05). Modelo: KC 49.4% → SF 51% (80%: 43–58).
   Bajas (TeamRankings, 25 dic): SF sin Evans, Samuel, Lenoir, Puni; KC sin Norman-Lott, Anudike-Uzomah; Humphrey en duda. QB de SF sin confirmar.
3) NFL dom 27 19:20 CDMX, Jaguars (10-4) en Cowboys (5-9). Hitos (dallascowboys.com, 22 dic; nflverse cuadra): J. Williams 957 yd carrera, Pickens 960 rec,
   Prescott 3,714 pase. Remuestreo de sus 14 partidos ajustado por defensa de JAX (carrera ×0.88, pase ×0.96): 64% / 71% / 36%; los 3 = 21% (80%: 7–36);
   si fueran independientes 16%. JAX 62% (80%: 53–70). JAX clasificado; DAL eliminado; regresa Lawrence (theScore).
4) Premier dom 27 13:00 CDMX (19:00 GMT), Crystal Palace (18.º, 12; 22-38) vs Arsenal (1.º, 37; 28-14). 38 GC vs 22.6 de media: Poisson P = 0.002
   (con 20 equipos, 0.04). Europa v0: CRY 18.6 / E 21.5 / ARS 59.9 (80% ARS 47–72). ARS portería a cero 36%. ARS 37 pts vs 31.6 por goles (P = 0.17).
   Sin Saka; Mateta fuera o en duda (fuentes en conflicto: Squawka, LittleBigRedDot)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1226")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y marcadores: ESPN, NBA.com (hasta 25 dic); "
             "bajas: SportBusy y TeamRankings. Nuestro modelo NBA v1: puntos por partido + nivel de la temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–16; 2010–2025). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 128 de 194. ")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: footballwebpages (tras la jornada 16). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango por remuestreo. ")


def covers():
    return {
        "1-nba-okc-hou": slide(1, 6, "NBA · Domingo 27 · 14:30 CDMX · Prueba de hipótesis",
            "Oklahoma City ganó 64 partidos el año pasado. Con ese nivel, un 17-14 pasa 3 de cada 100",
            [Matchup("Thunder", "17-14", "Rockets", "22-8", sep="visitan a · récord"),
             Stats([("3%", "con su nivel de 2025-26", AMBER),
                    ("−7", "puntos por seis bajas", GHOST),
                    ("76%", "Rockets (80%: 67–84)", ACC)])],
            takeaway="El viernes ganó en Minnesota sin Jalen Williams ni Holmgren. ¿Bache por bajas o un equipo que ya no es el mismo?",
            style="cover", method=LEGAL_NBA + "Prueba: binomial con la probabilidad por partido de un equipo de 64 victorias. "
                                              "OKC sin J. Williams, Holmgren, Wallace, Mitchell, Jaylin Williams ni Sorber; HOU sin Jabari Smith Jr.", title_size=46),
        "2-nfl-sf-kc": slide(1, 6, "NFL · Domingo 27 · 15:25 CDMX · Regresión a la media",
            "San Francisco va 13-1, pero sus puntos dicen 10. En Kansas City, nuestro modelo ve un volado",
            [Matchup("49ers", "13-1", "Chiefs", "9-5", sep="visitan a · récord"),
             Stats([("5-0", "en cerrados (azar: 3%)", AMBER),
                    ("60%", "ganan después los 12-2 (2010–25)", GHOST),
                    ("51%", "49ers (80%: 43–58)", ACC)])],
            takeaway="Desde 2010, los 12-2 o mejor ganan 60% después: más cerca de sus puntos que de su récord. ¿Récord o puntos?",
            style="cover", method=LEGAL_NFL + "Pitagórica: PF^2.37/(PF^2.37+PA^2.37). 21 equipos con ≥ 12 victorias en sus primeros 14 (2010–2025): 29 de 48 después; "
                                              "vs 73% pitagórico, z = −1.95, p = 0.05. Bajas: TeamRankings (25 dic).", title_size=44),
        "3-nfl-jax-dal": slide(1, 6, "NFL · Domingo 27 · 19:20 CDMX · Probabilidad compuesta",
            "Tres Cowboys a un partido de su cifra redonda. Que lo logren los tres: 1 de cada 5",
            [HBars([("Williams 43 yd", 64, ACC), ("Pickens 40 yd", 71, ACC), ("Prescott 286 yd", 36, AMBER)], 100, "{}%", 300),
             Stats([("21%", "los tres el mismo día (80%: 7–36)", AMBER),
                    ("1.ª", "defensa de Jacksonville por jugada", GHOST),
                    ("62%", "Jaguars (80%: 53–70)", ACC)])],
            takeaway="Les faltan 43 yardas por tierra (1,000), 40 por recepción (1,000) y 286 por pase (4,000). Dallas ya está eliminado; Jacksonville recupera a Lawrence. ¿Quién llega?",
            style="cover", method=LEGAL_NFL + "Monte Carlo: remuestreo de los 14 partidos de Dallas, escalado por lo que permite Jacksonville (carrera ×0.88, pase ×0.96); "
                                              "conserva la relación entre los tres dentro de cada partido (si fueran independientes: 16%).", title_size=46),
        "4-pl-cry-ars": slide(1, 6, "Premier League · Domingo 27 · 13:00 CDMX · Prueba de hipótesis",
            "Crystal Palace recibió 38 goles en 16 partidos. A un equipo promedio, por azar, le pasa 2 de cada 1,000",
            [Matchup("Palace", "18.º · 12 pts", "Arsenal", "1.º · 37 pts", sep="recibe al"),
             Stats([("38 vs 23", "goles recibidos vs media de la liga", NEG),
                    ("36%", "de que Arsenal no reciba gol", GHOST),
                    ("60%", "Arsenal (80%: 47–72)", ACC)])],
            takeaway="Arsenal suma 37 puntos con goles de 32: el líder también exprime los suyos. Sin Saka. ¿Aguanta Palace al líder?",
            style="cover", method=LEGAL_PL + "Prueba: Poisson con la media de la liga (22.6 en 16); corregida por 20 equipos, P = 0.04. Empate 21%, Palace 19%. "
                                             "Puntos esperados por goles: Monte Carlo. Mateta, en duda.", title_size=44),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
