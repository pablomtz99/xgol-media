"""xGol — portadas de las 4 ideas del 23 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1223.py.
1) NBA mié 23, cuatro equipos en su 2.º juego en 2 noches (jugaron el 22): DET@ATL 18:00, OKC@NOP 19:00, DAL@SAC 21:00, GSW@LAC 21:30 CDMX.
   Lab NBA 2025-26: segundo juego seguido −2.1 al margen (p = 0.011). P: DET 42% (31–52), OKC 52% (41–62), DAL 51% (39–61), GSW 27% (18–36).
   Esperadas 1.71 (descansados 1.91). P(los 4) 2.9%; P(ninguno) 10%. Bajas: Covers (al 21 dic) + NBA.com (Curry y Green no jugaron el 22).
2) NBA mié 23 19:00 CDMX, Timberwolves en Bucks (5-26, legz 22 dic). Monte Carlo 100,000: 20 V (80%: 15–25); P(≤9, peor de la historia en 82
   partidos: 76ers 1972-73, 9-73) = 0.2%. Por diferencia: 4.7 V (tienen 5): no es mala suerte. Peor récord: SAC 47%, MIL 32%. MIL 25% (17–34).
3) NFL vie 25 19:15 CDMX, Rams (8-6) en Seahawks (9-5). Rachas 5+ de 6 (2010–25, n = 913): ganan 64% vs 61% esperado (p = 0.041, indicio);
   margen vs esperado +0.45 (p = 0.30). SEA 54% (80%: 43–64). ESPN: Rams 25% de playoffs; con derrota < 1% (SI).
4) NFL vie 25 15:30 CDMX, Bills (12-2) en Broncos (11-3). Localía Denver 2010–25: +2.9 vs +2.0 liga (z = 1.0, p = 0.32; 5.º de 32).
   DEN 8-0 en partidos de una anotación; pitagórica 8.0 V. BUF ataque 2.º por jugada. DEN 47% (80%: 39–54)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1223")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y marcadores: NBA.com, legz, "
             "Basketball-Reference, Hoops Nightly (hasta 22 dic); bajas: Covers (21 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada "
             "pasada, localía +2, σ 14.7; bajas como supuesto en puntos. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (2026, semanas 1–15; 2010–2025). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); "
             "rango por bootstrap. ")


def covers():
    return {
        "1-nba-back-to-back": slide(1, 6, "NBA · Miércoles 23 · desde 18:00 CDMX · Probabilidad compuesta",
            "Cuatro equipos juegan por segunda noche seguida. Que ganen los cuatro: 3 de cada 100",
            [HBars([("Pistons", 42, GHOST), ("Thunder", 52, ACC), ("Mavericks", 51, ACC),
                    ("Warriors", 27, NEG)], 100, "{}%", 330),
             Stats([("−2.1", "puntos por 2 noches seguidas (p = 0.011)", AMBER),
                    ("1.71", "esperadas; descansados: 1.91", ACC),
                    ("10%", "de que pierdan los cuatro", GHOST)])],
            takeaway="Detroit (en Atlanta) sin Cunningham ni Duren; Golden State sin Curry ni Green. ¿Pesa más el cansancio o las bajas?",
            style="cover", method=LEGAL_NBA + "Cansancio: −2.1 por segundo juego seguido (NBA 2025-26, p = 0.011). Rangos 80%. Juegos independientes.", title_size=48),
        "2-nba-min-mil": slide(1, 6, "NBA · Miércoles 23 · 19:00 CDMX · Monte Carlo",
            "Milwaukee va 5-26. Simulamos el resto del año 100,000 veces: termina con 20 victorias",
            [Matchup("Timberwolves", "", "Bucks", "5-26", sep="visitan a · récord"),
             Stats([("15–25", "victorias al final (rango 80%)", GHOST),
                    ("0.2%", "de igualar el peor récord (9-73)", AMBER),
                    ("25%", "Bucks hoy (80%: 17–34)", ACC)])],
            takeaway="Minnesota llega sin Edwards. Los puntos de Milwaukee dan para 4.7 victorias: no es mala suerte. ¿Quién termina último: Milwaukee (32%) o Sacramento (47%)?",
            style="cover", method=LEGAL_NBA + "Récord de Milwaukee: legz (22 dic); diferencia hasta el 20 dic. MIN sin Edwards (−5); MIL sin LeVert, Jaquez, Turner (−3). Simulación contra rival promedio.", title_size=48),
        "3-nfl-la-sea": slide(1, 6, "NFL · Viernes 25 · 19:15 CDMX · Prueba de hipótesis",
            "Seattle ganó 5 de sus últimos 6. En 913 rachas así, el equipo caliente gana apenas 3 de cada 100 más de lo esperado",
            [Matchup("Rams", "8-6", "Seahawks", "9-5", sep="visita a · récord"),
             Stats([("64% vs 61%", "gana vs lo esperado (p = 0.04)", AMBER),
                    ("2.º vs 8.º", "defensa de Seattle vs ataque Rams", GHOST),
                    ("54%", "Seahawks (80%: 43–64)", ACC)])],
            takeaway="Los Rams se juegan la temporada: si pierden, menos de 1% de llegar a playoffs. ¿Pesa más la racha o la urgencia?",
            style="cover", method=LEGAL_NFL + "Rachas 2010–2025: equipos con 5+ victorias en sus 6 juegos previos; esperado = probabilidad previa al juego. Playoffs: ESPN y Sports Illustrated (21–22 dic).", title_size=44),
        "4-nfl-buf-den": slide(1, 6, "NFL · Viernes 25 · 15:30 CDMX · Prueba de hipótesis",
            "Buffalo sube a la altura de Denver en Navidad. ¿Jugar ahí vale más? 16 años dicen que no tanto",
            [Matchup("Bills", "12-2", "Broncos", "11-3", sep="visita a · récord"),
             Stats([("+2.9 vs +2.0", "localía Denver vs liga (p = 0.32)", AMBER),
                    ("8-0", "en juegos de una anotación", NEG),
                    ("47%", "Broncos (80%: 39–54)", ACC)])],
            takeaway="Los puntos de Denver dan para 8-6. Buffalo: 2.º mejor ataque por jugada. ¿Altura, suerte en los cerrados, o las dos?",
            style="cover", method=LEGAL_NFL + "Localía 2010–2025: (margen en casa − margen fuera)/2 por equipo; Denver 5.º de 32, n = 131 en casa.", title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
