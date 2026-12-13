"""xGol — Resumen del sábado 12 dic: 8 probabilidades fijadas ANTES (portadas_1211, 11 dic): favoritos del sábado NBA.
Cálculo: studio/models/ideas_1213.py. Fuentes: ESPN (recaps AP), ABC News/AP, VAVEL."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1213")
K = "Resumen · Sábado 12 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 11 de diciembre, antes de los partidos, con nuestro modelo NBA v1 (puntos por partido + nivel de la temporada pasada; "
          "localía +2; desviación de 14.7 puntos; bajas conocidas como supuesto en puntos). Error (Brier) = (probabilidad − resultado)²; una moneda da 0.25. "
          "Suma de aciertos y de locales: Poisson-binomial. Datos: ESPN (AP), ABC News (AP), VAVEL. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Sábado NBA: 4 de 8. Los visitantes ganaron 6 de 8 partidos",
              [Hero("4 de 8", "favoritos de nuestro modelo ganaron. Esperábamos 5.0 (rango de 80%: 3 a 7).", AMBER),
               Stats([("0.28", "error de la noche (Brier); moneda = 0.25", NEG),
                      ("7 de 100", "veces ganan 2 o menos locales, con nuestras probabilidades", AMBER),
                      ("17 de 35", "desde el 30 de noviembre; esperábamos 19.9", AMBER)])],
              takeaway="Una noche floja, dentro del rango que habíamos dado. La contamos igual que cuando acertamos.",
              style="cover", title_size=56),
        slide(2, T, "NBA · Sábado 12 · los 8 partidos", "Favoritos visitantes: 3 de 4. Favoritos locales: 1 de 4",
              [Results([(True, "Grizzlies 136 · Bucks 103", "Memphis 80%"),
                        (True, "Hornets 96 · Wizards 90", "Charlotte 52%"),
                        (False, "Magic 118 · 76ers 100", "Filadelfia 67%"),
                        (False, "Warriors 116 · Cavaliers 106", "Cleveland 69%"),
                        (False, "Heat 104 · Knicks 98", "Nueva York 57%"),
                        (True, "Timberwolves 131 · Suns 119", "Minnesota 53%"),
                        (True, "Nuggets 137 · Jazz 123", "Denver 64%"),
                        (False, "Hawks 121 · Trail Blazers 114", "Portland 59%")])],
              takeaway="A la derecha, el equipo al que le dimos más probabilidad. Ganador primero en cada renglón.",
              title_size=54),
        slide(3, T, "Qué pasó en los fallos", "Golden State recuperó a Curry; Atlanta remontó 16",
              [Stats([("24", "puntos de Curry al volver tras 9 partidos fuera", NEG),
                      ("16", "puntos de desventaja remontó Atlanta en Portland", NEG),
                      ("0 de 5", "triples de Maxey en la 3.ª derrota seguida de Filadelfia", AMBER),
                      ("16 de 47", "triples de Miami; aun así ganó", GHOST)])],
              takeaway="Los números de Golden State venían sin Curry. Minnesota ganó sin Anthony Edwards (le dimos 53% contando su baja).",
              title_size=56),
        slide(4, T, "Lo que probamos", "El rango se cumplió; el «8 de 8», no",
              [Tests([(True, "Entre 3 y 7 aciertos (80% de las veces)", "Fueron 4.", "Poisson-binomial"),
                      (False, "Ganan los 8 favoritos (2 de cada 100)", "Fallaron 4.", "probabilidad compuesta"),
                      (True, "Memphis, nuestro favorito más claro (80%)", "Ganó por 33.", "margen esperado +12"),
                      (None, "¿Los visitantes tuvieron una noche rara?", "Ganaron 6 de 8; esperábamos 3.5. Indicio, no prueba.", "P = 0.07")])],
              takeaway="Una probabilidad de 60% falla 4 de cada 10 veces. Por eso medimos muchas noches, no una.",
              title_size=60),
        slide(5, T, "Calibración · 35 probabilidades · 30 nov al 12 dic", "Cuando dimos 60% o más, acertamos 7 de 10",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (18 casos)", "56%", "39%"),
                      ("60% o más (10 casos)", "69%", "70%")], colors=[GHOST, ACC]),
               Stats([("17 de 35", "aciertos; esperábamos 19.9 (80%: 16–24)", AMBER),
                      ("0.237", "error promedio; esperado 0.236, moneda 0.25", ACC)])],
              takeaway="¿Los 76ers cortan la racha el lunes en Orlando, en la revancha?",
              style="end", method=METHOD, title_size=54),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
