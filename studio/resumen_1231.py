"""xGol — Resumen del miércoles 30 dic. Probabilidades fijadas ANTES (portadas_1228 ideas 2–4, portadas_1229 ideas 3–4, portadas_1230 ideas 1 y 4;
propuestas, no publicadas en Instagram). Cálculo: models/resumen_1231_calc.py. Favoritos 4 de 6 (esperado 3.1; P(≥4) = 0.37).
Premier 3 vías 0.443 (parejo 0.667). HOU 58% ✗ 105-106 sin Durant (descanso); GSW sin Curry. NBA acumulado 56 de 94 (esp 58.0), calibración p = 0.86."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1231")
K = "Resumen · Miércoles 30 de diciembre"
T = 4
METHOD = ("Método: probabilidades fijadas del 28 al 30 de diciembre, antes de los partidos. Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8), goles Poisson, localía +0.30. "
          "Nuestro modelo NBA v1: diferencia de puntos + 90% del nivel 2025-26 (peso 16 partidos), localía +2, σ 14.7, descanso −2.1. "
          "Error (Brier) = (probabilidad − resultado)²; moneda = 0.25; en 3 vías, reparto parejo = 0.667. P(≥4 de 6): Poisson-binomial exacta. Calibración: ji cuadrada por tramos. "
          "Datos: Fox Sports, ESPN, theScore, ontourfootball, AP/Archysport, Yardbarker. Análisis independiente, no afiliado a la NBA, la Premier League ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "4 de 6 favoritos. Esperábamos 3. Liverpool remontó con 10 rivales",
              [Hero("4 de 6", "Arsenal, Man Utd, Chelsea y Brentford cumplieron. Fallamos en Villa Park y en San Francisco, por 1 punto.", ACC),
               Stats([("3.1", "aciertos esperados con nuestras probabilidades", GHOST),
                      ("0.44", "error en Premier (Brier 3 vías); repartir parejo da 0.67", ACC),
                      ("106-105", "Warriors sobre Houston; le dábamos 58% a Houston", NEG)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=52),
        slide(2, T, "Miércoles 30 · lo que dijimos vs lo que pasó", "Premier: 4 de 5 favoritos. Villa iba 2-0 y se quedó con 10",
              [Results([(True, "Fulham 1 · Arsenal 2", "Arsenal 55%"),
                        (True, "Man Utd 2 · Sunderland 0", "Man Utd 41%"),
                        (True, "Ipswich 0 · Chelsea 4", "Chelsea 49%; 3+ goles 54%"),
                        (True, "Coventry 1 · Brentford 3", "Brentford 60%"),
                        (False, "Aston Villa 2 · Liverpool 5", "Villa 45%; Liverpool 30%"),
                        (False, "Warriors 106 · Rockets 105", "Houston 58%")]),
               Stats([("40'", "roja a Mings, con Villa 2-0", NEG),
                      ("20 vs 4", "tiros de Chelsea vs Ipswich", ACC),
                      ("18 de 27", "tiros libres de Houston", AMBER),
                      ("+6", "Arsenal sobre City (4+: 63%)", ACC)])],
              takeaway="Con 11 contra 10 por 50 minutos, Liverpool metió 5. Ese partido cambió en una tarjeta.",
              title_size=46),
        slide(3, T, "Lo que probamos · barras: cuántos aciertos esperar de 6", "¿Fue suerte acertar 4? No: 1 de cada 3 veces sale 4 o más",
              [HBars([("0 a 2 aciertos", 32, GHOST), ("3 aciertos", 32, GHOST), ("4 aciertos", 25, ACC), ("5 o 6", 12, ACC)], 40, "{}%", 300),
               Tests([(True, "4+ de 6 con nuestras probabilidades", "Pasa 37 de cada 100 veces: noche normal, ni suerte ni fallo.", "Poisson-binomial, P = 0.37"),
                      (True, "Calibración NBA 2026-27", "Esperábamos 58.0; van 56 de 94.", "p = 0.86"),
                      (False, "Ambos anotan en Old Trafford (57%)", "Sunderland no anotó: 2-0.", "Brier 0.325")])],
              title_size=44),
        slide(4, T, "Miércoles 30", "Una buena noche en Inglaterra. Houston se quedó a un tiro",
              [Bullets(["Premier: 4 de 5 favoritos; error 0.44 contra 0.67 de repartir parejo.",
                        "Villa–Liverpool: 2-0 al minuto 26, roja al 40, 2-5 final.",
                        "Houston, sin Durant, perdió por 1 y falló 9 tiros libres.",
                        "Arsenal cierra el año con 41 puntos, 6 sobre Man City."])],
              takeaway="¿La roja explica el 2-5 o Liverpool ya venía mejor?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
