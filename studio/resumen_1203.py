"""xGol — Resumen del miércoles 2 dic: 5 probabilidades fijadas ANTES (portadas_1202 ideas 2 y 4; portadas_1201 ideas 1 y 4; portadas_1130 idea 4). Cálculo: studio/models/resumen_1203.py.
Pistons 97-89 Grizzlies (ESPN/AP, Yahoo, SI). Man City 2-0 Leeds (Sky Sports, Yahoo/City Xtra). 2 de 2 (P = 0.31). Brier 0.199. Lun–mié 2 de 4 (esperados 2.3).
DET margen esperado +7.9, real +8. Cunningham y Duren fuera (con Cunningham fuera le dábamos 58–63%)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1203")
K = "Resumen · NBA, Liga MX y Premier · Miércoles 2 de diciembre"
METHOD = ("Método: probabilidades fijadas antes de cada partido. NBA: nuestro modelo NBA v1 simplificado (calidad = diferencial de puntos 2026-27 mezclado con el nivel 2025-26, "
          "local +2, segunda noche seguida −2.1, σ = 14.7). Futbol: modelos xGol Liga MX v0 y Europa v0 (fuerza = diferencia de goles ajustada, Poisson, localía; serie simulada con regla de mejor lugar). "
          "Error (Brier) = (probabilidad − resultado)²; menos es mejor; una moneda da 0.25. Resultados y estadísticas: ESPN/AP, Yahoo Sports, SI, Sky Sports, Al Jazeera, Excélsior, ClaroSports. "
          "Análisis independiente, no afiliado a la NBA, la Liga MX, la Premier League ni a los equipos. No es recomendación de apuesta.")


def R():
    T = 6
    return [
        slide(1, T, K, "4 de 5 el miércoles. Y a Detroit le dimos el margen exacto: 8 puntos",
              [Results([(True, "Pistons 97 · Grizzlies 89", "Detroit 70%"),
                        (True, "Toluca 2 · Cruz Azul 1", "Toluca 48%"),
                        (True, "Newcastle 2 · Man United 1", "Newcastle 58%"),
                        (True, "Man City 2 · Leeds 0", "City 44%"),
                        (False, "Brentford 1 · Arsenal 1", "Brentford 48%")]),
               Stats([("4 de 5", "aciertos; esperábamos 2.7 (pasa 23 de cada 100)", ACC),
                      ("0.22", "error de la noche (Brier); moneda = 0.25", ACC)])],
              takeaway="Lo publicamos ganemos o perdamos. Porcentaje = lo que le dimos a nuestro favorito antes del partido.",
              style="cover", title_size=50),
        slide(2, T, "NBA · Grizzlies en Pistons · Cómo se ganó", "Memphis dominó el rebote por 19. Lo regaló con 23 pérdidas",
              [Table(("Memphis", "Detroit"),
                     [("Pérdidas de balón", "23", "13"),
                      ("Puntos tras pérdida", "4", "24"),
                      ("Rebotes (ofensivos)", "52 (15)", "33 (7)"),
                      ("Tiros de campo", "40.3%", "41.3%"),
                      ("Segunda mitad", "45", "59")], colors=[GHOST, ACC]),
               Stats([("+7.9", "margen que esperábamos para Detroit", ACC),
                      ("+8", "margen final: error de 0.1 puntos", ACC),
                      ("17", "puntos seguidos de Jenkins en el último cuarto", GHOST)])],
              takeaway="Detroit jugó sin Cunningham ni Duren y ganó igual: 20 puntos de ventaja solo por pérdidas.",
              title_size=46),
        slide(3, T, "Liga MX · Semifinal ida · Toluca 2-1 Cruz Azul", "Toluca ganó la ida. Cruz Azul todavía avanza 44 de cada 100 veces",
              [Stats([("48%", "le dimos a Toluca para ganar la ida", ACC),
                      ("44%", "avanza Cruz Azul con Toluca +1 (lo fijamos antes)", AMBER),
                      ("1-0", "le basta a Cruz Azul el sábado: mejor lugar en la tabla", GHOST)]),
               Bullets(["Paulinho abrió al 9' y Nicolás Castro hizo el 2-0 al 45'.",
                        "Ibáñez descontó al 90+1': ese gol cambia la serie.",
                        "Vuelta: sábado 5 dic, 21:00 CDMX, Estadio Azteca.",
                        "Toluca viaja a Doha (Copa Intercontinental, 9 dic): titulares en duda para la vuelta."])],
              takeaway="Con Toluca +2, Cruz Azul avanzaba 23 de cada 100. El gol de Ibáñez al 91' casi lo duplicó: 44.",
              title_size=48),
        slide(4, T, "Premier League · Jornada 13", "Dos de tres en Inglaterra. Arsenal salvó un punto que no esperábamos",
              [Results([(True, "Man City 2 · Leeds 0", "City 44%"),
                        (True, "Newcastle 2 · Man United 1", "Newcastle 58%"),
                        (False, "Brentford 1 · Arsenal 1", "Brentford 48%")]),
               Stats([("5", "partidos sin ganar de City en liga: racha cortada", ACC),
                      ("88'", "empató Brentford a Arsenal (Ouattara)", AMBER),
                      ("30 / 26", "puntos de Arsenal y City: la ventaja baja a 4", GHOST)])],
              takeaway="El empate en Brentford tenía 25%: pasa 1 de cada 4 veces. Esta vez nos tocó.",
              title_size=46),
        slide(5, T, "Lo que probamos", "La noche salió mejor de lo esperado. No hay que creérsela",
              [Tests([(True, "El margen de Detroit fue casi exacto",
                       "Esperábamos Detroit por 7.9; ganó por 8. Pero sin Cunningham le dábamos menos: 58–63%.",
                       "error +0.1 pts · z = 0.01 · σ = 14.7 · Brier 0.09"),
                      (True, "4 de 5 es buena suerte… en parte",
                       "Con nuestras probabilidades esperábamos 2.7 aciertos. 4 o más pasa 23 de cada 100 noches.",
                       "suma de probabilidades (Poisson-binomial) · P(≥4) = 0.23 · n = 5"),
                      (True, "Calibrados en la noche",
                       "Error 0.22 vs 0.24 esperado si nuestras probabilidades son correctas: dentro de lo normal.",
                       "Brier 0.216 · esperado 0.240 · Monte Carlo P(≤ obs) = 0.41 · futbol 3 vías 0.51")])],
              takeaway="En futbol, 3 de nuestros 4 favoritos tenían menos de 50%: favorito no es seguro.",
              title_size=48),
        slide(6, T, "Lo que aprendimos", "Lo que pasó el miércoles, en 4 puntos",
              [Bullets(["4 de 5: esperábamos 2.7. Error 0.22 (moneda 0.25).",
                        "Detroit (70%) ganó por 8; esperábamos 7.9.",
                        "Toluca ganó la ida 2-1; Cruz Azul aún avanza 44%.",
                        "Brentford le empató a Arsenal al 88': nuestro único fallo."])],
              takeaway="¿Toluca aguanta en el Azteca sin sus titulares o Cruz Azul le da la vuelta?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
