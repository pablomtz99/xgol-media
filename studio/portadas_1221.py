"""xGol — portadas de las 4 ideas del 21 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1221.py.
1) NFL lun 21 19:15 CDMX, Patriots (7-6) en Chiefs (9-4), ángulo PUNTOS (la portada del 20 dic era quién gana). Suplentes 2010–25: 18.8 pts vs 23.4 titulares
   (n = 1,285); −0.95 vs mercado (p < 0.001). Total esperado 43.6 → 40.0 con suplente (−3.5, p < 0.001); 80%: 23–57; liga 46.2. OOS 2026 n = 159:
   error medio 11.0 vs 11.2 con el promedio de la liga. DeVito en duda (pecho), Maye y Henderson fuera (patriots.com, 20 dic).
2) NBA lun 21 19:00 ET = 18:00 CDMX, 76ers (19-9) en Hornets (9-18): PHI −0.9 por partido → 13.2 V esperadas (Hoopsmatic coincide: +5.8); 10-0 en partidos
   de ≤6 pts (Hoopsmatic). P(≥19 de 28) = 2.2%; P(algún equipo de 30 con ese exceso) = 25%. CHA 52% (80%: 41–63) con PHI sin Embiid (3.5) y CHA sin Knueppel (2).
3) Premier lun 21 14:00 CDMX, Aston Villa (5-7-3) en Chelsea (7-2-6): CHE 44% (80%: 30–59), E 21, AVL 36; 3+ goles 76% (80%: 63–85), liga 54%.
   Chelsea 57 goles en 15 (3.8/p): p = 0.02 solo; con 20 equipos → indicio. Tabla: Sky Sports + Sport News Africa (20 dic). Bajas: The False 9.
4) NBA mar 22 19:00 CDMX, Pistons (16-12) en Thunder (15-13): OKC 59% (80%: 48–69), DET sin Cunningham (4) y OKC sin Holmgren (2.5).
   P(≤15 de 28 | nivel 25-26, 64 V) = 0.35% ≈ 1 en 285. Proyección 48 V (80%: 42–54). Bajas: Hoops Nightly, ESPN (20–21 dic)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1221")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (2026, semanas 1–15; 2010–2025). "
             "Puntos esperados: promedio de lo que anota uno y permite el otro, encogido a la media de la liga (4 partidos), −3.5 por quarterback suplente; "
             "error típico 13.2 puntos. Fuera de muestra 2026: 159 partidos, error medio 11.0. Bajas: reporte oficial de los Patriots (20 dic).")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Basketball-Reference, ESPN, AP, "
             "Hoopsmatic, Hoops Nightly (hasta 20 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada pasada, localía +2, σ 14.7; "
             "bajas como supuesto en puntos. Victorias esperadas = 41 + 2.7 × diferencia, por 82. ")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: Sky Sports, Sport News Africa (20 dic). "
            "Bajas: The False 9. Modelo xGol Europa v1: ataque y defensa = goles a favor y en contra por partido, encogidos hacia la media (6 partidos); "
            "goles Poisson; localía ×1.15. Prueba: goles de Chelsea contra el promedio de la liga, Poisson.")


def covers():
    return {
        "1-nfl-ne-kc-puntos": slide(1, 6, "NFL · Lunes 21 · 19:15 CDMX · Prueba de hipótesis",
            "Con quarterback suplente se anotan 18.8 puntos, no 23.4. Patriots–Chiefs: esperamos 40 en total",
            [Matchup("Patriots", "7-6", "Chiefs", "9-4", sep="visita a · récord"),
             Stats([("−4.6", "puntos con suplente (n = 1,285)", NEG),
                    ("40 vs 46", "puntos esperados hoy vs promedio de la liga", ACC),
                    ("2.ª de 32", "defensa de Kansas City, por jugada", AMBER)])],
            takeaway="Rango de 80%: 23 a 57. Con DeVito, en duda, anotaron 26 y 9. ¿Cuál Patriots aparece?",
            style="cover", method=LEGAL_NFL, title_size=48),
        "2-nba-phi-cha": slide(1, 6, "NBA · Lunes 21 · 18:00 CDMX · Récord vs realidad",
            "Philadelphia va 19-9 y le han metido más puntos de los que anota. Hoy, sin Embiid, es un volado",
            [Matchup("76ers", "19-9", "Hornets", "9-18", sep="visita a · récord"),
             Stats([("10-0", "en juegos de 6 puntos o menos", AMBER),
                    ("19 vs 13.2", "victorias reales vs las que dan sus puntos (p = 0.02)", NEG),
                    ("52%", "Charlotte (rango 80%: 41–63)", ACC)])],
            takeaway="Que alguno de los 30 equipos llegue así de inflado pasa 1 de cada 4 veces. ¿Temple o suerte?",
            style="cover", method=LEGAL_NBA + "Hoy: PHI sin Embiid (−3.5), CHA sin Knueppel (−2).", title_size=48),
        "3-pl-che-avl": slide(1, 6, "Premier League · Lunes 21 · 14:00 CDMX · Goles esperados",
            "Los partidos de Chelsea traen 3.8 goles, el número más alto de la liga. Modelo xGol: 3 o más hoy, 76%",
            [Matchup("Aston Villa", "5-7-3", "Chelsea", "7-2-6", sep="visita a · G-E-P"),
             Stats([("76% vs 54%", "de ver 3+ goles: hoy vs un partido promedio", ACC),
                    ("44 · 21 · 36", "% Chelsea · empate · Villa", GHOST),
                    ("p = 0.02", "57 goles en 15 juegos: solo indicio", AMBER)])],
            takeaway="Un punto los separa en la tabla. Rango de 80% para 3+ goles: 63–85%. ¿Lluvia de goles o se cierra?",
            style="cover", method=LEGAL_PL, title_size=48),
        "4-nba-det-okc": slide(1, 6, "NBA · Martes 22 · 19:00 CDMX · Regresión a la media",
            "Oklahoma City ganó 64 el año pasado y hoy va 15-13. Con ese nivel, pasa 1 vez en 285",
            [Matchup("Pistons", "16-12", "Thunder", "15-13", sep="visita a · récord"),
             Stats([("48", "victorias al final (80%: 42–54)", AMBER),
                    ("+2.6 vs +3.7", "diferencia por partido: Thunder y Pistons", GHOST),
                    ("59%", "Thunder (rango 80%: 48–69)", ACC)])],
            takeaway="Detroit llega sin Cunningham; Thunder, sin Holmgren ni Jalen Williams. ¿Bache por bajas o fin de una era?",
            style="cover", method=LEGAL_NBA + "Bajas: DET sin Cunningham (−4), OKC sin Holmgren (−2.5).", title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
