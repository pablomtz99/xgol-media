"""xGol — Resumen del domingo 13 dic: 5 probabilidades de favorito fijadas ANTES (portadas_1211, _1212, _1213) + KC@CIN 50/50.
Cálculo: studio/models/ideas_1214.py. Fuentes: Respect My Region (NFL), ESPN Deportes y ClaroSports (Liga MX), ESPN, GMA/AP y Flashscore (NBA)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1214")
K = "Resumen · Domingo 13 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas del 11 al 13 de diciembre, antes de los partidos. NFL: nuestro modelo NFL (diferencia de puntos por partido, "
          "½ por muestra corta, +1.5 de localía, σ 13.5). NBA: nuestro modelo NBA v1 (σ 14.7; bajas como supuesto). Liga MX: modelo xGol Liga MX v0 "
          "(Poisson, 400,000 simulaciones). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25. Suma de aciertos: Poisson-binomial. "
          "Datos: Respect My Region, ESPN, ESPN Deportes, ClaroSports, GMA (AP), Flashscore. "
          "Análisis independiente, no afiliado a la NFL, la NBA, la Liga MX ni a los equipos. No es recomendación de apuesta.")


class Results2(Results):
    """Como Results, pero acepta ok=None (sin favorito: 50/50)."""
    def draw(self, d, y, h):
        rh = h / len(self.rows)
        for ok, game, fav in self.rows:
            if ok is not None:
                Results([(ok, game, fav)]).draw(d, y, rh); y += rh; continue
            cy = y + rh / 2
            d.ellipse((M, cy - 22, M + 44, cy + 22), fill=AMBER)
            d.line((M + 12, cy - 5, M + 32, cy - 5), fill=BG, width=5); d.line((M + 12, cy + 6, M + 32, cy + 6), fill=BG, width=5)
            d.text((M + 70, cy - 22), game, font=F("InterDisplay-Bold.otf", 36), fill=TXT)
            f = F("Inter-SemiBold.otf", 28)
            d.text((W - M - tw(d, fav, f), cy - 16), fav, font=f, fill=AMBER)
            d.line((M, y + rh, W - M, y + rh), fill=LINE, width=1)
            y += rh


def R():
    return [
        slide(1, T, K, "Domingo de 5 de 5: los cinco favoritos ganaron, aunque tres sufrieron",
              [Hero("5 de 5", "favoritos de nuestros modelos ganaron. Esperábamos 3.3 (rango de 80%: 2 a 5).", ACC),
               Stats([("0.12", "error de la noche (Brier); moneda = 0.25", ACC),
                      ("13 de 100", "veces ganan los cinco, con nuestras probabilidades", AMBER),
                      ("22 de 40", "desde el 30 de noviembre; esperábamos 23.3", GHOST)])],
              takeaway="Un buen día, igual de explicable que uno malo: un 5 de 5 pasa 13 veces de cada 100.",
              style="cover", title_size=56),
        slide(2, T, "NFL, NBA y Liga MX · domingo 13", "Tres de los cinco se decidieron en el último suspiro",
              [Results2([(True, "49ers 27 · Rams 12", "San Francisco 61%"),
                         (True, "Bills 40 · Packers 37", "Buffalo 58%"),
                         (True, "Celtics 115 · Nets 105", "Boston 78%"),
                         (True, "Spurs 111 · Clippers 106 (TE)", "San Antonio 75%"),
                         (True, "Cruz Azul campeón en penales", "Cruz Azul 62%"),
                         (None, "Bengals 30 · Chiefs 20", "50 y 50: sin favorito")])],
              takeaway="A la derecha, al que le dimos más probabilidad. Buffalo ganó con 24 segundos por jugar; San Antonio, en tiempo extra.",
              title_size=54),
        slide(3, T, "Liga MX · Final del Apertura 2026", "El modelo dibujó la final: campeón, tiempos extra y hasta penales",
              [Hero("62%", "le dimos a Cruz Azul de ser campeón. Lo fue, por el camino más largo.", ACC, maxsize=260),
               Stats([("22%", "dimos a que hubiera tiempos extra (Chivas 1-0 a los 90): pasó", AMBER),
                      ("1 de 10", "veces se definía en penales: pasó (5-4)", AMBER),
                      ("3-3", "global tras el 2-1 de Chivas en la vuelta", GHOST)])],
              takeaway="Castillo (50'), Paradela (91') y Alvarado (107'). Gudiño figura. Cruz Azul, bicampeón.",
              title_size=54),
        slide(4, T, "Lo que probamos", "Se cumplió el rango; lo «raro» también pasa",
              [Tests([(True, "Entre 2 y 5 aciertos (80% de las veces)", "Fueron 5: el techo del rango.", "Poisson-binomial"),
                      (True, "Buffalo, con 58%, gana un partido cerrado", "Ganó por 3 tras ir 30-13 abajo.", "P(se decide por 8 o menos) = 43%"),
                      (None, "Final a penales: 1 de cada 10", "Pasó. Lo poco probable no es imposible.", "P = 0.10"),
                      (False, "Kansas City, mejor defensa (15.5 permitidos)", "Permitió 30 y cometió 14 castigos.", "z = −1.86 antes del partido")])],
              takeaway="Una noche no valida un modelo. Muchas noches, sí. Por eso las contamos todas.",
              title_size=60),
        slide(5, T, "Calibración · 40 probabilidades · 30 nov al 13 dic", "Cuando dimos 60% o más, acertamos 11 de 14",
              [Table(("Dijimos", "Pasó"),
                     [("Menos de 50% (7 casos)", "43%", "43%"),
                      ("De 50 a 59% (19 casos)", "56%", "42%"),
                      ("60% o más (14 casos)", "69%", "79%")], colors=[GHOST, ACC]),
               Stats([("22 de 40", "aciertos; esperábamos 23.3 (80%: 19–27)", AMBER),
                      ("0.222", "error promedio; esperado 0.233, moneda 0.25", ACC)])],
              takeaway="¿Los Lakers sin Dončić aguantan hoy a unos Pelicans que jugaron anoche?",
              style="end", method=METHOD, title_size=54),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
