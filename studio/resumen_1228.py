"""xGol — Resumen del domingo 27 dic. Probabilidades fijadas ANTES (portadas_1226 y portadas_1227; propuestas, no publicadas en Instagram). Cálculo: models/resumen_1228_calc.py.
NFL (nflverse): TB 26-9 ATL ✓55; BAL 23-20 CLE ✓53; LAC 22-20 MIA ✗(MIA 54); NO 41-16 ARI ✓62; NYJ 34-0 NE ✓52; CAR 16-6 PIT ✓50.3; LV 16-10 TEN ✓55;
KC 20-9 SF ✗(SF 51); JAX 30-24 DAL ✓62. NBA: OKC 119-102 en HOU ✗(HOU 76; OKC sin 9, incl. Gilgeous-Alexander). Premier: Palace 1-1 Arsenal (ARS 60, empate 21.5).
Con favorito 7 de 11 (esp 6.3). Domingo compuesta 6 de 7 (esp 3.8; P(≥6)=0.095). Brier NFL 0.216. NFL OOS 136 de 205, calibración p=0.21. NBA 55 de 92, p=0.91.
Hitos DAL: Williams 42 yd → 999 (necesitaba 43; DSJ: llegó a 1,000 y perdió 1 en su último acarreo), Pickens 93 (1,053), Prescott 287 (4,001)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1228")
K = "Resumen · Domingo 27 de diciembre"
T = 6
METHOD = ("Método: probabilidades fijadas el 26 y 27 de diciembre, antes de los partidos. Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
          "× 61.6 + 1.5; P = Φ(margen/13.5). Nuestro modelo NBA v1: puntos por partido + nivel de la temporada pasada, localía +2, σ 14.7; bajas como supuesto. "
          "Modelo xGol Europa v0: goles Poisson. Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Probabilidad compuesta: convolución. Calibración: ji cuadrada por tramos. "
          "Datos: nflverse (CC-BY 4.0), ESPN, theScore, NBC Sports, Dallas Sports Journal. Análisis independiente, no afiliado a la NFL, la NBA, la Premier League ni a los equipos. "
          "No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Domingo: 7 de 11 con favorito. Y Javonte Williams se quedó a 1 yarda",
              [Hero("7 de 11", "Esperábamos 6.3. En NFL, 7 de 9; fallamos con Houston (76%) y Arsenal no pasó del empate.", ACC),
               Stats([("6 de 7", "favoritos en el domingo de NFL; esperábamos 3.8", ACC),
                      ("0.216", "error NFL de la noche (Brier); una moneda da 0.25", ACC),
                      ("999", "yardas de Williams: necesitaba 1,000", AMBER)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=52),
        slide(2, T, "NFL · domingo 27 · los 7 partidos de la probabilidad compuesta", "6 de 7 favoritos ganaron. Eso pasaba 1 de cada 10 veces",
              [Results([(True, "Bucs 26 · Falcons 9", "Tampa Bay 55%"),
                        (True, "Browns 20 · Ravens 23", "Baltimore 53%"),
                        (False, "Chargers 22 · Dolphins 20", "Miami 54%"),
                        (True, "Cardinals 16 · Saints 41", "Nueva Orleans 62%"),
                        (True, "Patriots 0 · Jets 34", "Nueva York 52%"),
                        (True, "Panthers 16 · Steelers 6", "Carolina 50%"),
                        (True, "Titans 10 · Raiders 16", "Las Vegas 55%")])],
              takeaway="Dijimos 3.8 aciertos (80%: 2 a 5) y que los 7 pasaba 1 en 74. Fueron 6: probabilidad de 6 o más, 9.5%. Buena tarde, con suerte incluida.",
              title_size=48),
        slide(3, T, "NFL · domingo 27 · los partidos de la tarde y la noche", "Los 49ers 13-1 cayeron en Kansas City; Dallas dejó a Williams en 999",
              [Results([(False, "49ers 9 · Chiefs 20", "volado: SF 51%"),
                        (True, "Jaguars 30 · Cowboys 24", "Jacksonville 62%")]),
               HBars([("Williams, meta 43", 42, NEG), ("Pickens, meta 40", 93, ACC), ("Prescott, meta 286", 287, ACC)], 300, "{} yd", 300),
               Stats([("3", "pérdidas de balón de San Francisco", NEG),
                      ("999", "Williams: llegó a 1,000 y perdió 1 yarda en su último acarreo", AMBER),
                      ("4,001", "yardas de pase de Prescott", ACC)])],
              takeaway="Les dimos 64% (Williams), 71% (Pickens) y 36% (Prescott). Cumplieron 2, incluido el menos probable. Los tres juntos (21%) se escaparon por una yarda.",
              title_size=44),
        slide(4, T, "NBA y Premier League · domingo 27", "Oklahoma City ganó en Houston sin nueve jugadores. Arsenal se dejó dos puntos",
              [Results([(False, "Thunder 119 · Rockets 102", "Houston 76%"),
                        (False, "Palace 1 · Arsenal 1", "Arsenal 60%; empate 22%")]),
               Stats([("9", "bajas de Oklahoma City, con Gilgeous-Alexander (tobillo)", NEG),
                      ("0.57", "nuestro peor error del día (Brier, Houston)", NEG),
                      ("71' y 80'", "Havertz abrió; Disasi empató de cabeza", GHOST)])],
              takeaway="El 76% suponía seis bajas del Thunder; al final fueron nueve y ganó por 17. Arsenal sigue líder, 4 puntos sobre City.",
              title_size=44),
        slide(5, T, "Lo que probamos", "La calibración aguanta: cuando decimos 70% o más, gana el favorito 25 de 31",
              [HBars([("50–60%: dijimos", 55, GHOST), ("50–60%: pasó", 65, ACC), ("60–70%: dijimos", 64, GHOST), ("60–70%: pasó", 62, ACC),
                      ("70%+: dijimos", 76, GHOST), ("70%+: pasó", 81, ACC)], 100, "{}%", 300),
               Tests([(True, "NFL 2026, siempre con datos previos", "136 de 205 aciertos; error medio 0.223.", "p = 0.21"),
                      (True, "Domingo de 7 partidos", "6 aciertos donde esperábamos 3.8.", "P(≥6) = 0.095")])],
              title_size=44),
        slide(6, T, "Domingo 27", "Hoy: Giants en Detroit. Mañana lo revisamos aquí",
              [Bullets(["7 de 11 con favorito; esperábamos 6.3.",
                        "Domingo de NFL: 6 de 7 favoritos (pasaba 1 de cada 10).",
                        "Fallamos en Houston (76%) y Arsenal empató en Selhurst Park.",
                        "NFL 2026: 136 de 205 con datos previos y bien calibrados (p = 0.21)."])],
              takeaway="¿Qué te dolió más: las 999 yardas de Williams o el Thunder sin nueve?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
