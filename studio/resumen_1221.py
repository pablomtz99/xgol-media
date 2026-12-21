"""xGol — Resumen del domingo 20 dic: 7 probabilidades fijadas ANTES (portadas_1218: ARS–MUN, DET@MIN; portadas_1219: DAL@LAR, MIA@GB;
portadas_1220: DEN@LV, DET@BOS, Deportivo–Real Madrid). OJO: esas previas se propusieron pero no se publicaron en Instagram.
Cálculo: models/ideas_1221.py. Resultados: nflverse/ESPN (NFL), Canadian Press/AP (NBA), Infobae y ESPN (futbol)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1221")
K = "Resumen · Domingo 20 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas del 18 al 20 de diciembre, antes de los partidos. NFL: nuestro modelo NFL (rendimiento neto por jugada, ½ por muestra "
          "corta, +1.5 de localía, σ 13.5). NBA: nuestro modelo NBA v1 (σ 14.7; bajas como supuesto). Futbol: modelo xGol Europa (goles Poisson). "
          "Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Suma de aciertos: Poisson-binomial. Calibración: χ² por tramos. "
          "Datos: nflverse, ESPN, AP, Infobae. Análisis independiente, no afiliado a la NFL, la NBA, LaLiga, la Premier League ni a los equipos. "
          "No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "7 de 7: ganaron todos nuestros favoritos. También hubo suerte, y la medimos",
              [Hero("7 de 7", "favoritos ganaron. Esperábamos entre 4 y 5 (4.55 en promedio).", ACC),
               Stats([("1 en 21", "probabilidad de acertar los 7 antes de jugar (4.7%)", AMBER),
                      ("0.128", "error del día (Brier); una moneda da 0.25", ACC),
                      ("5 de 7", "se decidieron por una anotación, una canasta o un gol", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=52),
        slide(2, T, "NFL · NBA · Futbol · domingo 20", "Siete aciertos, y cinco se definieron por muy poco",
              [Results([(True, "Raiders 30 · Broncos 31", "Denver 58%"),
                        (True, "Vikings 24 · Lions 27", "Detroit 51%"),
                        (True, "Rams 30 · Cowboys 23", "Rams 65%"),
                        (True, "Packers 28 · Dolphins 7", "Green Bay 72%"),
                        (True, "Celtics 118 · Pistons 115", "Boston 73%"),
                        (True, "Arsenal 3 · Man United 2", "Arsenal 71%"),
                        (True, "Deportivo 0 · Real Madrid 3", "Madrid 65%")]),
               Stats([("0:45", "faltaba en el touchdown de Denver", AMBER),
                      ("14 de 16", "puntos finales de Boston, de Tatum", ACC),
                      ("2", "goles de Mbappé en Riazor", ACC)])],
              takeaway="Detroit era un volado (51%): cuenta, pero no presume nada.",
              title_size=52),
        slide(3, T, "Lo que probamos", "¿Mérito o suerte? Un día perfecto salía 1 de cada 21 veces",
              [HBars([("3 o menos", 20, GHOST), ("4 aciertos", 27, GHOST), ("5 aciertos", 30, GHOST), ("6 aciertos", 18, GHOST), ("7 aciertos", 5, ACC)], 36, "{}%", 270),
               Tests([(False, "«El modelo ya no falla»", "20 de cada 21 días así traen al menos un error. Sin el volado de Detroit, 6 de 6 pasaba 9 de cada 100.", "P(7 de 7) = 4.7%"),
                      (True, "Denver gana los cerrados: ya van 8-0", "A pura moneda, 1 en 256. En 454 casos, ese récord no predice el siguiente.", "2010–2025: r = 0.05, p = 0.29"),
                      ])],
              title_size=52),
        slide(4, T, "Calibración NBA · 76 probabilidades · 30 nov al 20 dic", "Dijimos 46.6 aciertos; van 45. Sin desvío",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (35 casos)", "55%", "49%"),
                      ("De 60 a 69% (15 casos)", "65%", "60%"),
                      ("70% o más (19 casos)", "76%", "84%")], colors=[GHOST, ACC]),
               Stats([("0.217", "error promedio; moneda = 0.25", ACC),
                      ("0.83", "valor p de la prueba de calibración por tramos: sin desvío", GHOST)])],
              takeaway="Cuando decimos 70% o más, van 16 de 19. Los casi volados siguen siendo el tramo flojo.",
              title_size=56),
        slide(5, T, "Hoy y mañana", "Hoy: Patriots–Chiefs, 76ers–Hornets y Chelsea–Aston Villa. Mañana: Pistons–Thunder",
              [Bullets(["7 de 7 el domingo, con 4.55 esperados: buen día y algo de suerte.",
                        "Denver ganó por 1 y Boston por 3: favoritos sí, cómodos no.",
                        "NBA desde el 30 de noviembre: 45 de 76, con 46.6 esperados (p = 0.71).",
                        "Error promedio NBA 0.217, mejor que el 0.25 de una moneda."])],
              takeaway="Denver va 8-0 en partidos cerrados. ¿Es temple o se le va a acabar?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
