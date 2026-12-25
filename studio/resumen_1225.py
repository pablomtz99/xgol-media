"""xGol — Resumen del jueves 24 dic (Nochebuena): 1 probabilidad fijada ANTES (portadas_1222 idea 4: NFL HOU@PHI, PHI 33% (80%: 26–40),
total 43 (80%: 26–60), ajuste −1.5 por tercer quarterback). OJO: esa previa se propuso pero no se publicó en Instagram. Cálculo: models/ideas_1225.py.
Resultado: HOU 17-13 PHI (nflverse games.csv + pbp semana 16; theScore event 140801: Stroud 16/28, 114 yd, 2 TD; McKee 14/26, 119 yd, 0 TD, 0 INT;
Stroud→M. Harrison 29 yd a 0:46). Récords: HOU 6-9, PHI 4-11 (theScore). NFL v0 fuera de muestra 2026 (sem. 3–16): 125 de 191, Brier 0.224."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1225")
K = "Resumen · Jueves 24 de diciembre"
T = 4
METHOD = ("Método: probabilidad fijada el 22 de diciembre, antes del partido. Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
          "× 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); −1.5 por tercer quarterback. Puntos esperados: lo que anota uno y permite el otro, encogido a la "
          "media de la liga. Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Fuera de muestra 2026: probabilidad de cada semana con datos previos. "
          "Datos: nflverse (CC-BY 4.0), theScore. Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "1 de 1 en Nochebuena: Houston ganó en Filadelfia, pero hasta el último minuto",
              [Hero("1 de 1", "Houston tenía 67%. Ganó 17-13 con un touchdown a 46 segundos del final.", ACC),
               Stats([("0.11", "error de la noche (Brier); una moneda da 0.25", ACC),
                      ("30", "puntos en total; dijimos 43 (80%: 26 a 60)", AMBER),
                      ("125 de 191", "aciertos NFL 2026, siempre con datos previos", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=52),
        slide(2, T, "NFL · jueves 24 de diciembre · Filadelfia", "Filadelfia, con su tercer quarterback, no anotó touchdown por aire",
              [Results([(True, "Texans 17 · Eagles 13", "Houston 67%")]),
               Stats([("14 de 26", "pases de McKee: 119 yardas, 0 touchdowns", NEG),
                      ("2", "pases de touchdown de Stroud (16 de 28)", ACC),
                      ("0:46", "por jugar cuando llegó el touchdown decisivo", AMBER)]),
               Stats([("−0.38", "puntos por pase de Filadelfia (liga: +0.04)", NEG),
                      ("6-9 y 4-11", "Houston y Filadelfia, ya sin playoffs", GHOST)])],
              takeaway="Sin Hurts desde octubre y sin Milton: McKee jugó todo el partido.",
              title_size=50),
        slide(3, T, "Lo que probamos", "La tesis del tercer quarterback se sostuvo: Filadelfia anotó 6 menos de lo esperado",
              [HBars([("Esperado, sin ajuste", 20.6, GHOST), ("Esperado, con ajuste", 19.1, ACC), ("Anotó", 13, NEG)], 25, "{}", 360),
               Tests([(True, "Con su tercer quarterback, menos puntos", "Le restamos 1.5. Anotó 13, debajo incluso del ajuste.", "−6.1 vs esperado"),
                      (True, "Partido de pocos puntos", "Dijimos 43 (80%: 26 a 60). Fueron 30: dentro del rango, en la parte baja.", "z = −1.26"),
                      (False, "Acierto que pudo ser fallo", "Houston perdía 13-10 con 4 minutos por jugar.", "1 jugada")])],
              title_size=46),
        slide(4, T, "Navidad", "Hoy: tres partidos de NFL y cinco de NBA. Mañana lo revisamos aquí",
              [Bullets(["1 de 1 el jueves: Houston 17, Filadelfia 13 (le dábamos 67%).",
                        "Error de la noche 0.11, mejor que el 0.25 de una moneda.",
                        "Filadelfia anotó 13: 6 menos de lo que esperábamos con su tercer quarterback.",
                        "NFL 2026: 125 de 191 (65%), error promedio 0.224."])],
              takeaway="¿Quién debería ser el quarterback de Filadelfia en 2027?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
