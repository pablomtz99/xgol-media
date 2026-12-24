"""xGol — Resumen del miércoles 23 dic: 7 probabilidades fijadas ANTES (portadas_1222: DEN@LAL, LAL 63%; SAS@BKN, SAS 72%;
portadas_1223: DET@ATL, ATL 58%; OKC@NOP, OKC 52%; DAL@SAC, DAL 51%; GSW@LAC, LAC 73%; MIN@MIL, MIN 75%).
OJO: esas previas se propusieron pero no se publicaron en Instagram. Cálculo: models/ideas_1224.py.
Resultados: ESPN recaps/box (401910172, 401910182, 401910185, 401910186, 401910181, 401910184, 401910176), NerdSports (Murray 39; Flagg 39 y 15 asist.;
Wembanyama 25 y 16 reb.), KMJ/AP (Gobert 23 y 18 reb.). Curry 32 y 10 reb. y Green jugaron (box ESPN 401910186)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1224")
K = "Resumen · Miércoles 23 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 22 y 23 de diciembre, antes de los partidos. Nuestro modelo NBA v1: puntos por partido + nivel de la "
          "temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos; −2.1 por segunda noche seguida. Error (Brier) = (probabilidad − resultado)²; "
          "moneda = 0.25. Suma de aciertos: Poisson-binomial. Calibración: χ² por tramos. Datos: ESPN, NBA.com, NerdSports, AP. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "6 de 7 el miércoles. El único fallo: Lakers contra Denver",
              [Hero("6 de 7", "aciertos. Esperábamos 4.4 en promedio.", ACC),
               Stats([("0.18", "error de la noche (Brier); una moneda da 0.25", ACC),
                      ("1 de 5", "noches así traen 6 o más aciertos", AMBER),
                      ("52 de 86", "NBA desde el 30 de noviembre (52.7 esperados)", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=56),
        slide(2, T, "NBA · miércoles 23 de diciembre", "Seis favoritos cumplieron; Denver ganó por 22 en Los Ángeles",
              [Results([(True, "Hawks 129 · Pistons 102", "Atlanta 58%"),
                        (True, "Thunder 108 · Pelicans 98", "Oklahoma City 52%"),
                        (True, "Mavericks 117 · Kings 111", "Dallas 51%"),
                        (True, "Clippers 114 · Warriors 109", "Clippers 73%"),
                        (True, "Timberwolves 104 · Bucks 96", "Minnesota 75%"),
                        (True, "Spurs 94 · Nets 90", "San Antonio 72%"),
                        (False, "Nuggets 132 · Lakers 110", "Lakers 63%")]),
               Stats([("39", "de Murray (8 de 12 de tres)", NEG),
                      ("39 y 15", "Flagg: puntos y asistencias", ACC),
                      ("32", "de Curry; no alcanzó", GHOST)])],
              takeaway="Dončić salió en el tercer cuarto con un golpe en el muslo; su Navidad está en duda.",
              title_size=52),
        slide(3, T, "Lo que probamos", "6 de 7, con tres casi volados (51–58%): pasa 1 de cada 5 noches",
              [HBars([("3 o menos", 22, GHOST), ("4 aciertos", 28, GHOST), ("5 aciertos", 29, GHOST), ("6 aciertos", 16, ACC), ("7 aciertos", 4, GHOST)], 40, "{}%", 200),
               Tests([(True, "El cansancio de la segunda noche pesó poco", "Cuatro equipos jugaban la segunda noche seguida: ganaron 2; esperábamos 1.71.", "P(2) = 37%"),
                      (False, "Clippers: acierto con un supuesto equivocado", "Supusimos que Curry y Green no jugarían. Jugaron: con ellos, el modelo daba 58%, no 73%.", "−15 pts de prob.")])],
              title_size=50),
        slide(4, T, "Calibración NBA · 86 probabilidades · 30 nov al 23 dic", "Dijimos 52.7 aciertos; van 52. Calibrado",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (41 casos)", "55%", "51%"),
                      ("De 60 a 69% (16 casos)", "65%", "56%"),
                      ("70% o más (22 casos)", "76%", "86%")], colors=[GHOST, ACC]),
               Stats([("0.217", "error promedio; moneda = 0.25", ACC),
                      ("0.72", "valor p de la prueba de calibración por tramos: sin desvío", GHOST)])],
              takeaway="Cuando decimos 70% o más, pasa 19 de 22 veces.",
              title_size=56),
        slide(5, T, "Navidad", "Mañana: cinco partidos de NBA y tres de NFL. Spurs–Knicks abre a las 11:00",
              [Bullets(["6 de 7 el miércoles, con 4.4 esperados: pasa 1 de cada 5 noches.",
                        "El fallo: Denver 132-110 en Los Ángeles, con 39 de Murray.",
                        "NBA desde el 30 de noviembre: 52 de 86, con 52.7 esperados (p = 0.87).",
                        "Error promedio NBA 0.217, mejor que el 0.25 de una moneda."])],
              takeaway="¿Quién fue el mejor del miércoles: Flagg o Murray?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
