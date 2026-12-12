"""xGol — Resumen del viernes 11 dic: 1 probabilidad fijada ANTES (portadas_1211): Spurs 55.5% en la final de la Copa NBA.
Cálculo: studio/models/ideas_1212.py. Fuentes: TPR (Reuters/Field Level Media), Hoops Rumors, Nacionale."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1212")
K = "Resumen · Viernes 11 de diciembre"
T = 5
METHOD = ("Método: probabilidad fijada el 11 de diciembre, antes del partido, con nuestro modelo NBA v1 (puntos por partido + nivel de la temporada pasada; "
          "cancha neutral; desviación de 14.7 puntos). Error (Brier) = (probabilidad − resultado)²; una moneda da 0.25. Suma de aciertos: Poisson-binomial. "
          "La final de la Copa NBA no cuenta en el récord de temporada regular. Datos: TPR (Reuters/Field Level Media), Hoops Rumors, Nacionale. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "0 de 1: Boston es campeón de la Copa NBA. Le dábamos 44%",
              [Results([(False, "Celtics 94 · Spurs 84", "Spurs 56%")]),
               Stats([("0.31", "error de la noche (Brier); moneda = 0.25", NEG),
                      ("1 de 5", "veces Boston ganaba por 10 o más, según el modelo", AMBER),
                      ("13 de 27", "desde el 30 de noviembre; esperábamos 14.9", AMBER)])],
              takeaway="Una final casi de moneda que cayó del lado de Boston. Lo contamos igual que cuando acertamos.",
              style="cover", title_size=56),
        slide(2, T, "NBA · Final de la Copa NBA · Indianápolis", "Boston tiró peor… pero tiró 19 veces más",
              [Table(("Celtics", "Spurs"),
                     [("Tiros de campo", "34 de 98", "32 de 79"),
                      ("Porcentaje de tiro", "34.7%", "40.5%"),
                      ("Triples", "15 de 47", "11 de 36"),
                      ("Medio tiempo", "53", "40"),
                      ("Parcial tras el 76-72", "11", "1")], colors=[ACC, GHOST]),
               Stats([("14 · 18 · 7", "puntos, rebotes y asistencias de Tatum (5 de 21 en tiro); MVP de la Copa", ACC),
                      ("30 y 14", "puntos y rebotes de Wembanyama", GHOST)])],
              takeaway="Más intentos que el rival compensaron peor puntería. Paul George anotó 22 y Derrick White 19.",
              title_size=56),
        slide(3, T, "Qué no vio el modelo", "San Antonio perdió a De'Aaron Fox en el tercer cuarto",
              [Stats([("+2.0", "margen esperado para San Antonio antes del partido", AMBER),
                      ("−10", "margen real", NEG),
                      ("21%", "de las simulaciones daban a Boston por 10 o más", GHOST),
                      ("16", "puntos llegó a perder San Antonio en el tercer cuarto", NEG)])],
              takeaway="Fox salió por una lesión en el isquiotibial derecho y no volvió; Wembanyama jugó con una contusión en la rodilla. El modelo no ve lesiones dentro del partido.",
              title_size=58),
        slide(4, T, "Lo que probamos", "Dos no salieron, una sí",
              [Tests([(False, "San Antonio gana (55.5%)", "Perdió por 10. Era casi una moneda: 56 contra 44.", "error 0.31"),
                      (False, "Final cerrada, 5 puntos o menos (26%)", "Terminó 94-84: Boston se despegó con un 11-1 al final.", "Monte Carlo, 200,000 finales"),
                      (True, "Los dos mejores equipos por puntos, en una final pareja", "Hasta 76-72 con 6 minutos por jugar.", "calidad #1 y #2 del modelo")])],
              takeaway="Un fallo de 56% pesa poco: así se ven 4 de cada 10 noches de una probabilidad así.",
              title_size=60),
        slide(5, T, "Calibración · 27 probabilidades · 30 nov al 11 dic", "Cuando dimos 60% o más, acertamos 5 de 6",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (14 casos)", "56%", "36%"),
                      ("60% o más (6 casos)", "68%", "83%")], colors=[GHOST, ACC]),
               Stats([("13 de 27", "aciertos; esperábamos 14.9 (80%: 12–18)", AMBER),
                      ("0.23", "error promedio; esperado 0.24, moneda 0.25", ACC)])],
              takeaway="¿Boston aguanta la resaca de campeón el domingo en Brooklyn?",
              style="end", method=METHOD, title_size=54),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
