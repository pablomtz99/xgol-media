"""xGol — Resumen del martes 29 dic. Probabilidades fijadas ANTES (portadas_1228 idea 1 y portadas_1229 idea 1; propuestas, no publicadas en Instagram).
Cálculo: models/ideas_1230.py. NBA: Thunder 116-104 Bucks ✓ (OKC 73%, 80%: 64–81; ESPN 401910216, AP): Gilgeous-Alexander 40 en su regreso; MIL 5-29, 11 seguidas.
Premier: Hull 0-5 Leeds ✗ (HUL 42 / E 25 / LEE 33; footballwebpages 593093, theScore 98438): xG 0.18–2.33, tiros 2–15; Leeds por 5+: 1 en 316 con el modelo.
Menos de 3 goles (47%) ✗. Brier NBA 0.073; Premier 3 vías 0.688 (parejo 0.667). NBA acumulado 56 de 93 (esp 57.4), calibración p = 0.89; 70%+: 21 de 26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1230")
K = "Resumen · Martes 29 de diciembre"
T = 4
METHOD = ("Método: probabilidades fijadas el 28 y 29 de diciembre, antes de los partidos. Nuestro modelo NBA v1: diferencia de puntos + 90% del nivel 2025-26 "
          "(peso 16 partidos), localía +2, σ 14.7; bajas como supuesto. Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8), goles Poisson, localía +0.30. "
          "Error (Brier) = (probabilidad − resultado)²; moneda = 0.25; en 3 vías, reparto parejo = 0.667. Calibración: ji cuadrada por tramos. "
          "Datos: ESPN, AP, footballwebpages, theScore. Análisis independiente, no afiliado a la NBA, la Premier League ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Thunder sí, Hull no: 1 de 2. Leeds ganó 5-0 donde le dábamos 33%",
              [Hero("1 de 2", "Oklahoma City cumplió con 73%. En Hull, el modelo veía a los locales arriba (42%) y Leeds los goleó.", ACC),
               Stats([("0.073", "error del Thunder (Brier); una moneda da 0.25", ACC),
                      ("1 en 316", "ganar por 5 o más, para Leeds, según el modelo", NEG),
                      ("40", "puntos de Gilgeous-Alexander en su regreso", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=52),
        slide(2, T, "Martes 29 · lo que dijimos vs lo que pasó", "Acertamos en Oklahoma City. Fallamos ganador y goles en Hull",
              [Results([(True, "Bucks 104 · Thunder 116", "Oklahoma City 73%"),
                        (False, "Hull 0 · Leeds 5", "Hull 42%; Leeds 33%"),
                        (False, "5 goles en Hull", "menos de 3: 47%")]),
               Stats([("2.3 vs 0.2", "goles esperados por ocasiones: Leeds vs Hull", NEG),
                      ("15 vs 2", "tiros: Leeds vs Hull", NEG),
                      ("11", "derrotas seguidas de Milwaukee (5-29)", AMBER),
                      ("17 de 25", "tiros metidos por la estrella del Thunder", ACC)])],
              takeaway="Hull no fue mala suerte: Leeds generó más de 12 veces sus ocasiones. Ese partido lo perdimos con justicia.",
              title_size=48),
        slide(3, T, "Lo que probamos · barras: calibración NBA 2026-27", "La defensa de Leeds sí era muro: 14 goles en 18 y otra vez en cero",
              [HBars([("50–60%: dijimos", 55, GHOST), ("50–60%: pasó", 52, ACC), ("60–70%: dijimos", 64, GHOST), ("60–70%: pasó", 56, ACC),
                      ("70%+: dijimos", 75, GHOST), ("70%+: pasó", 81, ACC)], 100, "{}%", 300),
               Tests([(True, "Leeds recibe poco", "14 en 18 vs 25 de media; sola, rara.", "P = 0.012; con 20 equipos 0.21"),
                      (True, "Calibración NBA 2026-27", "Esperábamos 57.4; van 56 de 93.", "p = 0.89")])],
              title_size=44),
        slide(4, T, "Martes 29", "Un acierto, un tropiezo. Hoy, Premier y Houston en San Francisco",
              [Bullets(["Thunder 73%: ganó 116-104 con 40 de Gilgeous-Alexander.",
                        "Hull 42%: perdió 0-5; Leeds tuvo 15 tiros por 2.",
                        "Leeds suma 14 goles en contra en 18: su defensa ya parece real.",
                        "NBA: 56 de 93 con datos previos; con 70% o más, 21 de 26."])],
              takeaway="¿Leeds ya es candidato a Europa o fue una noche perfecta?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
