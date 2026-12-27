"""xGol — Resumen del sábado 26 dic: 4 probabilidades fijadas ANTES (portadas_1225): CIN 61% en IND, MIN 57% vs WAS, Newcastle–City 37.5/25.1/37.4 (volado),
Fulham–Brighton BHA 59%. OJO: se propusieron, no se publicaron en Instagram. Cálculo: models/ideas_1227.py.
Resultados: CIN 41-23 IND y WAS 17-10 MIN (nflverse games.csv + pbp: IND 5 pérdidas, CIN 0; WAS 0, MIN 2); Newcastle 1-2 City (TUDN, theScore 98425:
Haaland 17', Murphy 41', Doku 44'); Fulham 0-4 Brighton (Sports Mole; cuadra con la tabla TUDN/ESPN/Legz: BHA 36-11).
Con favorito: 2 de 3 (esperados 1.77). Brier NFL 0.238; Premier 3 vías 0.42 (reparto parejo 0.67). NFL v0 fuera de muestra: 129 de 196, calibración p = 0.27."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1227")
K = "Resumen · Sábado 26 de diciembre"
T = 5
METHOD = ("Método: probabilidades fijadas el 25 de diciembre, antes de los partidos. Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) "
          "× 61.6 + 1.5; P = Φ(margen/13.5). Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30. "
          "Error (Brier) = (probabilidad − resultado)²; moneda = 0.25; en futbol, 3 resultados (reparto parejo = 0.67). Calibración: ji cuadrada por tramos. "
          "Datos: nflverse (CC-BY 4.0), TUDN, theScore, Sports Mole. Análisis independiente, no afiliado a la NFL, la Premier League ni a los equipos. No es recomendación de apuesta.")


def R():
    return [
        slide(1, T, K, "Sábado: 2 de 3 con favorito, y el volado se lo llevó City",
              [Hero("2 de 3", "Esperábamos 1.8 aciertos. Fallamos con Minnesota; Newcastle–City era 37% contra 37%.", ACC),
               Stats([("0.238", "error NFL de la noche (Brier); una moneda da 0.25", AMBER),
                      ("0.42", "error en Premier (3 resultados); repartir parejo da 0.67", ACC),
                      ("129 de 196", "NFL 2026, siempre con datos previos (66%)", GHOST)])],
              takeaway="El número se fija antes y se revisa después, ganemos o perdamos.",
              style="cover", title_size=54),
        slide(2, T, "NFL · sábado 26 de diciembre · 2 partidos", "Cincinnati arrasó; Minnesota se quedó en 10 puntos",
              [Results([(True, "Bengals 41 · Colts 23", "Cincinnati 61%"),
                        (False, "Commanders 17 · Vikings 10", "Minnesota 57%")]),
               Stats([("5 a 0", "pérdidas de balón: Indianápolis contra Cincinnati", ACC),
                      ("0 a 2", "pérdidas: Washington contra Minnesota", NEG),
                      ("−0.08", "puntos por jugada de Minnesota (liga ≈ 0)", AMBER)])],
              takeaway="Washington volvió a ganar el duelo de pérdidas. Un partido no cambia la prueba: con 32 equipos, ese margen casi no se repite (r = 0.16).",
              title_size=50),
        slide(3, T, "Premier League · sábado 26 de diciembre · jornada 17", "Brighton goleó como esperábamos; City rompió el empate antes del descanso",
              [Results([(True, "Fulham 0 · Brighton 4", "Brighton 59%"),
                        (False, "Newcastle 1 · Man City 2", "volado: City 37%")]),
               Stats([("+25", "diferencia de goles de Brighton: la mejor de la liga", ACC),
                      ("11 en 17", "goles recibidos por Brighton", ACC),
                      ("44'", "gol de Doku que decidió en Newcastle", GHOST)])],
              takeaway="En Newcastle, Haaland abrió (17'), Murphy empató (41') y Doku lo resolvió (44'). Un volado también tiene ganador.",
              title_size=46),
        slide(4, T, "Lo que probamos", "Las pruebas aguantan; Washington nos ganó el partido",
              [HBars([("50–60%: dijimos", 55, GHOST), ("50–60%: pasó", 65, ACC), ("70%+: dijimos", 76, GHOST), ("70%+: pasó", 81, ACC)], 100, "{}%", 300),
               Tests([(True, "Cincinnati sobre Indianápolis", "Le dimos 61%. Ganó por 18 con cero pérdidas.", "error 0.15"),
                      (False, "Minnesota en casa", "Le dimos 57%. Anotó 10 y perdió el balón 2 veces.", "error 0.32"),
                      (True, "Calibración NFL 2026", "Cuando decimos 70% o más, gana el favorito 25 de 31 veces.", "p = 0.27")])],
              title_size=48),
        slide(5, T, "Sábado 26", "Hoy: domingo de NFL y Premier. Después lo revisamos aquí",
              [Bullets(["2 de 3 con favorito; esperábamos 1.8.",
                        "Fallamos en Minnesota (57%): Washington ganó 17-10 sin perder el balón.",
                        "Newcastle–City era volado (37% y 37%); ganó City 2-1.",
                        "NFL 2026: 129 de 196 con datos previos y bien calibrados (p = 0.27)."])],
              takeaway="¿Qué resultado del sábado te sorprendió más?",
              style="end", method=METHOD, title_size=46),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png"); im.convert("RGB").save(f"{OUT}/{i:02d}.jpg", quality=92)
    print("ok", OUT)
