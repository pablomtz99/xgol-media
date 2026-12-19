"""xGol — Resumen del viernes 18 dic: 12 probabilidades NBA fijadas ANTES (portadas_1218, idea «noche de 12»; cálculo en models/ideas_1218.py).
Cálculo del resumen: models/resumen_1219_calc.py. Resultados: Reuters vía WJOX (joxfm.com, 19 dic) y Respect My Region (19 dic): coinciden los 12."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1219")
K = "Resumen · Viernes 18 de diciembre"
T = 6
METHOD = ("Método: probabilidades fijadas el 18 de diciembre, antes de los partidos, con nuestro modelo NBA v1 (puntos por partido + nivel "
          "de la temporada pasada, localía +2, σ 14.7; bajas como supuesto en puntos). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. "
          "Suma de aciertos: Poisson-binomial. Calibración: χ² por tramos. Datos: Reuters (vía WJOX), Respect My Region. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "6 de 12: una noche de las difíciles. Pasa 1 de cada 5 veces",
              [Hero("6 de 12", "favoritos de nuestro modelo ganaron. Esperábamos 7.8; 6 o menos pasa 21 de cada 100 noches.", NEG),
               Stats([("0.272", "error de la noche (Brier); moneda = 0.25", NEG),
                      ("4", "visitantes no favoritos ganaron: Orlando, Chicago, Lakers, Sacramento", AMBER),
                      ("44 de 74", "aciertos desde el 30 de noviembre; esperábamos 45.3", GHOST)])],
              takeaway="Lo publicamos igual que las noches buenas: el número se fija antes y se revisa después.",
              style="cover", title_size=54),
        slide(2, T, "NBA · viernes 18 · aciertos", "Los 6 aciertos: Boston, Miami y Phoenix, sin sustos",
              [Results([(True, "Celtics 144 · Jazz 129", "Boston 85%"),
                        (True, "Heat 117 · Clippers 106", "Miami 71%"),
                        (True, "Bucks 113 · Suns 119", "Phoenix 69%"),
                        (True, "Grizzlies 104 · Rockets 131", "Houston 59%"),
                        (True, "Pistons 118 · Cavaliers 109", "Detroit 57%"),
                        (True, "Raptors 115 · Warriors 112", "Toronto 54%")]),
               Stats([("28", "triples de Boston, su máximo del año (35 de Tatum)", ACC),
                      ("+27", "Houston en Memphis, la paliza de la noche", ACC)])],
              takeaway="Local primero. Detroit ganó aunque Duren se bajó a último minuto.",
              title_size=52),
        slide(3, T, "NBA · viernes 18 · fallos", "Los 6 fallos: tres favoritos de 70% o más",
              [Results([(False, "Spurs 107 · Bulls 111", "San Antonio 80%"),
                        (False, "Wizards 108 · Knicks 105", "Nueva York 72%"),
                        (False, "Pelicans 112 · Kings 123", "Nueva Orleans 71%"),
                        (False, "Hornets 121 · Thunder 109", "Oklahoma City 56%"),
                        (False, "Timberwolves 116 · Lakers 131", "Minnesota 52%"),
                        (False, "Nets 97 · Magic 101", "Brooklyn 51%")])],
              takeaway="45 de Suggs (su récord), 42 de Dončić y los últimos 10 de Chicago, todos de Powell.",
              title_size=54),
        slide(4, T, "Lo que probamos", "La noche cayó en la cola baja, no fuera del rango",
              [HBars([("6 o menos", 21, NEG), ("7 u 8 aciertos", 45, GHOST), ("9 aciertos", 20, GHOST), ("10 o más", 14, GHOST)], 50, "{}%", 300),
               Tests([(False, "Lo más probable eran 7 u 8 aciertos (45%)", "Salieron 6: dentro del rango de 80% (6 a 10), en el borde.", "esperados 7.8"),
                      (None, "70% o más: anoche 2 de 5", "Se cortó el 13 de 13. Desde el 30 nov: 15 de 18, esperábamos 13.8.", "dijimos 77% · pasó 83%"),
                      (True, "¿El modelo se desvió en total?", "No: 44 de 74 contra 45.3 esperados.", "z = −0.3 · p = 0.75")])],
              title_size=54),
        slide(5, T, "Calibración NBA · 74 probabilidades · 30 nov al 18 dic", "Dijimos 45.3 aciertos; van 44",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (34 casos)", "56%", "50%"),
                      ("De 60 a 69% (15 casos)", "65%", "60%"),
                      ("70% o más (18 casos)", "77%", "83%")], colors=[GHOST, ACC]),
               Stats([("0.219", "error promedio; moneda = 0.25", ACC),
                      ("p = 0.91", "prueba de calibración por tramos: sin desvío", GHOST)])],
              takeaway="Una mala noche mueve poco 74 probabilidades: cada tramo sigue a pocos puntos de lo dicho.",
              title_size=58),
        slide(6, T, "Hoy y mañana", "Hoy: Bears–Bills, dos 11-2. Domingo: Arsenal–Man United y Lions–Vikings",
              [Bullets(["Esperábamos 7.8 aciertos y fueron 6: noche baja, dentro del rango.",
                        "Cuatro visitantes no favoritos ganaron; los locales favoritos fueron 4 de 8.",
                        "70% o más: 15 de 18 desde el 30 de noviembre (esperábamos 13.8).",
                        "Total: 44 de 74, con 45.3 esperados. Calibración sin desvío (p = 0.91)."])],
              takeaway="¿Fue mala suerte o el modelo debe darle más peso a las bajas?",
              style="end", method=METHOD, title_size=50),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
