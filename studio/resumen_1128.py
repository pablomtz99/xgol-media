"""xGol — Resumen del viernes 27 nov (NFL Black Friday + NBA Cup): 2 partidos con probabilidad fijada ANTES (portadas_1125 idea 1; portadas_1126 idea 3; no publicadas).
Cálculo: studio/models/resumen_1128.py y nfl_1128.py. 2 de 2 (esperados 1.23; P = 0.37). Brier 0.154 vs 0.25. NFL acumulado sem 4-12: 79 de 119 (esp. 73.6), Brier 0.226, p = 0.75.
Resultados: AP vía ABC News, ESPN (PIT 27-5 DEN); NY Post vía Yahoo Sports (SAS 99-96 LAL). Datos por jugada: nflverse."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1128")
K = "Resumen · NFL Black Friday y NBA Cup · Viernes 27 de noviembre"
METHOD = ("Método: probabilidades fijadas antes de cada partido. NFL: Modelo NFL v0 (diferencia de puntos por jugada ofensiva y defensiva, datos nflverse, + localía; "
          "probabilidad = Φ(margen/13.5)); acumulado fuera de muestra semanas 4–12, cada partido con datos previos. NBA: Modelo NBA v1 (calidad por diferencial ajustado por rival + "
          "90% del nivel 2025-26, localía +2, σ = 14.7). Error (Brier) = (probabilidad − resultado)²; una moneda da 0.25. p = qué tan probable es un resultado así por azar si "
          "nuestras probabilidades fueran correctas. Resultados: AP, ESPN, NY Post. Datos: nflverse. Análisis independiente, no afiliado a ninguna liga. No es recomendación de apuesta.")


def R():
    T = 5
    return [
        slide(1, T, K, "Viernes perfecto: 2 de 2. Y el récord semanal, en su sitio",
              [Results([(True, "Steelers 27 · Broncos 5", "Pittsburgh 55%"),
                        (True, "Spurs 99 · Lakers 96", "San Antonio 68%")]),
               Stats([("2 de 2", "aciertos; esperábamos 1.2", ACC),
                      ("0.15", "error de la noche (una moneda da 0.25)", ACC),
                      ("3 de 7", "jueves + viernes; esperábamos 3.8", AMBER)])],
              takeaway="Porcentaje = lo que le dimos a nuestro favorito antes del partido. Ayer salió; el jueves, no. Publicamos los dos.",
              style="cover", title_size=56),
        slide(2, T, "NFL · Black Friday · Broncos en Steelers", "Pittsburgh ganó por 22 con su QB suplente y dos TD de la defensa",
              [Table(("Broncos", "Steelers"),
                     [("Puntos", "5", "27"),
                      ("Yardas (pase + carrera)", "205", "247"),
                      ("Puntos por jugada", "−0.33", "−0.16"),
                      ("Pases completos del QB", "22 de 40", "9 de 15")], colors=[NEG, ACC]),
               Stats([("55%", "le dimos a Pittsburgh (80%: 45–64%)", ACC),
                      ("2", "TD de la defensa: Watt y Ramsey", ACC),
                      ("8-3", "Denver pierde su racha de 6 victorias", AMBER)])],
              takeaway="Mason Rudolph, en su primer inicio del año: 9 de 15, 142 yardas. Denver: 2 intercepciones y un fumble. Pittsburgh queda 7-4.",
              title_size=46),
        slide(3, T, "NBA Cup · Lakers en Spurs", "Los Lakers iban 15-3 con puntos de 11-7. Perdieron una ventaja de 20",
              [Table(("Lakers", "Spurs"),
                     [("Puntos", "96", "99"),
                      ("Al medio tiempo", "54", "38"),
                      ("Segunda mitad", "42", "61"),
                      ("Ventaja máxima", "20", "8")], colors=[NEG, ACC]),
               Stats([("68%", "le dimos a San Antonio (80%: 56–79%), con Wembanyama", ACC),
                      ("25 y 16", "puntos y rebotes de Wembanyama; Castle 26", ACC),
                      ("1 de 13", "triples de Dončić (31 puntos)", NEG)])],
              takeaway="Lakers: 20 pérdidas y 6 de 21 en triples tras el descanso. San Antonio queda 16-4; los Lakers, 15-4.",
              title_size=46),
        slide(4, T, "Lo que probamos · Calibración", "Un buen viernes no prueba nada; 119 partidos de NFL, sí dicen algo",
              [Tests([(True, "2 de 2 cabe en el azar",
                       "Con esos porcentajes pasa 37 de cada 100 noches.",
                       "P(2 de 2) = 0.372 · n = 2"),
                      (True, "Error de la noche menor que el de una moneda",
                       "0.15 vs 0.25. Pero con 2 partidos no es una prueba.",
                       "Brier 0.154 · esperado 0.233 · n = 2"),
                      (True, "NFL acumulado: acierta y dice bien cuánto",
                       "79 de 119 (66%); esperábamos 73.6. Error 0.226.",
                       "fuera de muestra sem. 4–12 · Brier 80%: 0.21–0.24 · Spiegelhalter p = 0.75"),
                      (True, "Semana corta: 3 de 7 sigue en lo normal",
                       "Jueves 1 de 5 + viernes 2 de 2: pasa 39 de cada 100.",
                       "P(≤3 de 7) = 0.39")])],
              takeaway="Lo que vale es el registro largo.",
              title_size=44),
        slide(5, T, "Lo que aprendimos", "Defensa en Pittsburgh y regresión en Los Ángeles",
              [Bullets(["2 de 2; esperábamos 1.2. Error 0.15 vs 0.25 de una moneda.",
                        "Pittsburgh: 2 TD de su defensa y 3 pérdidas de Denver.",
                        "Lakers: perdieron 20 de ventaja; su récord ya baja a 15-4.",
                        "NFL acumulado: 79 de 119, calibrado (p = 0.75)."])],
              takeaway="¿El 15-4 de los Lakers aguanta hasta enero o sus puntos lo van a alcanzar?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
