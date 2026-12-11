"""xGol — Resumen del jueves 10 dic: 3 probabilidades fijadas ANTES (portadas_1210, 10 dic): Minnesota 64%, Cruz Azul 44% (ida), Filadelfia 52%; más 4+ capturas 65%.
Cálculo: studio/models/resumen_1211.py. Fuentes: theScore (MIN–NE), Cinemedios con FotMob/Opta y ClaroSports (CAZ–CHV), Philadelphia Inquirer (DET–PHI)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1211")
K = "Resumen · Jueves 10 de diciembre"
T = 6
METHOD = ("Método: probabilidades fijadas el 10 de diciembre, antes de cada partido. Nuestro modelo NFL v0 (rendimiento por jugada, ajuste por mariscal), "
          "nuestro modelo NBA v1 (puntos por partido + nivel de la temporada pasada) y el modelo xGol Liga MX v0 (goles Poisson). "
          "Error (Brier) = (probabilidad − resultado)²; una moneda da 0.25. Goles esperados (xG) = cuántos goles suelen dar esos tiros. Suma de aciertos: Poisson-binomial. "
          "Datos: theScore, Cinemedios (FotMob/Opta), ClaroSports, Philadelphia Inquirer. "
          "Análisis independiente, no afiliado a la NFL, la NBA, la Liga MX ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "2 de 3: Vikings y Cruz Azul sí. Filadelfia, no",
              [Results([(True, "Vikings 10 · Patriots 9", "Vikings 64%"),
                        (True, "Cruz Azul 2 · Chivas 1", "Cruz Azul 44%"),
                        (False, "Pistons 110 · 76ers 93", "76ers 52%")]),
               Stats([("2 de 3", "aciertos; esperábamos 1.6", ACC),
                      ("0.24", "error de la noche (Brier); moneda = 0.25", AMBER),
                      ("13 de 26", "desde el 30 de noviembre; esperábamos 14.4", AMBER)])],
              takeaway="Una noche normal, sin brillo: acertamos lo que daba el modelo. El detalle, lámina por lámina.",
              style="cover", title_size=58),
        slide(2, T, "NFL · Semana 14 · Vikings en Patriots", "Minnesota ganó por 1, con 3 capturas: menos de las que esperábamos",
              [Table(("Vikings", "Patriots"),
                     [("Yardas totales", "323", "193"),
                      ("Yardas por pase (netas)", "252", "139"),
                      ("Yardas por tierra", "71", "54"),
                      ("Intercepciones lanzadas", "2", "2"),
                      ("Terceras oportunidades", "3 de 13", "5 de 15")], colors=[ACC, GHOST]),
               Stats([("3", "capturas a DeVito; esperábamos 4.5 (80%: 2–7)", AMBER),
                      ("65%", "le dimos a 4 o más: no llegó", NEG),
                      ("16 de 33", "pases completos de DeVito, 163 yardas", GHOST)])],
              takeaway="130 yardas más y aun así se ganó por un punto: un touchdown de Mason y cuatro goles de campo en total.",
              title_size=50),
        slide(3, T, "Liga MX · Final de ida · Cruz Azul–Chivas", "Cruz Azul generó el doble y remontó con una chilena",
              [Table(("Cruz Azul", "Chivas"),
                     [("Goles esperados (xG)", "1.76", "0.82"),
                      ("Tiros", "21", "6"),
                      ("Posesión", "61%", "39%"),
                      ("Toques en el área rival", "25", "14")], colors=[ACC, GHOST]),
               Stats([("60%", "gana Cruz Azul con esas ocasiones (Poisson)", ACC),
                      ("44%", "le dimos antes del partido", AMBER),
                      ("62%", "hoy es campeón (80%: 49–74%)", ACC)])],
              takeaway="Castillo 11', Gabriel Fernández 55' e Ibáñez 81'. Govea se fue expulsado. El 1-1 era nuestro marcador más probable (11 de cada 100).",
              title_size=54),
        slide(4, T, "NBA · Pistons en 76ers", "Filadelfia perdió por 17 en casa: su récord pesó menos que sus puntos",
              [HBars([("Ganadas", 18, AMBER), ("Por puntos", 13.2, GHOST)], 25, "{} victorias", 220),
               Stats([("3 de 20", "triples de Filadelfia", NEG),
                      ("17", "pérdidas de balón, su máximo de la temporada", NEG),
                      ("26", "puntos de Detroit en segundas oportunidades", ACC),
                      ("+0.9", "puntos por partido de Filadelfia ahora (antes +1.6)", AMBER)])],
              takeaway="Ayer dijimos: 18-6 con puntos de 13-11. Ganamos el argumento, perdimos el partido: le dábamos 52%. Detroit jugó sin Cunningham ni Duren.",
              title_size=52),
        slide(5, T, "Lo que probamos", "Dos sí, dos no",
              [Tests([(True, "Minnesota gana (64%)", "Con el ajuste por mariscal. Sin él, el modelo daba 46%.", "error 0.13"),
                      (False, "4 o más capturas (65%)", "Hubo 3: dentro del rango de 2 a 7, pero no llegó al umbral.", "Poisson, media 4.5 · P(3) = 0.17"),
                      (True, "Cruz Azul, lo más probable de la ida (44%)", "Ganó y generó más del doble en goles esperados.", "error 3 vías 0.47 vs 0.67 de repartir parejo"),
                      (False, "Filadelfia gana (52%)", "Perdió por 17. Era casi una moneda.", "error 0.28")])],
              takeaway="Un acierto de 64% y un fallo de 52% pesan distinto: por eso medimos el error, no solo los aciertos.",
              title_size=60),
        slide(6, T, "Calibración · 26 probabilidades · 30 nov al 10 dic", "Cuando dimos 60% o más, acertamos 5 de 6",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (13 casos)", "56%", "38%"),
                      ("60% o más (6 casos)", "68%", "83%")], colors=[GHOST, ACC]),
               Stats([("13 de 26", "aciertos; esperábamos 14.4 (80%: 11–18)", AMBER),
                      ("0.22", "error promedio; esperado 0.24, moneda 0.25", ACC)])],
              takeaway="¿Cruz Azul aguanta el 2-1 en el Akron o Chivas la remonta?",
              style="end", method=METHOD, title_size=54),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
