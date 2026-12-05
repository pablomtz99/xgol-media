"""xGol — Resumen del viernes 4 dic: 2 probabilidades fijadas ANTES (portadas_1203 ideas 2 y 3). Cálculo: studio/models/resumen_1205.py.
Hawks 107-98 76ers; Spurs 129-122 Mavericks (NBA.com live blog cuartos 4 dic; Particle; Yahoo Sports).
2 de 2 (esperados 1.31; P(2 de 2) = 0.43). Brier 0.125 (esperado 0.218). Semana lun–vie 7 de 12 (esperados 6.6), Brier 0.212 vs 0.238, MC P(≥obs) = 0.80."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1205")
K = "Resumen · Copa NBA, cuartos de final · Viernes 4 de diciembre"
METHOD = ("Método: probabilidades fijadas el 3 dic, antes de cada partido, con nuestro modelo NBA v1 simplificado (diferencial 2026-27 mezclado con el nivel 2025-26, local +2, σ = 14.7; "
          "margen esperado = 14.7 × Φ⁻¹(probabilidad)). Error (Brier) = (probabilidad − resultado)²; menos es mejor; una moneda da 0.25. Suma de aciertos: Poisson-binomial; Monte Carlo 400,000 semanas. "
          "Resultados: NBA.com, Particle, Yahoo Sports. Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    T = 6
    return [
        slide(1, T, K, "2 de 2 el viernes: Atlanta y San Antonio a semifinales, como marcaba nuestro modelo",
              [Results([(True, "Hawks 107 · 76ers 98", "Atlanta 57%"),
                        (True, "Spurs 129 · Mavericks 122", "San Antonio 74%")]),
               Stats([("2 de 2", "aciertos; esperábamos 1.3 (2 de 2 pasa 43 de cada 100 noches)", ACC),
                      ("0.13", "error de la noche (Brier); moneda = 0.25", ACC)])],
              takeaway="Lo publicamos ganemos o perdamos. Porcentaje = lo que le dimos a nuestro favorito el 3 dic, antes del partido.",
              style="cover", title_size=50),
        slide(2, T, "Copa NBA · 76ers en Hawks · Cómo se ganó", "Philadelphia ganaba por 13. Atlanta cerró el último cuarto 30-16",
              [Table(("Atlanta", "Philadelphia"),
                     [("Medio tiempo", "51", "59"),
                      ("Tras 3 cuartos", "77", "82"),
                      ("Último cuarto", "30", "16"),
                      ("Rebotes", "49", "32"),
                      ("Máximo anotador", "23", "28")], colors=[ACC, GHOST]),
               Stats([("57%", "le dimos a Atlanta antes del partido", ACC),
                      ("+2.7 → +9", "margen que esperábamos → margen final", ACC),
                      ("11 de 39", "tiros de Philadelphia en la 2.ª mitad", NEG)])],
              takeaway="Wiggins anotó sus 18 puntos en el último cuarto. Philadelphia iba 13-0 en finales cerrados: la racha terminó en Atlanta.",
              title_size=46),
        slide(3, T, "Copa NBA · Spurs en Mavericks · Cómo se ganó", "San Antonio ganó por 7. Esperábamos 9.5: casi exacto",
              [Table(("San Antonio", "Dallas"),
                     [("Primer cuarto", "34", "33"),
                      ("Medio tiempo", "63", "48"),
                      ("Tras 3 cuartos", "100", "87"),
                      ("Final", "129", "122"),
                      ("Máximo anotador", "40", "38")], colors=[ACC, GHOST]),
               Stats([("74%", "le dimos a San Antonio antes del partido", ACC),
                      ("17", "puntos de ventaja máxima de los Spurs", GHOST),
                      ("40 · 31", "Wembanyama y Harper; Fox, triple-doble", ACC)])],
              takeaway="Flagg (38) y Gafford (32, récord personal) acercaron a Dallas al final. Castle, en duda, sí jugó.",
              title_size=50),
        slide(4, T, "Copa NBA · Lo que sigue", "Atlanta y San Antonio ya esperan rival: Boston–Detroit y Memphis–Portland, hoy",
              [Stats([("54%", "Detroit sobre Boston, hoy 18:30 CDMX (80%: 42–65%)", ACC),
                      ("61%", "Portland sobre Memphis, hoy 21:00 CDMX (80%: 49–71%)", ACC),
                      ("8 dic", "semifinal: Atlanta contra el ganador de Boston–Detroit", GHOST)]),
               Bullets(["Probabilidades fijadas ayer, 4 dic, antes de conocer bajas finales.",
                        "Detroit sin Cunningham: 40–46%.",
                        "Portland sin Lillard: 50–55%.",
                        "Mañana revisamos ambos, ganemos o perdamos."])],
              takeaway="Dos favoritos ligeros más esta noche. Con 54% y 61%, acertar ambos pasa 1 de cada 3 veces.",
              title_size=46),
        slide(5, T, "Lo que probamos", "Lunes a viernes: 7 de 12, apenas arriba de lo esperado (6.6)",
              [Tests([(True, "2 de 2 no es suerte rara",
                       "Con 57% y 74%, acertar ambos pasa 43 de cada 100 noches.",
                       "producto de probabilidades · P = 0.43 · n = 2"),
                      (True, "Los márgenes, cerca de lo esperado",
                       "Atlanta ganó por 9 (esperábamos 2.7); San Antonio por 7 (esperábamos 9.5). Ambos dentro de media desviación.",
                       "z = +0.43 y −0.17 · σ = 14.7"),
                      (True, "Calibrados en la semana",
                       "7 de 12 con 6.6 esperados. Error 0.21 vs 0.24 esperado; un resultado así o peor pasa 80 de cada 100 semanas.",
                       "Brier 0.212 · Monte Carlo 400,000 semanas: P(≥ obs) = 0.80 · n = 12")])],
              takeaway="Doce partidos todavía es poca muestra. Lo medimos todos los días para que el número hable, no la racha.",
              title_size=48),
        slide(6, T, "Lo que aprendimos", "Lo que pasó el viernes, en 4 puntos",
              [Bullets(["2 de 2: esperábamos 1.3. Error 0.13 (moneda 0.25).",
                        "Atlanta remontó 13 con un último cuarto de 30-16.",
                        "San Antonio ganó por 7; esperábamos 9.5.",
                        "Semana: 7 de 12, con 6.6 esperados."])],
              takeaway="¿Quién llega a semifinales: Detroit o Boston? ¿Portland o Memphis?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
