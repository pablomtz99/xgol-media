"""xGol — Resumen del lunes 28 dic. Probabilidad fijada ANTES (portadas_1227, idea 2; propuesta, no publicada en Instagram). Cálculo: models/ideas_1229.py.
NFL (nflverse games.csv + pbp): Giants 10 – Lions 17 ✓ (DET 63%, 80%: 55–71). Brier 0.137. Capturas de DET: 2 en 36 intentos (esperábamos 3 a 4; P(≤2) = 0.28).
St. Brown (en duda) jugó: 104 yd. McCarthy 31 pases. DET 12-3, NYG 8-6-1. NFL OOS 137 de 206 (esp 126.7), Brier 0.223, calibración p = 0.21; 70%+: 25 de 31."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1229")
K = "Resumen · Lunes 28 de diciembre"
T = 4
METHOD = ("Método: probabilidad fijada el 27 de diciembre, antes del partido. Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
          "× 61.6 + 1.5; P = Φ(margen/13.5). Capturas: log5 con tasas por intento de pase. Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. "
          "Calibración: ji cuadrada por tramos, semanas 3–16 con datos previos a cada partido. Datos: nflverse (CC-BY 4.0). "
          "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Detroit 17, Giants 10. Le dimos 63% a los Lions y cumplieron",
              [Hero("1 de 1", "El lunes solo teníamos un número: Lions 63% (80%: 55–71). Ganaron por 7.", ACC),
               Stats([("0.137", "error de la noche (Brier); una moneda da 0.25", ACC),
                      ("2", "capturas de Detroit; esperábamos 3 a 4", AMBER),
                      ("12-3", "Detroit, ya con 12 victorias", GHOST)])],
              takeaway="La regresión a la media alcanzó a los Giants: 8-5-1 con más puntos en contra que a favor, y otra derrota.",
              style="cover", title_size=54),
        slide(2, T, "NFL · Lunes 28 · Giants en Detroit", "Acertamos el ganador. Fallamos en las capturas",
              [Results([(True, "Giants 10 · Lions 17", "Detroit 63%"),
                        (False, "2 capturas de Detroit", "esperábamos 3 a 4")]),
               Stats([("104", "yardas de St. Brown, que estaba en duda", ACC),
                      ("2 de 36", "intentos de pase de Nueva York terminaron en captura", AMBER),
                      ("0", "balones perdidos por Nueva York; Detroit perdió 2", NEG),
                      ("28%", "prob. de 2 o menos capturas con nuestra tasa", GHOST)])],
              takeaway="Detroit presionó menos de lo esperado y aun así ganó: los Giants no regalaron el balón, pero solo sumaron 10 puntos.",
              title_size=50),
        slide(3, T, "Lo que probamos", "NFL 2026 con datos previos: 137 de 206 y bien calibrados",
              [HBars([("50–60%: dijimos", 55, GHOST), ("50–60%: pasó", 65, ACC), ("60–70%: dijimos", 64, GHOST), ("60–70%: pasó", 63, ACC),
                      ("70%+: dijimos", 76, GHOST), ("70%+: pasó", 81, ACC)], 100, "{}%", 300),
               Tests([(False, "Capturas esperadas (3 a 4)", "Fueron 2; cabe en el azar.", "P(≤2) = 0.28"),
                      (True, "Calibración NFL 2026", "Esperábamos 126.7 aciertos; van 137.", "p = 0.21")])],
              title_size=46),
        slide(4, T, "Lunes 28", "Un partido, un acierto. El jueves, Ravens en Cincinnati",
              [Bullets(["Detroit 63%: ganó 17-10 y llega a 12-3.",
                        "Capturas: 2, por debajo de las 3 a 4 que esperábamos.",
                        "St. Brown jugó pese a estar en duda: 104 yardas.",
                        "NFL 2026: 137 de 206 con datos previos; error medio 0.223."])],
              takeaway="¿Los Giants (8-6-1) llegan a playoffs o la regresión a la media ya los alcanzó?",
              style="end", method=METHOD, title_size=48),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
