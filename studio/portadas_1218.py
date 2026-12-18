"""xGol — portadas de las 4 ideas del 18 dic. Diseño v7. Sin xgol-data (repo privado no adjuntado). Cálculos: models/ideas_1218.py.
1) NFL sáb 19 19:20 CDMX, Bears (11-2) en Bills (11-2): BUF 57% (80%: 50–65); mercado 59%. Pitagórica 8.7 y 8.9 V; P(≥11) 14% y 17%; cerrados 6-1 y 6-2.
   Duelos de equipos ≥75% (sem 12+, 2010–25): local 57% vs 54% esperado, n=28, p=0.77.
2) NBA vie 18, 12 partidos: favoritos esperados 7.8 (80%: 6–10), moda 8; 12 de 12 ≈ 1 en 215; sin bajas 8.1. LAL@MIN: MIN 59% → 52% sin Edwards.
3) PL dom 20 10:30 CDMX, Man United (2-5-8) en Arsenal (10-4-1): ARS 71% (80%: 59–81), E 17%, MUN 12%. Arsenal 34 pts vs 27.8 por DG (z 2.3; con 20 equipos → indicio).
4) NFL dom 20 19:20 CDMX, Lions (10-3) en Vikings (10-3): MIN 49% (80%: 40–57). MIN ataque 27.º, defensa 4.ª; DET ataque 2.º, defensa 24.ª.
   Divisionales 2010–25: local 54.6% vs 55.1% esperado, n=1,536, p=0.65."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1218")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Champs or Chumps "
             "(hasta 15 dic) + Basketball-Reference, ESPN (16–17 dic). Bajas: TalkBasket, KFAN (18 dic). Nuestro modelo NBA v1: puntos por partido + nivel "
             "de la temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos. Suma de aciertos: Poisson-binomial.")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (semanas 1–15; "
             "2010–2025 con probabilidad del mercado sin margen). Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
             "× 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap de partidos. Victorias esperadas: pitagórica (exp. 2.37).")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla antes de la J16: Sport News Africa "
            "(17 dic). Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; 2.8 goles por partido (supuesto). "
            "Puntos esperados: regresión puntos ~ diferencia de goles en la tabla (r = 0.92).")


def covers():
    return {
        "1-nfl-chi-buf": slide(1, 6, "NFL · Sábado 19 · 19:20 CDMX · Regresión a la media",
            "Dos 11-2 frente a frente, y por sus puntos ninguno debería pasar de 9. Bills, 57 de cada 100",
            [Matchup("Bears", "11-2", "Bills", "11-2", sep="visita a · récord"),
             Stats([("8.7 y 8.9", "victorias que dan sus puntos (Chicago y Buffalo)", AMBER),
                    ("6-1 y 6-2", "en partidos decididos por 8 o menos", ACC),
                    ("50–65%", "rango de 80% para Buffalo", GHOST)])],
            takeaway="Los dos ganan los cerrados más de lo normal. El sábado, uno de los dos tiene que dejar de hacerlo.",
            style="cover", method=LEGAL_NFL, title_size=50),
        "2-nba-noche-12": slide(1, 6, "NBA · Viernes 18 · 12 partidos · Probabilidad compuesta",
            "Si ganan los 12 favoritos, pasa 1 vez cada 215 noches. Lo más probable: 8",
            [HBars([("6 o menos", 21, NEG), ("7 u 8 aciertos", 45, ACC), ("9 aciertos", 20, GHOST), ("10 o más", 14, AMBER)], 50, "{}%", 330),
             Stats([("7.8", "aciertos esperados (80%: 6–10)", ACC),
                    ("85%", "el más claro: Boston vs Utah", GHOST),
                    ("52%", "Minnesota sin Edwards (59% con él)", AMBER)])],
            takeaway="Edwards, Cunningham, Banchero, Holmgren: las bajas dejan seis partidos entre 51 y 59%. ¿Cuántos atinamos?",
            style="cover", method=LEGAL_NBA, title_size=54),
        "3-pl-ars-mun": slide(1, 6, "Premier League · Domingo 20 · 10:30 CDMX · Regresión a la media",
            "Arsenal tiene 6 puntos más de los que dan sus goles. Ante el 19.º, modelo xGol: 71 de cada 100",
            [Matchup("Man United", "2-5-8", "Arsenal", "10-4-1", sep="visita a · G-E-P"),
             Stats([("34 vs 27.8", "puntos reales vs los que da su diferencia de goles", AMBER),
                    ("59–81%", "rango de 80% para Arsenal; empate 17%", GHOST),
                    ("4 de 5", "empates en sus últimos 5 partidos", NEG)])],
            takeaway="El colchón de 6 puntos sale de ganar justo. ¿Líder que sabe cerrar o ventaja que se va a desinflar?",
            style="cover", method=LEGAL_PL, title_size=50),
        "4-nfl-det-min": slide(1, 6, "NFL · Domingo 20 · 19:20 CDMX · Datos que se contradicen",
            "Minnesota va 10-3 con el ataque 27.º de 32. Contra Detroit, nuestro modelo: 49 de cada 100",
            [Matchup("Lions", "10-3", "Vikings", "10-3", sep="visita a · récord"),
             Stats([("2.º vs 4.ª", "ataque de Detroit vs defensa de Minnesota", ACC),
                    ("21", "balones recuperados por Minnesota", AMBER),
                    ("40–57%", "rango de 80% para Minnesota", GHOST)])],
            takeaway="Y la localía en duelos de división no vale más que en el resto (1,536 partidos, p = 0.65). ¿Gana el ataque o la defensa?",
            style="cover", method=LEGAL_NFL, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
