"""xGol — portadas de las 4 ideas del 25 dic (para el sábado 26). Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1225.py.
1) NFL sáb 26 15:30 CDMX, Bengals (9-5) en Colts (4-10). IND 2-6 en cerrados (≤8); 2010–25: equipos con ≤25% en ≥6 cerrados ganan después 26 de 54 (48%,
   p = 0.79 vs 50%) → la mala suerte en cerrados no se arrastra, ni la buena. CIN 61% (80%: 50–70). CIN ataque 7.º, defensa 21.º; IND ataque 29.º.
   Burrow limitado (dolor), 'expected to play' (FOX19 22–23 dic). Chase Brown en duda (tobillo; ESPN, Bleacher Report). NFL v0 fuera de muestra 2026: 125/191, Brier 0.224.
2) NFL sáb 26 19:00 CDMX, Commanders (6-7-1) en Vikings (10-4). WAS +11 en pérdidas (3.º) y −20 de diferencia de puntos. Persistencia del margen de
   pérdidas 2026 sem. 1–8 → 9–16: r = 0.16 (p = 0.37, n = 32); rendimiento por jugada: r = 0.70 (p < 0.001). MIN 57% (80%: 49–64). MIN defensa 4.ª, ataque 27.º;
   pitagórica 8.6 vs 10 V. Bajas (vikings.com 24 dic): MIN sin Van Noy ni Oliver; WAS sin Burks, Q. Martin, Omenihu; Luvu duda. MIN clasifica si gana (A to Z).
3) Premier J17 sáb 26 14:00 CDMX, Newcastle (8.º, 25; 25-21) vs Man City (2.º, 31; 32-21). Europa v0: NEW 37.5 / E 25.1 / MCI 37.4 (80% MCI 27–50).
   Sin Wissa (−8% goles NEW, supuesto): MCI 39.5. NEW 3 GC en 5 (The Analyst): P(≤3 | su media 1.31/p) = 0.11 → no es prueba de mejora. Opta: 33.5/25.6/40.9.
4) Premier J17 sáb 26 9:00 CDMX, Fulham (17.º, 13) vs Brighton (3.º, 30). BHA 11 GC en 16 vs 22.6 esperados (Poisson P = 0.005; con 20 equipos 0.10 → indicio).
   BHA 30 pts vs 36.0 esperados por sus goles: P(≤30) = 0.12. Europa v0: FUL 19.4 / E 21.7 / BHA 59.0 (80% BHA 47–69). FUL 9 sin ganar (FootballDream)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1225")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–16; 2010–2025). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 125 de 191, Brier 0.224. ")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: footballwebpages (tras la jornada 16, 21 dic). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango por remuestreo. ")


def covers():
    return {
        "1-nfl-cin-ind": slide(1, 6, "NFL · Sábado 26 · 15:30 CDMX · Prueba de hipótesis",
            "Indianápolis va 2-6 en partidos cerrados. En 16 años, esa mala suerte no se arrastra",
            [Matchup("Bengals", "9-5", "Colts", "4-10", sep="visitan a · récord"),
             Stats([("48%", "ganan después (26 de 54)", GHOST),
                    ("p = 0.79", "frente a una moneda: es azar", AMBER),
                    ("61%", "Bengals (80%: 50–70)", ACC)])],
            takeaway="Cincinnati necesita ganar para su división, con Burrow adolorido y Chase Brown en duda. ¿Le alcanza el ataque 7.º de la liga?",
            style="cover", method=LEGAL_NFL + "Cerrados: diferencia ≤ 8. 2010–2025: 47 equipos con ≤ 25% en ≥ 6 cerrados (semanas 1–15). "
                                              "Burrow: FOX19 (22–23 dic); Brown: ESPN, Bleacher Report.", title_size=48),
        "2-nfl-was-min": slide(1, 6, "NFL · Sábado 26 · 19:00 CDMX · Regresión a la media",
            "Washington roba 11 balones más de los que pierde y aun así va 6-7-1. Ese margen no se repite",
            [Matchup("Commanders", "6-7-1", "Vikings", "10-4", sep="visitan a · récord"),
             Stats([("r = 0.16", "pérdidas: 1.ª mitad vs 2.ª (p = 0.37)", AMBER),
                    ("r = 0.70", "rendimiento por jugada sí se repite", ACC),
                    ("57%", "Vikings (80%: 49–64)", ACC)])],
            takeaway="Minnesota asegura playoffs si gana: defensa 4.ª, ataque 27.º. ¿Le alcanza a Washington lo único que le sale bien?",
            style="cover", method=LEGAL_NFL + "Persistencia: correlación entre semanas 1–8 y 9–16 de 2026, 32 equipos. "
                                              "Bajas: reporte final de los Vikings (24 dic).", title_size=46),
        "3-pl-new-mci": slide(1, 6, "Premier League · Sábado 26 · 14:00 CDMX · Previa en números",
            "Newcastle contra Manchester City: un volado perfecto, 37% contra 37%",
            [Matchup("Newcastle", "8.º · 25 pts", "Man City", "2.º · 31 pts", sep="recibe a"),
             Stats([("25%", "de empate; 3 o más goles: 54%", GHOST),
                    ("p = 0.11", "Newcastle: 3 recibidos en 5, sin prueba", AMBER),
                    ("39%", "City si Newcastle pierde 8% de gol sin Wissa", ACC)])],
            takeaway="Haaland lleva 15 goles en 16 partidos; Newcastle ganó 4 de sus últimos 5. ¿Quién rompe el empate?",
            style="cover", method=LEGAL_PL + "Bajas: RotoWire, The Analyst, Sportsmole (22–23 dic). Prueba: goles recibidos de Newcastle vs su media, Poisson.",
            title_size=50),
        "4-pl-ful-bha": slide(1, 6, "Premier League · Sábado 26 · 9:00 CDMX · Récord vs realidad",
            "Brighton recibió 11 goles en 16 partidos. Sus goles valen 36 puntos; tiene 30",
            [Matchup("Fulham", "17.º · 13 pts", "Brighton", "3.º · 30 pts", sep="recibe a"),
             Stats([("11 vs 23", "goles recibidos vs promedio de la liga", ACC),
                    ("12%", "de tan pocos puntos así", AMBER),
                    ("59%", "Brighton (80%: 47–69)", ACC)])],
            takeaway="Fulham no gana en 9 jornadas y no tiene a Robinson ni a Charles, suspendidos. ¿Llega la racha de puntos que a Brighton le falta?",
            style="cover", method=LEGAL_PL + "Pruebas: Poisson de goles recibidos (p = 0.005; con 20 equipos, 0.10: indicio) y Monte Carlo de puntos con sus goles. "
                                              "Bajas: Squawka, FootballDream (21–23 dic).", title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
