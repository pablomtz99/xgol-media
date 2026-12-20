"""xGol — portadas de las 4 ideas del 20 dic. Diseño v7. Sin xgol-data (repo privado no adjuntado). Cálculos: models/ideas_1220.py.
1) NFL dom 20 15:25 CDMX, Broncos (10-3) en Raiders (5-8): DEN 58% (80%: 50–66); mercado 69%. Pitagórica 7.5 V; 7-0 en 1 posesión (0.5^7 = 1/128).
   2010–25: récord en 1 posesión sem ≤14 vs resto r = 0.05 (p = 0.29, n = 454); 26 equipos ≥85% en cerrados → 52% después. DEN sin J. Cooper (Athlon 19 dic).
2) NFL lun 21 19:15 CDMX, Patriots (7-6) en Chiefs (9-4): KC 77% (80%: 67–84) con suplente −2.2; sin ajuste 71%; mercado 78%. NE ataque/jugada
   Maye +0.033 (655 jugadas) → DeVito −0.097 (115). Suplentes 2010–25: −2.2 pts vs titular (p < 0.001, 304 equipos, 1,285 partidos); −1.8 vs mercado (p < 0.001).
   Maye fuera (peroné), DeVito probable con molestia en costillas (ClutchPoints 19 dic).
3) NBA dom 20 19:00 CDMX, Pistons (16-11) en Celtics (20-8): BOS 73% (80%: 64–82) con DET sin Cunningham (−4), Duren/Queta 50%; sin bajas 63%.
   BOS +9.5 → 22.8 V esperadas; P(≤20 de 28) = 13%. Bajas: iHeart 20 dic, ESPN 19 dic.
4) LaLiga dom 20 14:00 CDMX, Real Madrid (13-1-3, 40) en Deportivo (4-7-5, 19): RM 65% (80%: 51–76), E 20%, D 16%. Liga MC: P(RM campeón) 1.7%
   (80%: 0.3–8.7%); si gana 2.2%. Dépor 7 empates en 16 (liga 26.5%): p = 0.10. Bajas: Futbolfantasy, Bolavip (19–20 dic)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1220")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (semanas 1–15; "
             "2010–2025 con probabilidad del mercado sin margen). Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
             "× 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap de partidos. Victorias esperadas: pitagórica (exp. 2.37).")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Basketball-Reference, ESPN, "
             "AP, Canadian Press (hasta 19 dic). Bajas: iHeart (20 dic), ESPN (19 dic). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada "
             "pasada, localía +2, σ 14.7; bajas como supuesto en puntos. Victorias esperadas = 41 + 2.7 × diferencia, por 82.")
LEGAL_LL = ("Análisis independiente, no afiliado a LaLiga ni a los clubes. No es recomendación de apuesta. Tabla: Goal, 101greatgoals, ESPN (18–20 dic). "
            "Bajas: Futbolfantasy, Bolavip. Modelo xGol Europa v1: ataque y defensa = goles a favor y en contra por partido, encogidos hacia la media "
            "(6 partidos); goles Poisson; localía ×1.15. Liga: 100,000 temporadas simuladas contra rivales promedio (no incluye el clásico pendiente).")


def covers():
    return {
        "1-nfl-den-lv": slide(1, 6, "NFL · Domingo 20 · 15:25 CDMX · Regresión a la media",
            "Denver va 10-3 y 7-0 en partidos cerrados. Sus puntos valen 7.5 victorias. Nuestro modelo: Broncos 58%",
            [Matchup("Broncos", "10-3", "Raiders", "5-8", sep="visita a · récord"),
             Stats([("7-0", "en cerrados; a pura moneda, 1 en 128", AMBER),
                    ("52%", "ganaron sus cerrados después 26 equipos así (2010–25)", GHOST),
                    ("58% vs 69%", "modelo vs mercado para Denver (80%: 50–66%)", ACC)])],
            takeaway="Ataque 19.º, defensa 10.º y sin Jonathon Cooper. ¿Es temple en los cierres o se le acaba la suerte?",
            style="cover", method=LEGAL_NFL, title_size=48),
        "2-nfl-ne-kc": slide(1, 6, "NFL · Lunes 21 · 19:15 CDMX · Prueba de hipótesis",
            "Sin Drake Maye, el ataque de los Patriots pasó de sumar a restar en cada jugada. Nuestro modelo: Chiefs 77%",
            [Matchup("Patriots", "7-6", "Chiefs", "9-4", sep="visita a · récord"),
             Stats([("+0.03 → −0.10", "puntos por jugada: con Maye y con DeVito", NEG),
                    ("−2.2", "por QB suplente; n = 1,285, p < 0.001", AMBER),
                    ("67–84%", "rango de 80% para Kansas City; mercado 78%", ACC)])],
            takeaway="Los suplentes rinden 1.8 puntos menos de lo que espera el mercado. ¿DeVito, con dolor de costillas, rompe la tendencia?",
            style="cover", method=LEGAL_NFL, title_size=48),
        "3-nba-det-bos": slide(1, 6, "NBA · Domingo 20 · 19:00 CDMX · Récord vs realidad",
            "Boston va 20-8 y sus puntos valen casi 23 victorias. Detroit, sin Cunningham. Nuestro modelo: Celtics 73%",
            [Matchup("Pistons", "16-11", "Celtics", "20-8", sep="visita a · récord"),
             Stats([("+9.5", "diferencia por partido; 2.º nivel de la liga", ACC),
                    ("13%", "de ir 20-8 o peor con ese nivel (p = 0.13)", GHOST),
                    ("64–82%", "rango de 80% Boston; con Cunningham, 63%", AMBER)])],
            takeaway="Duren, Green y Reed en duda. ¿A Detroit le alcanza sin su estrella en Boston?",
            style="cover", method=LEGAL_NBA, title_size=46),
        "4-laliga-dep-rma": slide(1, 6, "LaLiga · Domingo 20 · 14:00 CDMX · Simulación Monte Carlo",
            "Real Madrid está a 11 del Barça. Aunque gane hoy en Riazor, el título le sale 2 de cada 100. Modelo xGol: Madrid 65%",
            [Matchup("Real Madrid", "13-1-3", "Deportivo", "4-7-5", sep="visita a · G-E-P"),
             Stats([("1.7%", "Madrid campeón (80%: 0.3–8.7%)", NEG),
                    ("65 · 20 · 16", "% Madrid · empate · Dépor", ACC),
                    ("7 de 16", "empates del Dépor; liga 26.5%: p = 0.10", GHOST)])],
            takeaway="100,000 temporadas simuladas. Sin Huijsen, Asencio ni Rodrygo. ¿Le queda Liga al Madrid?",
            style="cover", method=LEGAL_LL, title_size=44),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
