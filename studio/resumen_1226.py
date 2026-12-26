"""xGol — Resumen del viernes 25 dic (Navidad): 6 probabilidades fijadas ANTES (portadas_1224): SAS 56% en NYK, MIN 61% vs OKC, CHI 56% vs GB,
BOS 71% vs MIA, LAL 72% vs PHI (Dončić 50%), DEN 65% en GSW. OJO: se propusieron, no se publicaron en Instagram. Cálculo: models/ideas_1226.py.
Resultados: SAS 93-91 (ESPN 401909097), BOS 131-85 (NBC Sports Boston/Yahoo/IBTimes), PHI 126-104 en LAL (Lakers Nation; Dončić y Embiid fuera),
OKC 114-107 en MIN (ESPN 401909100, Yahoo, Bleacher Report; Edwards fuera), DEN 116-108 en GSW (ESPN 401909101, AP), CHI 21-19 GB (nflverse).
4 de 6 (esperados 3.8), Brier 0.247. NBA 55 de 91 (esperados 56.0), Brier 0.220, calibración p = 0.82. NFL v0 fuera de muestra: 128 de 194."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1226")
K = "Resumen · Viernes 25 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 24 de diciembre, antes de los partidos. Nuestro modelo NBA v1: puntos por partido + nivel de la temporada pasada, "
          "localía +2, σ 14.7; bajas como supuesto en puntos (Dončić: 50% de jugar). Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
          "× 61.6 + 1.5; P = Φ(margen/13.5). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Calibración: prueba ji cuadrada por tramos. "
          "Datos: ESPN, AP, NBC Sports, nflverse (CC-BY 4.0). Análisis independiente, no afiliado a la NBA, la NFL ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Navidad: 4 de 6. Fallamos donde faltaban las estrellas",
              [Hero("4 de 6", "Esperábamos 3.8 aciertos. Las dos fallas: Lakers sin Dončić y Minnesota sin Edwards.", ACC),
               Stats([("0.247", "error de la noche (Brier); una moneda da 0.25", AMBER),
                      ("3 de 5", "favoritos de NBA que ganaron; dijimos 3.3", ACC),
                      ("55 de 91", "aciertos NBA esta temporada (esperados 56)", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=54),
        slide(2, T, "NBA · viernes 25 de diciembre · 5 partidos", "Tres favoritos cumplieron; dos cayeron sin su figura",
              [Results([(True, "Spurs 93 · Knicks 91", "San Antonio 56%"),
                        (True, "Celtics 131 · Heat 85", "Boston 71%"),
                        (False, "76ers 126 · Lakers 104", "Lakers 72%"),
                        (False, "Thunder 114 · Timberwolves 107", "Minnesota 61%"),
                        (True, "Nuggets 116 · Warriors 108", "Denver 65%")]),
               Stats([("41", "puntos de Wembanyama (y 13 rebotes)", ACC),
                      ("+46", "Boston: 11 victorias seguidas", ACC),
                      ("22-14-14", "triple-doble de Jokić", GHOST)])],
              takeaway="Que ganaran los cinco favoritos tenía 11%. Ganaron tres, justo lo más probable (34%).",
              title_size=50),
        slide(3, T, "NFL · viernes 25 de diciembre · Chicago", "Chicago ganó por 2: otra vez un partido cerrado",
              [Results([(True, "Bears 21 · Packers 19", "Chicago 56%")]),
               Stats([("7-2", "Chicago en partidos de una anotación", AMBER),
                      ("56%", "lo que le dábamos: casi un volado", GHOST),
                      ("12-3", "récord de Chicago", ACC)]),
               Stats([("3 de 3", "nuestro modelo NFL en Navidad (con datos previos)", ACC),
                      ("128 de 194", "NFL 2026, siempre con datos previos (66%)", GHOST)])],
              takeaway="Antes probamos que ganar cerrados no se arrastra (p = 0.41). Esta vez sí cayó de su lado.",
              title_size=50),
        slide(4, T, "Lo que probamos", "Las bajas pesaron más de lo que supusimos",
              [HBars([("Lakers (fijado)", 72, AMBER), ("Sin Dončić", 60, GHOST), ("Minnesota", 61, AMBER)], 100, "{}%", 300),
               Tests([(False, "Lakers con Dončić en duda", "Le dimos 50% de jugar. No jugó: aun sin él, el modelo decía 60%. Perdieron por 22.", "error 0.52"),
                      (False, "Las bajas se compensaban", "Restamos 7 a Oklahoma City y 6.5 a Minnesota. Ganó el más mermado.", "error 0.37"),
                      (True, "Calibración de la temporada", "Cuando decimos 70% o más, gana el favorito 20 de 24 veces.", "p = 0.82")])],
              title_size=48),
        slide(5, T, "Navidad", "Hoy y mañana: NFL, NBA y Premier. Después lo revisamos aquí",
              [Bullets(["4 de 6 en Navidad; esperábamos 3.8.",
                        "Error de la noche 0.247, casi igual al 0.25 de una moneda: noche difícil.",
                        "Fallamos en Lakers (sin Dončić) y Minnesota (sin Edwards).",
                        "Temporada NBA: 55 de 91 y bien calibrados (p = 0.82). NFL: 128 de 194."])],
              takeaway="¿Cuál fue la sorpresa más grande de Navidad?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
