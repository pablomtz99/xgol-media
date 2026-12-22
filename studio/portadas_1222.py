"""xGol — portadas de las 4 ideas del 22 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1222.py.
1) NBA mar 22 21:30 CDMX, Mavericks (16-11) en Warriors (15-13): GSW 10-2 en casa, 5-11 fuera (Hoops Nightly). Brecha 52 pts vs 11 esperados:
   p = 0.015 (Monte Carlo), Fisher p = 0.009; con 30 equipos, 37% de que alguno lo muestre → indicio. Encogida: brecha creíble 14 pts.
   GSW 59% (80%: 49–70) con DAL sin Irving, Lively, Washington (−5) y GSW sin Butler, Porzingis (−3.5); si Green no juega, 55%.
2) NBA mié 23 21:00 CDMX, Nuggets (15-12) en Lakers (23-6): LAL 19.9 V por diferencia (+5.7); P(≥23 de 29) = 15%. LAL 63% (80%: 53–73).
   Final LAL 57 V (80%: 51–62). DEN 45 (39–52). Ambos completos (Hoops Nightly 22 dic).
3) NBA mié 23 18:30 CDMX, Spurs (25-6) en Nets (10-18): Monte Carlo SAS 62 V (80%: 57–67); P(mejor récord) 61%; P(≥70) 2.2%.
   Fuera 13-2: P(≥13 de 15 | su nivel) = 9.7%. Hoy SAS 72% (80%: 63–81) sin Fox y Vassell; si descansa Wembanyama, 57%. Diferencia hasta 20 dic.
4) NFL jue 24 19:15 CDMX, Texans (5-9) en Eagles (4-10): PHI con su 3.er QB (McKee probable; Hurts en reserva desde 17 oct, Milton esguince alto).
   2010–25: 3.er QB o más anota 19.3 vs 23.6 del titular (n = 370 vs 6,611; p < 0.001; d = −0.43); vs lo esperado antes del juego +0.2 (p = 0.62).
   PHI 33% (80%: 26–40) con −1.5; total 43 (80%: 26–60). PHI ataque 30.º por jugada, McKee −0.14 por pase (137)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1222")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords, marcadores y bajas: Basketball-Reference, ESPN, "
             "AP, NBA.com, Hoops Nightly (hasta 22 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada pasada, localía +2, σ 14.7; "
             "bajas como supuesto en puntos. Victorias esperadas = 41 + 2.7 × diferencia, por 82. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (2026, semanas 1–15; 2010–2025). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía, −1.5 por tercer quarterback; "
             "P = Φ(margen/13.5); rango por bootstrap. Bajas: philadelphiaeagles.com (21 dic), Forbes, ClutchPoints.")


def covers():
    return {
        "1-nba-dal-gsw": slide(1, 6, "NBA · Martes 22 · 21:30 CDMX · Prueba de hipótesis",
            "Golden State va 10-2 en casa y 5-11 fuera. ¿Fortaleza real o casualidad? Hoy recibe a Dallas",
            [Matchup("Mavericks", "16-11", "Warriors", "15-13", sep="visita a · récord"),
             Stats([("83% vs 31%", "gana en casa vs fuera; lo normal: 54 vs 43", AMBER),
                    ("p = 0.015", "solo; con 30 equipos, 37%: indicio", GHOST),
                    ("59%", "Warriors hoy (rango 80%: 49–70)", ACC)])],
            takeaway="Dallas sin Irving, Lively ni Washington; Golden State sin Butler ni Porzingis. ¿Pesa la casa o las bajas?",
            style="cover", method=LEGAL_NBA + "Bajas: DAL −5, GSW −3.5; Green en duda (si no juega, 55%).", title_size=48),
        "2-nba-den-lal": slide(1, 6, "NBA · Miércoles 23 · 21:00 CDMX · Récord vs realidad",
            "Los Lakers van 23-6, pero sus puntos dan para 20-9. Revancha con Jokić en Los Ángeles",
            [Matchup("Nuggets", "15-12", "Lakers", "23-6", sep="visita a · récord"),
             Stats([("+3.1", "victorias de más; pasa 15 de cada 100", AMBER),
                    ("57", "victorias al final (80%: 51–62)", GHOST),
                    ("63%", "Lakers (rango 80%: 53–73)", ACC)])],
            takeaway="Seis triunfos seguidos, el último por 1 punto. Denver ya perdió con ellos el 19. ¿Se cobra?",
            style="cover", method=LEGAL_NBA + "Ambos sin bajas importantes (Hoops Nightly, 22 dic).", title_size=48),
        "3-nba-sas-bkn": slide(1, 6, "NBA · Miércoles 23 · 18:30 CDMX · Monte Carlo",
            "San Antonio va 25-6 sin Fox. Simulamos el resto del año 50,000 veces: termina con el mejor récord 61%",
            [Matchup("Spurs", "25-6", "Nets", "10-18", sep="visita a · récord"),
             Stats([("62", "victorias al final (80%: 57–67)", ACC),
                    ("13-2", "de visita; con su nivel, 1 en 10", AMBER),
                    ("72%", "Spurs hoy (rango 80%: 63–81)", GHOST)])],
            takeaway="Llegar a 70: 2 de cada 100. Si descansa Wembanyama, hoy baja a 57%. ¿Mejor equipo o el que mejor sobrevive a las bajas?",
            style="cover", method=LEGAL_NBA + "SAS sin Fox, Vassell y K. Johnson (−4). Diferencia de puntos hasta el 20 dic (marcador vs Milwaukee sin verificar). Simulación contra rival promedio.", title_size=46),
        "4-nfl-hou-phi": slide(1, 6, "NFL · Jueves 24 · 19:15 CDMX · Prueba de hipótesis",
            "Philadelphia va por su tercer quarterback. En 370 casos así se anotan 4.3 puntos menos",
            [Matchup("Texans", "5-9", "Eagles", "4-10", sep="visita a · récord"),
             Stats([("19.3 vs 23.6", "puntos con 3.er quarterback vs titular (p < 0.001)", NEG),
                    ("30.º de 32", "ataque de Philadelphia, por jugada", AMBER),
                    ("33%", "Eagles en casa (rango 80%: 26–40)", ACC)])],
            takeaway="Sin Hurts desde octubre y sin Milton: entra McKee. Puntos esperados: 43 (80%: 26–60). ¿Le alcanza a Houston, que también va 5-9?",
            style="cover", method=LEGAL_NFL, title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
