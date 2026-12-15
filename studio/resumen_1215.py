"""xGol — Resumen del lunes 14 dic: 5 probabilidades fijadas ANTES (portadas_1213 y portadas_1214). Cálculo: models/ideas_1215.py.
Fuentes: ESPN y PFT/NBC (NFL), AP vía ABC News y Yahoo, Boston Globe, NBA.com (NBA)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1215")
K = "Resumen · Lunes 14 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 13 y 14 de diciembre, antes de los partidos. NFL: nuestro modelo NFL (diferencia de puntos por partido, "
          "½ por muestra corta, +1.5 de localía, σ 13.5). NBA: nuestro modelo NBA v1 (puntos por partido + nivel de la temporada pasada, localía +2, σ 14.7; "
          "bajas como supuesto). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Suma de aciertos: Poisson-binomial. "
          "Datos: ESPN, NBC Sports, AP, Boston Globe, NBA.com. "
          "Análisis independiente, no afiliado a la NFL, la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Lunes de 4 de 5: el único fallo fue el partido más parejo",
              [Hero("4 de 5", "favoritos de nuestros modelos ganaron. Esperábamos 3.3 (rango de 80%: 2 a 5).", ACC),
               Stats([("0.14", "error de la noche (Brier); moneda = 0.25", ACC),
                      ("8 de 8", "cuando dimos 70% o más, desde el 30 de noviembre", AMBER),
                      ("26 de 45", "aciertos desde el 30 de noviembre; esperábamos 26.6", GHOST)])],
              takeaway="Falló el 54-46: Filadelfia en Orlando. Y no por poco: perdió por 32.",
              style="cover", title_size=56),
        slide(2, T, "NFL y NBA · lunes 14", "Jacksonville y Boston arrasaron; Memphis y Los Ángeles sufrieron",
              [Results([(True, "Jaguars 27 · Steelers 9", "Jacksonville 64%"),
                        (True, "Celtics 134 · Wizards 103", "Boston 75%"),
                        (True, "Lakers 111 · Pelicans 103", "Los Ángeles 74%"),
                        (True, "Grizzlies 135 · Warriors 129", "Memphis 62%"),
                        (False, "Magic 133 · 76ers 101", "Filadelfia 54%")])],
              takeaway="A la derecha, al que le dimos más probabilidad. Los Lakers ganaron sin Dončić; Boston, sin Tatum.",
              title_size=54),
        slide(3, T, "NBA · 76ers en Magic", "Filadelfia tenía el récord más inflado de la liga. Lo pagó",
              [Hero("3 de 100", "veces pierde por 30 o más un equipo al que le dábamos 54%. Pasó: 133-101.", NEG, maxsize=240),
               Stats([("18 vs 13.1", "victorias de Filadelfia vs las que daban sus puntos (P = 0.04, 13 dic)", AMBER),
                      ("4", "derrotas seguidas de Filadelfia", NEG),
                      ("26 y 26", "puntos de Suggs y Black; Orlando sin Franz Wagner", ACC)])],
              takeaway="Lo avisamos el domingo: los puntos de Filadelfia no daban para su récord. Esa brecha suele cerrarse… a veces de golpe.",
              title_size=52),
        slide(4, T, "Lo que probamos", "El rango se cumplió y los favoritos claros no fallaron",
              [Tests([(True, "Entre 2 y 5 aciertos (80% de las veces)", "Fueron 4.", "Poisson-binomial"),
                      (True, "Lakers sin Dončić siguen favoritos (74%)", "Ganaron por 8; esperábamos 9.", "margen esperado +9.4"),
                      (True, "Boston gana sus dos partidos en dos días", "Ganó ambos, por 10 y por 31.", "P(2-0) = 58%, Monte Carlo"),
                      (None, "Memphis 62%: partido abierto", "Ganó por 6: Coward 44, Curry 40.", "P(se decide por 5 o menos) = 25%")])],
              takeaway="Una noche no valida un modelo. Muchas noches, sí. Por eso las contamos todas.",
              title_size=60),
        slide(5, T, "Calibración · 45 probabilidades · 30 nov al 14 dic", "Cuando dimos 60% o más, acertamos 15 de 18",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (20 casos)", "56%", "40%"),
                      ("60% o más (18 casos)", "69%", "83%")], colors=[GHOST, ACC]),
               Stats([("26 de 45", "aciertos; esperábamos 26.6 (80%: 22–31)", AMBER),
                      ("0.213", "error promedio; esperado 0.231, moneda 0.25", ACC)])],
              takeaway="¿Minnesota, sin Edwards desde octubre, es mejor que los Lakers? El miércoles se ven.",
              style="end", method=METHOD, title_size=54),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
