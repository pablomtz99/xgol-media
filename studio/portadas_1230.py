"""xGol — portadas de las 4 ideas del 30 dic. Diseño v7. Sin xgol-data. Cálculos: models/ideas_1230.py.
1) NBA mié 30 21:00 CDMX, Rockets (22-10) en Warriors (16-17). Houston en back-to-back: perdió 102-119 vs OKC (27) y 113-131 en LAL (29; legz).
   Modelo NBA v1 con back-to-back (−2.1, lab p = 0.011): HOU 58% (80%: 48–68); sin back-to-back 63%; con GSW sin Curry (supuesto −4) 68%.
   Curry: estatus contradictorio (SportBusy: día a día; Surprise: fuera) → no se asume. GSW 11-4 en casa, 5-13 fuera (SportBusy): Fisher p = 0.015.
   Perder por 17+ y 18+ seguidos con su nivel: 1 en 266. Diferencia GSW −0.8 (SportBusy); marcadores de GSW del 26–29 no verificados → margen medio imputado.
2) NFL sáb 2 ene 19:00 CDMX, Chiefs (10-5) en Chargers (3-12). Modelo NFL: KC 73.5% (80%: 66–80). LAC 32.º ataque; P(peor ataque | bootstrap) = 0.31.
   Capturas por intento: LAC 9.7% vs KC 3.4%; pérdidas por partido 1.8 vs 0.8. Semana 6: KC 22-6. Denver 11-4 ya clasificado; KC aún no (KCTV5, Fox).
   Worthy (hombro) no entrena el miércoles (Reid vía Fox). Divisionales sem 17–18 2010–25: local gana 59.3% (285) vs 53.2% resto, p = 0.062 (no significativo).
3) NFL sáb 2 ene 15:30 CDMX, Commanders (7-7-1) en Jaguars (11-4). Modelo NFL: JAX 69.5% (80%: 63–76). JAX 1.ª defensa (−0.107 por jugada); 6-1 en casa.
   WAS forzó 25 pérdidas, JAX 23. Persistencia de pérdidas forzadas (sem 1–8 vs 9–16): r = 0.49, p = 0.005. Cada pérdida neta ≈ 3.8 pts (r = 0.47, n = 240).
   Daniels (codo) práctica completa (TeamRankings 29 dic); Diggs no practicó (enfermedad); Bates (JAX) conmoción.
4) Premier mié 30 13:30 CDMX, Coventry (16.º, 16) vs Brentford (7.º, 26). Europa v0: COV 19 / E 22 / BRE 60 (80% BRE 48–71). Brentford 8 empates:
   P(≥8 | sus goles) = 0.032 (con 20 equipos ≈ 0.48 → indicio). Brentford 26 pts vs 31.6 por goles; Coventry 16 vs 12.3. Coventry 1 empate: P(≤1) = 0.12.
   Bajas (Sports Mole 28 dic; brentfordfc.com): COV sin Awoniyi, Eccles, Wright; Yirenkyi suspendido. BRE sin Schuster, Collins, Hickey, Wilson, Henry; Jensen golpe."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1230")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: TUDN, AP, theScore (tras el 27 dic; 17 partidos por equipo). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango 80% por remuestreo. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–16). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 137 de 206. ")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y bajas: SportBusy, Surprise Sports, legz (29–30 dic). "
             "Nuestro modelo NBA v1: diferencia de puntos por partido + 90% del nivel de 2025-26 (peso 16 partidos), localía +2, σ 14.7; segunda noche seguida −2.1. ")


def covers():
    return {
        "1-nba-hou-gsw": slide(1, 6, "NBA · Miércoles 30 · 21:00 CDMX · Segunda noche seguida",
            "Houston perdió por 17 y por 18. Hoy juega cansado en San Francisco y aun así gana 58 de 100",
            [Matchup("Rockets", "22-10", "Warriors", "16-17", sep="visitan a · récord"),
             Stats([("1 en 266", "perder así dos seguidas con su nivel", NEG),
                    ("11-4 vs 5-13", "Warriors en casa vs de visita (p = 0.015)", AMBER),
                    ("58%", "Houston (80%: 48–68)", ACC)])],
            takeaway="Curry aparece en duda en un reporte y fuera en otro. Si no juega, Houston sube a 68%. ¿Se acaba el bache o Golden State aprovecha su cancha?",
            style="cover", method=LEGAL_NBA + "Houston 58%, Warriors 42%; descansado, Houston 63%. Prueba de casa vs visita: exacta de Fisher (p = 0.015; indicio, una sola prueba entre muchas posibles). "
                                              "Curry no se asume; sin él, supuesto −4 puntos. Marcadores de Golden State del 26 al 29 no verificados: se usa su diferencia media.", title_size=42),
        "2-nfl-kc-lac": slide(1, 6, "NFL · Sábado 2 de enero · 19:00 CDMX · Previa en números",
            "El peor ataque de la NFL recibe a la 2.ª mejor defensa. Los Chargers ganan 1 de cada 4",
            [Matchup("Chiefs", "10-5", "Chargers", "3-12", sep="visitan a · récord"),
             Stats([("32.º", "Los Ángeles en rendimiento por jugada de ataque", NEG),
                    ("9.7% vs 3.4%", "pases que terminan en captura: LAC vs KC", AMBER),
                    ("73.5%", "Chiefs (80%: 66–80)", ACC)])],
            takeaway="Denver ya está en playoffs; Kansas City todavía no. En octubre ganó 22-6. ¿Le alcanza a Los Ángeles para arruinarle el cierre?",
            style="cover", method=LEGAL_NFL + "Chargers 26.5%. Bootstrap por partido: P de que Los Ángeles sea el peor ataque = 0.31 (32.º, pero cerca de otros). "
                                              "Reporte: Fox, KCTV5 (22–30 dic); Worthy (hombro) no entrenó el miércoles.", title_size=44),
        "3-nfl-was-jax": slide(1, 6, "NFL · Sábado 2 de enero · 15:30 CDMX · Prueba de hipótesis",
            "Washington roba más balones que la mejor defensa de la liga. Aun así, Jacksonville gana 7 de cada 10",
            [Matchup("Commanders", "7-7-1", "Jaguars", "11-4", sep="visitan a · récord"),
             Stats([("25 vs 23", "balones recuperados: Washington vs Jacksonville", AMBER),
                    ("p = 0.005", "robar balones sí se repite (r = 0.49)", ACC),
                    ("69.5%", "Jaguars (80%: 63–76)", ACC)])],
            takeaway="Daniels entrena completo pese al codo; Jacksonville va 6-1 en casa. ¿El caos de Washington basta contra la defensa n.º 1?",
            style="cover", method=LEGAL_NFL + "Commanders 30.5%. Persistencia: correlación de balones recuperados por partido, semanas 1–8 vs 9–16 (32 equipos). "
                                              "Cada balón de diferencia vale ≈ 3.8 puntos (regresión, 240 partidos). Reporte: ESPN, TeamRankings (29 dic).", title_size=40),
        "4-pl-cov-bre": slide(1, 6, "Premier League · Miércoles 30 · 13:30 CDMX · ¿Racha o casualidad?",
            "El que más empata visita al que menos. Brentford: 8 empates, y con sus goles eso pasa 1 de cada 31",
            [Matchup("Coventry", "16.º · 16 pts", "Brentford", "7.º · 26 pts", sep="recibe a"),
             Stats([("26 vs 32", "puntos de Brentford: reales vs por sus goles", AMBER),
                    ("1", "empate de Coventry en 17: el menor de la liga", GHOST),
                    ("60%", "Brentford (80%: 48–71); empate 22%", ACC)])],
            takeaway="Coventry ganó 5 de 6 cuando se adelantó y perdió 11 de 12 cuando fue abajo. ¿El primer gol decide todo?",
            style="cover", method=LEGAL_PL + "Coventry 19%. Prueba: Monte Carlo de 17 partidos con los goles de Brentford (P de 8+ empates = 0.032; con 20 equipos ≈ 0.48: indicio). "
                                             "Bajas: Sports Mole (28 dic), brentfordfc.com.", title_size=40),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
