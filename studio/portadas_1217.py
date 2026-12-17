"""xGol — portadas de las 4 ideas del 17 dic. Diseño v7. Sin xgol-data (repo privado no adjuntado). Cálculos: models/ideas_1217.py.
1) NFL jue 17 19:15 CDMX, 49ers (12-1) en Chargers (2-11): SF 78% (80%: 71–83). Rompemitos jueves: favoritos 2010–25 (sin Acción de Gracias)
   n=221, ganaron 69.2% vs 64.6% esperado (p=0.14); favoritos de 75%+ en jueves: 30 de 31.
2) NBA jue 17 18:00 CDMX, Mavericks (15-10, 2.ª noche, sin Washington ni Lively) en 76ers (18-9, dif −1.0): PHI 70% (80%: 60–79); 58% sin bajas.
   PHI 18 V vs 12.6 por puntos, P(≥18) = 0.029.
3) NBA jue 17 20:00 CDMX, Hawks (15-10, sin J. Johnson ni McCollum) en Nuggets (14-10): DEN 67% (80%: 57–77); 55% con ATL completo; 62–72% si las bajas valen 3–7.
4) NBA vie 18 19:00 CDMX, Lakers (20-6) en Timberwolves (20-8), revancha 48 h después: MIN 59% (80%: 48–70); antes del miércoles 59.5%."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1217")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Champs or Chumps "
             "(hasta 15 dic) + Basketball-Reference (16 dic). Bajas: Athlon, iHeart (17 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada "
             "pasada, localía +2, σ 14.7; bajas como supuesto en puntos; segunda noche seguida −2.1 (laboratorio xGol, p = 0.011).")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (semanas 1–14; "
             "jueves 2010–2025 sin Acción de Gracias, probabilidad del mercado sin margen). Nuestro modelo NFL: margen = ½ × (rendimiento neto por "
             "jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5). Bajas: 49erswebzone, SI (16 dic).")


def covers():
    return {
        "1-nfl-sf-lac-jueves": slide(1, 6, "NFL · Jueves 17 · 19:15 CDMX · Rompemitos",
            "«El jueves todo puede pasar»: 221 partidos dicen que no. 49ers, 78 de cada 100",
            [Matchup("49ers", "12-1", "Chargers", "2-11", sep="visita a · récord"),
             Stats([("30 de 31", "favoritos claros que ganaron en jueves (2010–2025)", ACC),
                    ("p = 0.14", "los jueves no traen más sorpresas", AMBER),
                    ("71–83%", "rango de 80% para San Francisco", GHOST)])],
            takeaway="San Francisco ya es campeón de división y no tendrá a Lenoir. ¿Le baja el pie al acelerador?",
            style="cover", method=LEGAL_NFL, title_size=50),
        "2-nba-dal-phi": slide(1, 6, "NBA · Jueves 17 · 18:00 CDMX · Regresión a la media",
            "El récord más inflado de la NBA es favorito: Filadelfia, 70 de cada 100",
            [Matchup("Mavericks", "15-10", "76ers", "18-9", sep="visita a · récord"),
             Stats([("18 vs 12.6", "victorias reales vs las que dan sus puntos", AMBER),
                    ("3 en 100", "probabilidad de ese récord con su diferencia de −1.0", NEG),
                    ("60–79%", "rango de 80% para Filadelfia", GHOST)])],
            takeaway="Dallas llega en su segunda noche seguida y sin Washington ni Lively. ¿Pesa más el cansancio o los números?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "3-nba-atl-den": slide(1, 6, "NBA · Jueves 17 · 20:00 CDMX · Previa en números",
            "Atlanta sube a 1,600 metros sin Jalen Johnson ni McCollum: Denver, 67 de cada 100",
            [Matchup("Hawks", "15-10", "Nuggets", "14-10", sep="visita a · récord"),
             Stats([("55 → 67%", "Denver: Atlanta completo vs Atlanta con bajas", AMBER),
                    ("57–77%", "rango de 80% para Denver", GHOST),
                    ("−0.4", "diferencia de Denver: ganó 14 con puntos de 12", NEG)])],
            takeaway="Las bajas mueven 12 puntos de probabilidad. ¿Cuánto vale de verdad un titular?",
            style="cover", method=LEGAL_NBA, title_size=50),
        "4-nba-lal-min-revancha": slide(1, 6, "NBA · Viernes 18 · 19:00 CDMX · Revancha",
            "Dončić metió 42 y ganó en Minnesota. 48 horas después, nuestro modelo casi no se movió",
            [Matchup("Lakers", "20-6", "Timberwolves", "20-8", sep="visita a · récord"),
             Stats([("59.5 → 59%", "Minnesota antes y después del miércoles", AMBER),
                    ("48–70%", "rango de 80% para Minnesota", GHOST),
                    ("1 de 28", "lo que pesa un partido en su nivel", ACC)])],
            takeaway="Un partido no cambia a un equipo, pero sí cambia la conversación. ¿Revancha o los Lakers barren?",
            style="cover", method=LEGAL_NBA, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
