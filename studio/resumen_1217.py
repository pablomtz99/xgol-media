"""xGol — Resumen del miércoles 16 dic: 13 probabilidades fijadas ANTES (portadas_1216, idea «noche de 13 partidos»; cálculo en models/ideas_1216.py).
Cálculo del resumen: models/ideas_1217.py. Resultados: Basketball-Reference (boxscores 16 dic); 8 tapones de Wembanyama: NBA.com."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1217")
K = "Resumen · Miércoles 16 de diciembre"
T = 6
METHOD = ("Método: probabilidades fijadas el 16 de diciembre, antes de los partidos, con nuestro modelo NBA v1 (puntos por partido + nivel "
          "de la temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. "
          "Suma de aciertos: Poisson-binomial. Datos: Basketball-Reference, NBA.com. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "13 partidos, 9 aciertos: justo el resultado más probable",
              [Hero("9 de 13", "favoritos de nuestro modelo ganaron. Esperábamos 8.4; el 9 era el resultado más probable (23 de cada 100).", ACC),
               Stats([("0.19", "error de la noche (Brier); moneda = 0.25", ACC),
                      ("12 de 12", "cuando dimos 70% o más, desde el 30 de noviembre", AMBER),
                      ("37 de 60", "aciertos desde el 30 de noviembre; esperábamos 36.2", GHOST)])],
              takeaway="Ayer dijimos «entre 6 y 10, lo más probable 9». Salió 9.",
              style="cover", title_size=56),
        slide(2, T, "NBA · miércoles 16 · aciertos", "Los 3 favoritos claros ganaron; de los parejos, 5 de 7",
              [Results([(True, "Thunder 113 · Kings 102", "Oklahoma City 86%"),
                        (True, "Celtics 119 · Wizards 114", "Boston 86%"),
                        (True, "Rockets 122 · Bucks 111", "Houston 84%"),
                        (True, "Pelicans 113 · Knicks 114", "Nueva York 68%"),
                        (True, "Raptors 93 · Spurs 106", "San Antonio 60%"),
                        (True, "Bulls 131 · Jazz 96", "Chicago 58%"),
                        (True, "Grizzlies 113 · Heat 106", "Memphis 57%"),
                        (True, "Hornets 109 · Clippers 86", "Charlotte 55%"),
                        (True, "Nets 118 · Mavericks 124", "Dallas 54%")])],
              takeaway="Local primero. San Antonio ganó en su 2.ª noche seguida: Wembanyama, 26 puntos, 16 rebotes y 8 tapones.",
              title_size=54),
        slide(3, T, "NBA · miércoles 16 · fallos", "Los 4 fallos: dos estrellas visitantes y dos palizas",
              [Results([(False, "Timberwolves 118 · Lakers 121", "Minnesota 66%"),
                        (False, "Pistons 108 · Suns 120", "Detroit 60%"),
                        (False, "Pacers 129 · Warriors 106", "Golden State 55%"),
                        (False, "Magic 112 · Cavaliers 130", "Orlando 51%")]),
               Stats([("42", "puntos de Dončić en Minnesota", NEG),
                      ("40", "puntos de Booker en Detroit", NEG),
                      ("+18", "Cleveland en Orlando, el más parejo de la noche", AMBER)])],
              takeaway="Lakers y Timberwolves se vuelven a ver el viernes, en el mismo lugar. ¿Revancha?",
              title_size=54),
        slide(4, T, "Lo que probamos", "La noche cayó justo donde la poníamos",
              [HBars([("≤ 7 aciertos", 29, GHOST), ("8 o 9 aciertos", 45, ACC), ("10 aciertos", 16, GHOST), ("11 o más", 10, GHOST)], 50, "{}%", 300),
               Tests([(True, "Lo más probable eran 8 o 9 aciertos (45%)", "Salieron 9.", "esperados 8.4 · 80%: 6–10"),
                      (True, "Los favoritos de 70% o más ganan", "3 de 3 anoche; 12 de 12 desde el 30 nov.", "esperábamos 9.3"),
                      (None, "¿Somos prudentes arriba de 70%?", "Indicio: 12 de 12 pasa 4 de cada 100 veces si 77% fuera lo correcto.", "n = 12")])],
              title_size=58),
        slide(5, T, "Calibración · 60 probabilidades · 30 nov al 16 dic", "Dijimos 36.2 aciertos; van 37",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (28 casos)", "56%", "50%"),
                      ("De 60 a 69% (13 casos)", "64%", "62%"),
                      ("70% o más (12 casos)", "77%", "100%")], colors=[GHOST, ACC]),
               Stats([("0.206", "error promedio; moneda = 0.25", ACC),
                      ("p = 0.82", "aciertos vs esperados: sin desvío", GHOST)])],
              takeaway="Los de 50-59% van 14 de 28: son casi volados, y así se comportan.",
              title_size=58),
        slide(6, T, "Hoy y mañana", "Hoy: 3 partidos de NBA y 49ers–Chargers en la NFL. El viernes, 12 más",
              [Bullets(["Esperábamos 8.4 aciertos y fueron 9: dentro del rango, cerca del centro.",
                        "70% o más: 12 de 12. Entre 50 y 59%: 14 de 28, casi volados.",
                        "Total desde el 30 de noviembre: 37 de 60, con 36.2 esperados.",
                        "El viernes, Lakers y Timberwolves otra vez en Minnesota."])],
              takeaway="¿Cuántos de los 12 favoritos del viernes crees que ganan?",
              style="end", method=METHOD, title_size=52),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
