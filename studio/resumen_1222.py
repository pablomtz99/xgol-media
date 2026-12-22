"""xGol — Resumen del lunes 21 dic: 3 probabilidades fijadas ANTES (portadas_1220: NE@KC, KC 77%; portadas_1221: PHI@CHA, CHA 52%;
Chelsea–Aston Villa, CHE 44 / E 21 / AVL 36, 3+ goles 76%; total NE@KC 40). OJO: esas previas se propusieron pero no se publicaron en Instagram.
Cálculo: models/ideas_1222.py. Resultados: nflverse + patriots.com (NFL), NBA.com (NBA), avfc.co.uk + Archysport (Premier)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1222")
K = "Resumen · Lunes 21 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 20 y 21 de diciembre, antes de los partidos. NFL: nuestro modelo NFL (rendimiento neto por jugada, ½ por muestra "
          "corta, +1.5 de localía, σ 13.5; quarterback suplente como ajuste). NBA: nuestro modelo NBA v1 (σ 14.7; bajas como supuesto). Futbol: modelo xGol "
          "Europa (goles Poisson). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Suma de aciertos: Poisson-binomial. Calibración: χ² por tramos. "
          "Datos: nflverse, patriots.com, NBA.com, avfc.co.uk, Archysport. Análisis independiente, no afiliado a la NFL, la NBA, la Premier League ni a los "
          "equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "1 de 3: noche mala. Así se ve cuando fallamos, con los mismos números",
              [Hero("1 de 3", "favoritos ganaron. Esperábamos 1.73 en promedio.", NEG),
               Stats([("0.339", "error de la noche (Brier); una moneda da 0.25", NEG),
                      ("38%", "de las noches así traen 1 acierto o ninguno", AMBER),
                      ("1 de 4", "veces gana un equipo al que le damos 23%: hoy fue Patriots", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=52),
        slide(2, T, "NFL · NBA · Premier League · lunes 21", "Dos favoritos cayeron; Charlotte salvó la noche",
              [Results([(False, "Patriots 23 · Chiefs 20", "Kansas City 77%"),
                        (True, "76ers 96 · Hornets 107", "Charlotte 52%"),
                        (False, "Chelsea 0 · Aston Villa 2", "Chelsea 44%")]),
               Stats([("1:22", "reloj en el TD de DeVito a Henry que ganó en Kansas City", AMBER),
                      ("2", "goles de Alysson; Villa jugó 30 minutos con 10", ACC),
                      ("43 vs 40", "puntos en Patriots–Chiefs vs lo que esperábamos (rango 23–57)", ACC)])],
              takeaway="También fallamos los goles: dijimos 76% de ver 3 o más en Chelsea–Villa; hubo 2.",
              title_size=52),
        slide(3, T, "Lo que probamos", "¿Se rompió el modelo? 1 acierto o menos pasaba 38 de cada 100 noches",
              [HBars([("0 aciertos", 6, GHOST), ("1 acierto", 32, NEG), ("2 aciertos", 44, GHOST), ("3 aciertos", 18, GHOST)], 50, "{}%", 270),
               Tests([(False, "«Una mala noche prueba que el modelo falla»", "Con 1.73 esperados, 1 de 3 es el segundo resultado más común. Lo que importa es el acumulado.", "P(≤1) = 38%"),
                      (True, "El rango de puntos de Patriots–Chiefs funcionó", "Esperábamos 40 con quarterback suplente; fueron 43, cerca del centro del rango.", "z = 0.23"),
                      ])],
              title_size=52),
        slide(4, T, "Calibración NBA · 77 probabilidades · 30 nov al 21 dic", "Dijimos 47.1 aciertos; van 46. Sin desvío",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (36 casos)", "55%", "50%"),
                      ("De 60 a 69% (15 casos)", "65%", "60%"),
                      ("70% o más (19 casos)", "76%", "84%")], colors=[GHOST, ACC]),
               Stats([("0.217", "error promedio; moneda = 0.25", ACC),
                      ("0.88", "valor p de la prueba de calibración por tramos: sin desvío", GHOST)])],
              takeaway="Charlotte (52%) fue otro casi volado: ese tramo va 18 de 36. Ahí está el trabajo pendiente.",
              title_size=56),
        slide(5, T, "Hoy y mañana", "Hoy: Mavericks–Warriors. Mañana: Spurs, Lakers–Nuggets y la NFL de Nochebuena",
              [Bullets(["1 de 3 el lunes, con 1.73 esperados: noche mala, dentro de lo normal.",
                        "Patriots ganó en Kansas City con DeVito: el 23% también pasa, 1 de cada 4 veces.",
                        "NBA desde el 30 de noviembre: 46 de 77, con 47.1 esperados (p = 0.80).",
                        "Error promedio NBA 0.217, mejor que el 0.25 de una moneda."])],
              takeaway="¿Patriots con DeVito es de verdad, o fue la noche de las sorpresas?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
