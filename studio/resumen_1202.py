"""xGol — Resumen del martes 1 dic: 1 probabilidad fijada ANTES (portadas_1201 idea 3: POR 58.5% con Edwards fuera; 47.7% con plantel completo).
Cálculo: studio/models/resumen_1202.py. Timberwolves 113-104 en Portland (GMA/Reuters-FLM, SI, Yahoo, 2 dic). Edwards no fue titular (Vavel); su estado no quedó confirmado.
Brier 0.342. Lun+mar 0 de 2 (P = 0.19). Triples 15/33 vs 8/38 (+21 pts MIN); sin triples POR +12. P(≤8 de 38 | 35%) = 0.047."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1202")
K = "Resumen · NBA · Martes 1 de diciembre"
METHOD = ("Método: probabilidad fijada antes del partido con nuestro modelo NBA v1 simplificado (calidad = diferencial de puntos 2026-27 mezclado con el nivel 2025-26, local +2, "
          "σ = 14.7; Edwards fuera = −4 pts a Minnesota, supuesto). Error (Brier) = (probabilidad − resultado)²; una moneda da 0.25. p = qué tan probable es algo así por azar. "
          "Triples: probabilidad binomial con 35% por tiro (supuesto, tirador promedio). Resultado y estadísticas: Reuters/Field Level Media vía GMA, SI, Yahoo Sports. "
          "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta.")


def R():
    T = 4
    return [
        slide(1, T, K, "Le dimos 58% a Portland. Minnesota ganó por 9 desde el triple",
              [Results([(False, "Timberwolves 113 · Trail Blazers 104", "Portland 58%")]),
               Stats([("0 de 1", "acierto el martes; esperábamos 0.58", NEG),
                      ("0 de 2", "lunes y martes (pasa 19 de cada 100 veces)", AMBER),
                      ("0.34", "error de la noche (Brier); moneda = 0.25", NEG)])],
              takeaway="Lo publicamos ganemos o perdamos. Porcentaje = lo que le dimos a nuestro favorito antes del partido.",
              style="cover", title_size=54),
        slide(2, T, "NBA · Timberwolves en Trail Blazers · Cómo se nos fue", "Sin contar triples, Portland ganaba por 12. Detrás de la línea perdió por 21",
              [Table(("Minnesota", "Portland"),
                     [("Triples", "15 de 33", "8 de 38"),
                      ("% de triples", "45.5%", "21.1%"),
                      ("Tiros de campo", "43%", "42.4%"),
                      ("Puntos sin contar triples", "68", "80"),
                      ("Cuarto periodo", "26", "18")], colors=[ACC, GHOST]),
               Stats([("+21", "puntos de triple para Minnesota", ACC),
                      ("26", "puntos de Camara (6 de 10 de tres)", GHOST),
                      ("4 de 14", "tiros de Morant, en su 2.º juego de vuelta", AMBER)])],
              takeaway="Su 8 de 38 decidió la noche: Camara metió 6 de 10; el resto de Portland, 2 de 28.",
              title_size=46),
        slide(3, T, "Lo que probamos", "La noche fría de Portland fue rara. Nuestro error, no tanto",
              [Tests([(True, "Un 8 de 38 es mala suerte… en parte",
                       "Un tirador promedio mete 13 de 38. Meter 8 o menos pasa 5 de cada 100 noches.",
                       "binomial · p = 0.35 por tiro (supuesto) · P(≤8 de 38) = 0.047"),
                      (True, "Perder por 9 cabe en nuestro número",
                       "Esperábamos a Portland por 3. Una derrota por 9 o más pasa 1 de cada 5 veces con 58%.",
                       "error −12.2 pts · z = −0.83 · P = 0.20 · σ = 14.7"),
                      (False, "Edwards no estuvo en el quinteto inicial",
                       "Lo dimos fuera (rodilla). Con plantel completo le dábamos 48% a Portland; no pudimos confirmar si jugó.",
                       "Brier 0.34 (con Edwards fuera) · 0.23 (plantel completo)")])],
              takeaway="Lunes y martes: 0 de 2. Con 54% y 58%, fallar ambos pasa 19 de cada 100 veces.",
              title_size=50),
        slide(4, T, "Lo que aprendimos", "Lo que pasó el martes, en 4 puntos",
              [Bullets(["Portland (58%) cayó 113-104 en casa: 0 de 1.",
                        "Triples: 15 de 33 de Minnesota vs 8 de 38 de Portland.",
                        "Sin contar triples, Portland ganaba por 12.",
                        "Minnesota le ganó a Portland los 3 duelos de esta temporada."])],
              takeaway="¿El 14-7 de Portland es real o sus triples lo van a bajar?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
