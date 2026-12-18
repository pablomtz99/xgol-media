"""xGol — Resumen del jueves 17 dic: 3 probabilidades fijadas ANTES (portadas_1217: SF@LAC 78.7%, DAL@PHI 70%, ATL@DEN 67%).
Cálculo: models/ideas_1218.py. Resultados: CBS/AP (PHI 111-108), ESPN + JOX (ATL 122-115, remontada de 19), ESPN + 49erswebzone (SF 31-21; Purdy 3 TD)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1218")
K = "Resumen · Jueves 17 de diciembre"
T = 6
METHOD = ("Método: probabilidades fijadas el 17 de diciembre, antes de los partidos. NBA: nuestro modelo NBA v1 (puntos por partido + nivel "
          "de la temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos). NFL: nuestro modelo NFL v0 (rendimiento por jugada, σ 13.5). "
          "Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Suma de aciertos: Poisson-binomial. Datos: nflverse, CBS/AP, ESPN. "
          "Análisis independiente, no afiliado a la NBA, la NFL ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "2 de 3: San Francisco y Filadelfia cumplieron; Atlanta remontó 19 en la altura",
              [Hero("2 de 3", "favoritos de nuestros modelos ganaron. Esperábamos 2.2; el 2 era el resultado más probable (44 de cada 100).", ACC),
               Stats([("0.195", "error de la noche (Brier); moneda = 0.25", ACC),
                      ("13 de 13", "en NBA cuando dimos 70% o más, desde el 30 de noviembre", AMBER),
                      ("38 de 62", "aciertos NBA desde el 30 de noviembre; esperábamos 37.5", GHOST)])],
              takeaway="Una noche corta, con un fallo que duele: 67% para Denver y perdió en casa.",
              style="cover", title_size=52),
        slide(2, T, "NFL y NBA · jueves 17 · resultados", "Los dos favoritos más claros ganaron; el de 67% no",
              [Results([(True, "Chargers 21 · 49ers 31", "San Francisco 79% · NFL"),
                        (True, "76ers 111 · Mavericks 108", "Filadelfia 70% · NBA"),
                        (False, "Nuggets 115 · Hawks 122", "Denver 67% · NBA")]),
               Stats([("3 TD", "de Purdy (327 yardas); SF iba 21-7 al medio", ACC),
                      ("31 + 30", "Maxey y Embiid; Filadelfia cortó 4 derrotas", ACC),
                      ("13-1", "49ers; los Chargers quedan 0-7 en casa", GHOST)])],
              takeaway="Local primero. Filadelfia ganó por 3, justo el tipo de partido que dábamos 30% de perder.",
              title_size=54),
        slide(3, T, "NBA · Denver · el fallo", "Denver ganaba por 19 y perdió por 7",
              [Hero("+19 → −7", "Denver llegó a ir 62-43 en el segundo cuarto. Atlanta ganó el segundo tiempo 66-49.", NEG),
               Stats([("32", "puntos de Alexander-Walker (Atlanta)", NEG),
                      ("10", "pérdidas de Jokić (29 pts, 9 asist.), igualó su máximo", AMBER),
                      ("18", "rebotes ofensivos que permitió Denver", AMBER)])],
              takeaway="Atlanta jugó sin McCollum; Denver, sin los tres que llegaron del cambio por Aaron Gordon.",
              title_size=58),
        slide(4, T, "Lo que probamos", "Arriba de 70% seguimos sin fallar; entre 60 y 69%, 8 de 14",
              [HBars([("0 o 1 acierto", 19, GHOST), ("2 aciertos", 44, ACC), ("3 aciertos", 37, GHOST)], 50, "{}%", 300),
               Tests([(True, "Lo más probable eran 2 aciertos (44%)", "Salieron 2.", "esperados 2.16"),
                      (True, "Los favoritos NBA de 70% o más ganan", "13 de 13 desde el 30 nov.", "esperábamos 10.0"),
                      (None, "¿Somos prudentes arriba de 70%?", "Indicio: 13 de 13 pasa 3 de cada 100 veces si 77% fuera lo correcto.", "n = 13 · p ≈ 0.03")])],
              title_size=52),
        slide(5, T, "Calibración NBA · 62 probabilidades · 30 nov al 17 dic", "Dijimos 37.5 aciertos; van 38",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (28 casos)", "56%", "50%"),
                      ("De 60 a 69% (14 casos)", "64%", "57%"),
                      ("70% o más (13 casos)", "77%", "100%")], colors=[GHOST, ACC]),
               Stats([("0.208", "error promedio; moneda = 0.25", ACC),
                      ("p = 0.90", "aciertos vs esperados: sin desvío", GHOST)])],
              takeaway="En total, casi exacto: 38 contra 37.5. Por tramos, con muestras chicas, se compensa.",
              title_size=58),
        slide(6, T, "Hoy y mañana", "Hoy: 12 partidos de NBA. Sábado: Bears–Bills, dos equipos de 11-2",
              [Bullets(["Esperábamos 2.2 aciertos y fueron 2: el resultado más probable.",
                        "NBA desde el 30 de noviembre: 38 de 62, con 37.5 esperados.",
                        "70% o más: 13 de 13. Entre 60 y 69%: 8 de 14.",
                        "Hoy, Lakers–Timberwolves otra vez, ahora sin Anthony Edwards."])],
              takeaway="¿Atlanta remontó por talento o porque Denver regaló 18 balones?",
              style="end", method=METHOD, title_size=52),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
