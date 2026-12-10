"""xGol — Resumen del martes 8 dic: 1 probabilidad fijada ANTES (portadas_1207 idea 1, 7 dic): Barcelona 58% / empate 18% / City 24%.
El miércoles 9 no hubo ninguna probabilidad fijada. Cálculo: studio/models/resumen_1210.py y ucl_top8_1210.py (J6 completa, calculada después con datos hasta la J5)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1210")
K = "Resumen · Champions · Martes 8 de diciembre"
METHOD = ("Método: probabilidad fijada el 7 de diciembre con el modelo xGol Champions v0.1 (goles Poisson por equipo, ajustados por rival y localía; 90 partidos). "
          "Goles esperados (xG) = cuántos goles suelen dar esos tiros. Error (Brier) = (probabilidad − resultado)²; una moneda da 0.25. Suma de aciertos: Poisson-binomial. "
          "Los 18 partidos de la jornada se calcularon después, con datos hasta la jornada 5; solo el Barcelona–City se fijó antes. "
          "Resultados y estadísticas: ESPN, Football Hours, UEFA.com. "
          "Análisis independiente, no afiliado a la UEFA ni a los clubes. No es recomendación de apuesta.")


def R():
    T = 5
    return [
        slide(1, T, K, "Le dimos 58% al Barcelona. Ganó 2-1 al Manchester City",
              [Results([(True, "Barcelona 2 · Man City 1", "Barcelona 58%")]),
               Stats([("1 de 1", "acierto el martes; esperábamos 0.58", ACC),
                      ("0.18", "error de la noche (Brier); moneda = 0.25", ACC),
                      ("11 de 23", "desde el 30 de noviembre; esperábamos 12.8", AMBER)])],
              takeaway="Acertamos el partido, pero la jornada completa nos dejó una lección: está en la lámina 3.",
              style="cover", title_size=58),
        slide(2, T, "Champions · Jornada 6 · Cómo se dio", "El Barça tiró el doble, pero el City puso los mismos balones a puerta",
              [Table(("Barcelona", "City"),
                     [("Goles esperados (xG)", "1.34", "0.82"),
                      ("Tiros", "16", "8"),
                      ("Tiros a puerta", "6", "6"),
                      ("Posesión", "58%", "42%"),
                      ("Tiros de esquina", "5", "4")], colors=[ACC, GHOST]),
               Stats([("49%", "de las veces gana el Barça con esas ocasiones", ACC),
                      ("28%", "acaba en empate", AMBER),
                      ("23%", "gana el City", GHOST)])],
              takeaway="Fermín 34', Haaland 73', Raphinha 78'. Ganó el que generó más, sin que le sobrara.",
              title_size=46),
        slide(3, T, "Lo que probamos", "Un acierto no es una buena jornada",
              [Tests([(True, "2-1 era el marcador más probable del modelo",
                       "Salía 8 de cada 100 veces: más que cualquier otro.",
                       "Poisson · goles esperados 2.60–1.68 · P(2-1) = 0.079"),
                      (False, "Iba a ser un partido de muchas ocasiones",
                       "Esperábamos 4.3 goles. Hubo 3, y las ocasiones valían 2.2.",
                       "P(3 goles o menos) = 0.38 · xG total 2.16"),
                      (False, "El modelo entendió toda la jornada",
                       "De los 18 favoritos ganaron 5; tocaban 9 o 10. Slavia ganó en Múnich: le dábamos 7%.",
                       "calculado después, datos a J5 · P(≤5) = 0.02 · Brier 0.79 vs 0.67")])],
              takeaway="Hubo 7 empates. Que ganen 5 favoritos o menos pasa 2 de cada 100 veces. Ya reajustamos el modelo con estos resultados.",
              title_size=54),
        slide(4, T, "Calibración · 23 probabilidades · 30 nov al 8 dic", "Cuando dimos 60% o más, acertamos 4 de 5",
              [HBars([("Menos de 50%", 33, GHOST), ("De 50 a 59%", 42, AMBER), ("60% o más", 80, ACC)], 100, "{}%", 300),
               Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (6 casos)", "43%", "33%"),
                      ("De 50 a 59% (12 casos)", "56%", "42%"),
                      ("60% o más (5 casos)", "69%", "80%")], colors=[GHOST, ACC])],
              takeaway="11 de 23 con 12.8 esperados: pasa 29 de cada 100 veces. Error 0.22, contra 0.24 esperado.",
              title_size=54),
        slide(5, T, "Lo que aprendimos", "El martes, en 4 puntos",
              [Bullets(["Barcelona (58%) ganó 2-1: 1 de 1.",
                        "Generó más (1.34 a 0.82), con menos margen del que esperábamos.",
                        "En la jornada entera ganaron 5 de 18 favoritos: nuestro modelo se quedó corto con las sorpresas.",
                        "Son 23 probabilidades: pocas para sentenciar, suficientes para vigilar."])],
              takeaway="¿Qué resultado de la jornada te sorprendió más?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
