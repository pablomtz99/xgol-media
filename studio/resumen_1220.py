"""xGol — Resumen del sábado 19 dic: 3 probabilidades fijadas ANTES (portadas_1218: CHI@BUF; portadas_1219: LAL@DEN, Barcelona–Real Sociedad).
Cálculo: models/ideas_1220.py. Resultados: ESPN/AP (Bills 34-28 Bears; Lakers 114-106 en Denver), ESPN + beIN (Barcelona 3-0 Real Sociedad)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1220")
K = "Resumen · Sábado 19 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 18 y 19 de diciembre, antes de los partidos. NFL: nuestro modelo NFL (rendimiento neto por jugada, ½ por muestra "
          "corta, +1.5 de localía, σ 13.5). NBA: nuestro modelo NBA v1 (σ 14.7; bajas como supuesto). LaLiga: modelo xGol Europa v1 (Poisson). "
          "Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Suma de aciertos: Poisson-binomial. Calibración: χ² por tramos. "
          "Datos: ESPN, AP, beIN Sports. Análisis independiente, no afiliado a la NFL, la NBA, LaLiga ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "2 de 3: Bills y Barcelona cumplieron; Denver no aguantó a unos Lakers sin Dončić",
              [Hero("2 de 3", "favoritos de nuestros modelos ganaron. Esperábamos 2 (1.98): justo lo más probable.", ACC),
               Stats([("0.156", "error de la noche (Brier); una moneda da 0.25", ACC),
                      ("48%", "probabilidad de exactamente 2 de 3 antes de jugar", GHOST),
                      ("44 de 75", "aciertos NBA desde el 30 de noviembre; esperábamos 45.8", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=50),
        slide(2, T, "NFL · NBA · LaLiga · sábado 19", "Dos aciertos claros y un 52% que se fue del otro lado",
              [Results([(True, "Bills 34 · Bears 28", "Buffalo 57%"),
                        (True, "Barcelona 3 · Real Sociedad 0", "Barça 89%"),
                        (False, "Nuggets 106 · Lakers 114", "Denver 52%")]),
                Stats([("14-0", "abajo empezó Buffalo; 4 pases de touchdown de Allen y campeón de división", ACC),
                       ("34 s", "tardó Raphinha en abrir el marcador; Barça jugó 52 min con 10", ACC),
                       ("27 y 25", "Reaves y Grimes: Lakers ganaron sin Dončić en su 2.ª noche seguida", NEG)])],
              takeaway="Local primero. Denver era casi una moneda (52%): la duda de Dončić se resolvió a favor de los Lakers.",
              title_size=52),
        slide(3, T, "Lo que probamos", "2 de 3 era el resultado más probable: pasaba casi 1 de cada 2 veces",
              [HBars([("0 aciertos", 2, GHOST), ("1 acierto", 24, GHOST), ("2 aciertos", 48, ACC), ("3 aciertos", 26, GHOST)], 55, "{}%", 300),
               Tests([(True, "Bills 57%: ganaron por 6", "Chicago se jugó un onside con 2:42 y Buffalo lo recuperó.", "Brier 0.185"),
                      (True, "Barça 89%: 3-0 aun con 10", "Expulsión al 38'; ya ganaba 2-0 desde el minuto 5.", "Brier 0.012"),
                      (False, "Denver 52%: perdió por 8", "Murray 29 y 10 asistencias, pero 15 pérdidas de Denver.", "Brier 0.270")])],
              title_size=50),
        slide(4, T, "Calibración NBA · 75 probabilidades · 30 nov al 19 dic", "Dijimos 45.8 aciertos; van 44. Sin desvío",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (35 casos)", "55%", "49%"),
                      ("De 60 a 69% (15 casos)", "65%", "60%"),
                      ("70% o más (18 casos)", "77%", "83%")], colors=[GHOST, ACC]),
               Stats([("0.219", "error promedio; moneda = 0.25", ACC),
                      ("0.87", "valor p de la prueba de calibración por tramos: sin desvío", GHOST)])],
              takeaway="Los casi volados (50–59%) son el tramo flojo: 49% contra 55% dicho, dentro del ruido con 35 casos.",
              title_size=56),
        slide(5, T, "Hoy y mañana", "Hoy: Arsenal–Man United, Dolphins–Packers, Cowboys–Rams y Lions–Vikings",
              [Bullets(["2 de 3 el sábado: lo más probable antes de jugar (48%).",
                        "Bills 34-28 y Barcelona 3-0 confirmaron; Lakers sin Dončić ganaron en Denver.",
                        "NBA desde el 30 de noviembre: 44 de 75, con 45.8 esperados (p = 0.66).",
                        "Error promedio NBA 0.219, mejor que el 0.25 de una moneda."])],
              takeaway="¿Qué pesa más en la altura de Denver: el cansancio o la estrella que falta?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
