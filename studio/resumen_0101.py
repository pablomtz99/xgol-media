"""xGol — Resumen del jueves 31 dic. Probabilidad fijada ANTES (portadas_1229, idea 2; propuesta, no publicada en Instagram). Cálculo: models/ideas_0101.py.
NFL (nflverse games.csv + pbp, sem 17): Ravens 30 – Bengals 37 (tiempo extra) ✓ (CIN 64%, 80%: 56–71). Brier 0.130.
Líneas oficiales: bengals.com y local12 (31 dic): Burrow 36/59, 410 yd, 4 TD; Chase 12-185-3; Henry 15-105-2; Brissett 22/29, 311, 1 TD; CIN 11-5 y campeón AFC Norte; BAL 5-10-1.
BAL por jugada +0.164 (su mejor partido sin Jackson; antes −0.101, sd 0.147, n 11; z 1.81). Con/sin Jackson, 16 partidos: +0.174 vs −0.079, Welch p = 0.003.
Prob. en vivo mínima de CIN 14.5% (nflverse, 4.º cuarto 6:31, 23-27). NFL OOS 138 de 207 (esp 127.3), Brier 0.223, calibración p = 0.21; 70%+: 25 de 31."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res0101")
K = "Resumen · Jueves 31 de diciembre"
T = 4
METHOD = ("Método: probabilidad fijada el 29 de diciembre, antes del partido. Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
          "× 61.6 + 1.5; P = Φ(margen/13.5). Rendimiento por jugada = puntos esperados que suma cada jugada (EPA). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. "
          "Calibración: ji cuadrada por tramos, semanas 3–17 con datos previos a cada partido. Datos: nflverse (CC-BY 4.0); líneas: bengals.com, local12. "
          "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Cincinnati 37, Baltimore 30 en tiempo extra. Le dimos 64% y cumplió, pero sufriendo",
              [Hero("1 de 1", "Nuestro único número del jueves: Bengals 64% (80%: 56–71). Ganaron y son campeones del Norte de la AFC.", ACC),
               Stats([("0.130", "error de la noche (Brier); una moneda da 0.25", ACC),
                      ("14.5%", "lo más bajo que llegó Cincinnati en vivo (4.º cuarto)", AMBER),
                      ("11-5", "Bengals; Ravens quedan 5-10-1", GHOST)])],
              takeaway="Acertar no siempre es cómodo: a 6:31 del final, Baltimore ganaba 27-23 y la probabilidad en vivo daba a Cincinnati 1 de cada 7.",
              style="cover", title_size=48),
        slide(2, T, "NFL · Jueves 31 · Ravens en Cincinnati", "Burrow lanzó para 410 yardas y Chase atrapó 3 touchdowns",
              [Results([(True, "Ravens 30 · Bengals 37 (TE)", "Cincinnati 64%")]),
               Stats([("36 de 59", "pases de Burrow: 410 yardas y 4 touchdowns", ACC),
                      ("12-185-3", "Chase: recepciones, yardas y touchdowns", ACC),
                      ("15-105-2", "Henry: acarreos, yardas y touchdowns", AMBER),
                      ("22 de 29", "Brissett: 311 yardas y 1 touchdown", AMBER)]),
               Stats([("+0.18 / +0.16", "puntos por jugada: CIN / BAL", GHOST),
                      ("10/17 · 3/9", "terceras oportunidades: CIN · BAL", ACC),
                      ("2 · 4", "capturas recibidas: CIN · BAL", GHOST)])],
              takeaway="Cincinnati ganó con el brazo: su juego por tierra restó (−0.09 por jugada) mientras el aéreo sumó +0.24.",
              title_size=46),
        slide(3, T, "Lo que probamos", "Baltimore sin Jackson tuvo su mejor noche. Aun así, la prueba se sostiene",
              [Stats([("+0.17", "puntos por jugada con Jackson (4 partidos)", ACC),
                      ("−0.10", "sin Jackson, antes del jueves (11)", NEG),
                      ("+0.16", "el jueves, con Brissett", AMBER)]),
               Tests([(True, "Ravens peor sin Jackson", "16 partidos: +0.17 por jugada con él, −0.08 sin él.", "Welch p = 0.003"),
                      (False, "El jueves fue normal para Baltimore", "+0.16: el mejor de 12 sin Jackson; raro, no imposible.", "z = 1.8"),
                      (True, "Calibración NFL 2026", "Esperábamos 127.3 aciertos; van 138 de 207.", "p = 0.21")])],
              title_size=44),
        slide(4, T, "Jueves 31", "Un partido, un acierto. NFL 2026: 138 de 207 con datos previos",
              [Bullets(["Cincinnati 64%: ganó 37-30 en tiempo extra y es campeón del Norte.",
                        "Baltimore jugó su mejor partido sin Jackson (+0.16 por jugada) y aun así perdió.",
                        "Chase: 185 yardas y 3 touchdowns; Burrow, 4 pases de anotación.",
                        "Cuando dijimos 70% o más, acertamos 25 de 31."])],
              takeaway="¿Cincinnati llega a playoffs como contendiente o depende demasiado de Burrow y Chase?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
