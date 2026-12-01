"""xGol — Resumen del lunes 30 nov: 1 probabilidad fijada ANTES (portadas_1129 idea 1, nfl_car_tb_1129.py; no publicada: sin aprobación).
Cálculo: studio/models/resumen_1201.py. TB 54% → Panthers 38-20 (nflverse games.csv y jugada por jugada; AP vía ABC News; Sky Sports).
Error de margen −19.4 (z = −1.43; P = 0.15). Brier 0.29. Semana 12 (jue–lun) 8 de 19 (esp. 11.7; P(≤8) = 0.054); Brier semana 0.259 vs 0.212 (P = 0.07); Spiegelhalter z = 1.57 (p ≈ 0.12)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1201")
K = "Resumen · NFL · Lunes por la noche · 30 de noviembre"
METHOD = ("Método: probabilidad fijada antes del partido con el Modelo NFL v0 (EPA neta por jugada, ×0.5 por regresión a la media, ×61.6 jugadas, localía +1.5; "
          "probabilidad = Φ(margen/13.5)). EPA = puntos que suma cada jugada; jugada exitosa = la que deja al equipo mejor parado. Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. "
          "p = qué tan probable es algo así por azar si nuestras probabilidades fueran correctas (400,000 semanas simuladas). Datos: nflverse. Resultado y contexto: AP, Sky Sports. "
          "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta.")


def R():
    T = 4
    return [
        slide(1, T, K, "Le dimos 54% a Tampa. Carolina ganó por 18 y ya manda en su división",
              [Results([(False, "Panthers 38 · Buccaneers 20", "Tampa Bay 54%")]),
               Stats([("0 de 1", "acierto el lunes; esperábamos 0.54", NEG),
                      ("8 de 19", "de jueves a lunes (esperábamos 11.7)", NEG),
                      ("p = 0.054", "semana así o peor por azar: 5 de cada 100", AMBER)])],
              takeaway="Lo publicamos ganemos o perdamos. Porcentaje = lo que le dimos a nuestro favorito antes del partido.",
              style="cover", title_size=54),
        slide(2, T, "NFL · Panthers en Buccaneers · Cómo se nos fue", "Tampa movió el balón igual de seguido. Lo perdió en capturas e intercepciones",
              [Table(("Carolina", "Tampa Bay"),
                     [("Puntos por jugada (EPA)", "+0.29", "+0.03"),
                      ("Jugadas exitosas", "43%", "49%"),
                      ("Por pase (EPA)", "+0.27", "−0.11"),
                      ("Capturas recibidas", "2", "6"),
                      ("Intercepciones lanzadas", "0", "2")], colors=[ACC, GHOST]),
               Stats([("198", "yardas de Hubbard (3 TD)", ACC),
                      ("82", "yardas por tierra cedía Tampa", GHOST),
                      ("2017", "su último triunfo allá", AMBER)])],
              takeaway="Tampa tuvo más jugadas exitosas (49% vs 43%), pero 6 capturas y 2 intercepciones cortaron sus series.",
              title_size=46),
        slide(3, T, "Lo que probamos · Calibración", "Un mal lunes cabe en lo normal. La semana es el aviso",
              [Tests([(True, "El error del lunes es grande, no imposible",
                       "Esperábamos Tampa por 1. Fue Carolina por 18; una paliza así pasa 1 de cada 13 veces con nuestro número.",
                       "error −19.4 pts · z = −1.43 · P(Carolina por ≥18) = 0.076 · σ = 13.5"),
                      (True, "La historia de Tampa no muere en un partido",
                       "Los 36 equipos con récord peor que sus puntos subieron de 26% a 48% de victorias. Es promedio de 6 juegos, no de uno.",
                       "nflverse 2010-25 · n = 36 · p = 7e-07 · Tampa 3-8, Pitágoras 5.4 de 11"),
                      (False, "Semana jueves–lunes: 8 de 19",
                       "Esperábamos 11.7 aciertos. Pasa 5 de cada 100 semanas. Es indicio, no prueba; lo seguimos midiendo.",
                       "P(≤8) = 0.054 · Brier 0.259 vs 0.212 · calibración z = 1.57 (p ≈ 0.12)")])],
              takeaway="Duelos casi parejos (menos de 60%): 3 de 11, esperábamos 5.6. Ahí se fue la semana.",
              title_size=50),
        slide(4, T, "Lo que aprendimos", "Lo que pasó el lunes, en 4 puntos",
              [Bullets(["Tampa (54%) cayó 38-20 en casa: 0 de 1.",
                        "Carolina: 198 yardas de Hubbard ante la mejor defensa contra la carrera.",
                        "Tampa: 6 capturas y 2 intercepciones de Mayfield, que juega lastimado.",
                        "Semana 12: 8 de 19 (p = 0.05). Indicio que vigilamos."])],
              takeaway="¿Carolina 6-5 ya es candidato o solo el mejor de una división débil?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
