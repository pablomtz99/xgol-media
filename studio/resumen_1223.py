"""xGol — Resumen del martes 22 dic: 2 probabilidades fijadas ANTES (portadas_1221: DET@OKC, OKC 59%; portadas_1222: DAL@GSW, GSW 59%).
OJO: esas previas se propusieron pero no se publicaron en Instagram. Cálculo: models/ideas_1223.py.
Resultados: DET 127-117 en OKC (fantasyteamadvice, play-by-play final; SGA 31, D. Robinson 22); DAL 128-118 en GSW (NBA.com + SportBusy;
Flagg 29, Podziemski 29 y 11 asistencias). Curry y Green no jugaron (NBA.com box; Covers: Curry fuera por el codo desde el 21)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1223")
K = "Resumen · Martes 22 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 21 y 22 de diciembre, antes de los partidos. Nuestro modelo NBA v1: puntos por partido + nivel de la "
          "temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos. Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. "
          "Suma de aciertos: Poisson-binomial. Calibración: χ² por tramos. Datos: NBA.com, SportBusy, FantasyTeamAdvice, Covers. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "0 de 2: Detroit y Dallas ganaron de visita. Así se ve cuando fallamos",
              [Hero("0 de 2", "favoritos ganaron. Esperábamos 1.18 en promedio.", NEG),
               Stats([("0.348", "error de la noche (Brier); una moneda da 0.25", NEG),
                      ("1 de 6", "noches así traen 0 aciertos con dos 59%", AMBER),
                      ("42%", "habríamos dado a Golden State sabiendo que Curry no jugaba", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=52),
        slide(2, T, "NBA · martes 22 de diciembre", "Los dos locales cayeron por 10 puntos",
              [Results([(False, "Pistons 127 · Thunder 117", "Oklahoma City 59%"),
                        (False, "Mavericks 128 · Warriors 118", "Golden State 59%")]),
                Stats([("31", "puntos de Gilgeous-Alexander; no alcanzó", GHOST),
                       ("29", "puntos de Flagg en San Francisco", ACC),
                       ("29 y 11", "puntos y asistencias de Podziemski, sin Curry ni Green", AMBER)])],
              takeaway="Detroit ganó en Oklahoma City sin Cunningham. Golden State jugó sin sus dos pilares.",
              title_size=56),
        slide(3, T, "Lo que probamos", "¿Se rompió el modelo? 0 de 2 pasaba 17 de cada 100 noches",
              [HBars([("0 aciertos", 17, NEG), ("1 acierto", 48, GHOST), ("2 aciertos", 35, GHOST)], 60, "{}%", 270),
               Tests([(False, "«Dos fallos seguidos prueban que el modelo falla»", "Con 1.18 esperados, 0 de 2 pasa 1 de cada 6 noches. Lo que cuenta es el acumulado.", "P(0) = 17%"),
                      (True, "Nos faltó información, no método", "Fijamos 59% sin saber que Curry y Green no jugarían. Con esas bajas el modelo da 42%.", "−6.5 pts"),
                      ])],
              title_size=52),
        slide(4, T, "Calibración NBA · 79 probabilidades · 30 nov al 22 dic", "Dijimos 48.3 aciertos; van 46. Dentro de lo normal",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (38 casos)", "55%", "47%"),
                      ("De 60 a 69% (15 casos)", "65%", "60%"),
                      ("70% o más (19 casos)", "76%", "84%")], colors=[GHOST, ACC]),
               Stats([("0.221", "error promedio; moneda = 0.25", ACC),
                      ("0.77", "valor p de la prueba de calibración por tramos: sin desvío", GHOST)])],
              takeaway="El tramo de 50 a 59% va 18 de 38: ahí están los casi volados, y ahí seguimos trabajando.",
              title_size=56),
        slide(5, T, "Hoy y mañana", "Hoy: Lakers–Nuggets, Spurs en Brooklyn y cuatro equipos en su segundo juego seguido",
              [Bullets(["0 de 2 el martes, con 1.18 esperados: noche mala, pasa 1 de cada 6 veces.",
                        "Golden State jugó sin Curry ni Green; con esas bajas habríamos dicho 42%.",
                        "NBA desde el 30 de noviembre: 46 de 79, con 48.3 esperados (p = 0.59).",
                        "Error promedio NBA 0.221, mejor que el 0.25 de una moneda."])],
              takeaway="¿Cuánto vale Curry: más que jugar en casa?",
              style="end", method=METHOD, title_size=44),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
