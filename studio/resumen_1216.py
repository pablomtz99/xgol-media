"""xGol — Resumen del martes 15 dic: 2 probabilidades fijadas ANTES (portadas_1214: SAS 70% en CLE; portadas_1215: POR 48% → DEN 52%).
Cálculo: models/ideas_1216.py. Fuentes: ESPN/AP y NerdSports (SAS-CLE), AP vía ABC News (DEN-POR)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1216")
K = "Resumen · Martes 15 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 14 y 15 de diciembre, antes de los partidos, con nuestro modelo NBA v1 (puntos por partido + nivel "
          "de la temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. "
          "Suma de aciertos: Poisson-binomial. Datos: ESPN, AP, ABC News, NerdSports, Basketball-Reference. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Martes de 2 de 2: San Antonio sobrevivió en Cleveland y Denver cumplió",
              [Hero("2 de 2", "favoritos de nuestro modelo ganaron. Esperábamos 1.2; las dos juntas pasaban 36 de cada 100 veces.", ACC),
               Stats([("0.16", "error de la noche (Brier); moneda = 0.25", ACC),
                      ("9 de 9", "cuando dimos 70% o más, desde el 30 de noviembre", AMBER),
                      ("28 de 47", "aciertos desde el 30 de noviembre; esperábamos 27.8", GHOST)])],
              takeaway="Noche corta (solo 2 partidos en la NBA), pero con final de infarto en Cleveland.",
              style="cover", title_size=54),
        slide(2, T, "NBA · martes 15", "El favorito claro sufrió; el partido parejo se abrió temprano",
              [Results([(True, "Spurs 117 · Cavaliers 113", "San Antonio 70%"),
                        (True, "Nuggets 120 · Blazers 111", "Denver 52%")]),
               Stats([("+4", "margen de San Antonio, en Cleveland", ACC),
                      ("24", "puntos que llegó a ganar Denver en el 3.er cuarto", AMBER),
                      ("4", "derrotas seguidas de Portland", NEG)]),
               Chips(["Jokić: 30 puntos; expulsado a 2:45 del final tras un roce con Morant",
                      "Castle: 23 puntos y 14 asistencias para San Antonio",
                      "Por Portland: Avdija 25 y Morant 21"])],
              takeaway="A la derecha, al que le dimos más probabilidad. Los dos favoritos cumplieron.",
              title_size=54),
        slide(3, T, "NBA · Spurs en Cavaliers", "Cleveland ganaba por 4 a 3:28 del final. San Antonio cerró 10-2",
              [Hero("39 + 12", "puntos y rebotes de Wembanyama; 19 de sus puntos, en el último cuarto.", ACC, maxsize=240),
               Stats([("22-5", "San Antonio, mejor récord de la NBA; 5 triunfos seguidos", ACC),
                      ("8 de 9", "derrotas de Cleveland en sus últimos 9", NEG),
                      ("6", "cambios de líder solo en el último cuarto", AMBER)])],
              takeaway="Cleveland ganó 52 juegos el año pasado. Con ese nivel, perder 8 de 9 pasa 3 de cada 1,000 veces. ¿Ya es otro equipo?",
              title_size=52),
        slide(4, T, "Lo que probamos", "Los favoritos claros siguen sin fallar",
              [Tests([(True, "El n.º 1 gana en casa de Cleveland (70%)", "Ganó, pero por 4 y remontando.", "Brier 0.09"),
                      (True, "Denver 52%: casi moneda al aire", "Ganó por 9; Portland suma 4 derrotas seguidas.", "Brier 0.23"),
                      (True, "Cuando damos 70% o más, gana el favorito", "9 de 9; esperábamos 6.7.", "P(9 de 9) = 7%"),
                      (None, "¿Somos demasiado prudentes arriba?", "Indicio, no prueba: solo 9 casos.", "n = 9")])],
              takeaway="Una noche no valida un modelo. Muchas noches, sí. Por eso las contamos todas.",
              title_size=60),
        slide(5, T, "Calibración · 47 probabilidades · 30 nov al 15 dic", "Cuando dimos 60% o más, acertamos 16 de 19",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (21 casos)", "56%", "43%"),
                      ("De 60 a 69% (10 casos)", "64%", "70%"),
                      ("70% o más (9 casos)", "75%", "100%")], colors=[GHOST, ACC]),
               Stats([("28 de 47", "aciertos; esperábamos 27.8", AMBER),
                      ("0.210", "error promedio; moneda = 0.25", ACC)])],
              takeaway="Los de 50-59% son los más difíciles: 9 de 21. ¿Hoy, con 13 partidos, cuántos favoritos ganan?",
              style="end", method=METHOD, title_size=54),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
