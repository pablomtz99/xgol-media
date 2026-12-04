"""xGol — Resumen del jueves 3 dic: 3 probabilidades fijadas ANTES (portadas_1202 ideas 1 y 3; portadas_1203 idea 1). Cálculo: studio/models/resumen_1204.py.
Chiefs 17-10 Rams (ESPN; therams.com). Cavaliers 116-104 Bulls (AP/CBS Chicago). Monterrey 0-0 Chivas (El Financiero, 24 Horas, SDP Noticias).
1 de 3 (esperados 1.49; P(≤1) = 0.50). Brier 0.191 (esperado 0.243). Semana lun–jue 5 de 10 (esperados 5.29), Brier 0.229 vs 0.242, MC P(≥obs) = 0.65.
Chivas avanza tras 0-0: 75.7% (80%: 65–84) vs 68.1% antes de la ida (models/ideas_1204.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1204")
K = "Resumen · NFL, NBA y Liga MX · Jueves 3 de diciembre"
METHOD = ("Método: probabilidades fijadas antes de cada partido. NFL: nuestro modelo NFL v0 (margen = 0.5 × diferencia de puntos por jugada × 61.6 + 1.5 de localía; σ = 13.5). "
          "NBA: nuestro modelo NBA v1 simplificado (diferencial 2026-27 mezclado con el nivel 2025-26, local +2, σ = 14.7). Futbol: modelo xGol Liga MX v0 (diferencia de goles ajustada, Poisson, localía; serie simulada con regla de mejor lugar). "
          "Error (Brier) = (probabilidad − resultado)²; menos es mejor; una moneda da 0.25. Datos: nflverse (CC-BY 4.0). Resultados: ESPN, therams.com, AP/CBS Chicago, El Financiero, 24 Horas. "
          "Análisis independiente, no afiliado a la NFL, la NBA, la Liga MX ni a los equipos. No es recomendación de apuesta.")


def R():
    T = 6
    return [
        slide(1, T, K, "1 de 3 el jueves. Aun así, el error de la noche fue mejor que tirar una moneda",
              [Results([(True, "Cavaliers 116 · Bulls 104", "Cleveland 60%"),
                        (False, "Chiefs 17 · Rams 10", "Rams 51%"),
                        (False, "Monterrey 0 · Chivas 0", "Monterrey 39%")]),
               Stats([("1 de 3", "aciertos; esperábamos 1.5 (1 o menos pasa 1 de cada 2 noches)", AMBER),
                      ("0.19", "error de la noche (Brier); moneda = 0.25", ACC)])],
              takeaway="Lo publicamos ganemos o perdamos. Porcentaje = lo que le dimos a nuestro favorito antes del partido.",
              style="cover", title_size=50),
        slide(2, T, "NBA · Cavaliers en Bulls · Cómo se ganó", "Chicago perdió el balón 20 veces. Cleveland cerró el último cuarto 21-9",
              [Table(("Cleveland", "Chicago"),
                     [("Pérdidas de balón", "12", "20"),
                      ("Medio tiempo", "58", "54"),
                      ("Tras 3 cuartos", "85", "78"),
                      ("Último cuarto", "21", "9"),
                      ("Máximo anotador", "22", "17")], colors=[ACC, GHOST]),
               Stats([("60%", "le dimos a Cleveland antes del partido", ACC),
                      ("+3.5 → +12", "margen que esperábamos → margen final", ACC),
                      ("10", "partidos sin Mobley; Harden sí jugó", GHOST)])],
              takeaway="Allen y Mitchell, 22 cada uno. Chicago llegaba con 4 victorias seguidas. Avisamos: una racha así sale 22 de cada 100 veces aunque no sea 'caliente'.",
              title_size=46),
        slide(3, T, "NFL · Chiefs en Rams · Cómo se ganó", "Le dimos 51% a Los Ángeles. Kansas City ganó por 7 sin que capturaran a Mahomes",
              [Table(("Mahomes (KC)", "Stafford (LA)"),
                     [("Pases completos", "28/43", "14/22"),
                      ("Yardas por pase", "315", "126"),
                      ("Pases de anotación", "0", "1"),
                      ("Intercepciones", "2", "0"),
                      ("Capturas recibidas", "0", "2")], colors=[ACC, GHOST]),
               Stats([("29 de 100", "veces ganaba Kansas City por 7 o más con nuestro modelo", AMBER),
                      ("107", "yardas por tierra de Corum (LA)", GHOST),
                      ("9-3", "Kansas City, solo en el 1.er lugar del Oeste", ACC)])],
              takeaway="El 2 dic fijamos: si Kansas City ganaba el jueves, se llevaba el Oeste 76 de cada 100 veces. Ya ganó.",
              title_size=46),
        slide(4, T, "Liga MX · Semifinal ida · Monterrey 0-0 Chivas", "0-0 en el BBVA. Chivas pasa de 68 a 76 de cada 100",
              [Stats([("24%", "le dimos al empate (Monterrey 39%, Chivas 37%)", AMBER),
                      ("5 de 100", "veces salía exactamente 0-0 en la ida", GHOST),
                      ("76%", "avanza Chivas (80%: 65–84%)", ACC)]),
               Bullets(["Vuelta: domingo 6 dic, 20:00 CDMX, Estadio Akron.",
                        "Empate global → avanza Chivas, superlíder del torneo.",
                        "A Monterrey solo le sirve ganar: lo hace 24 de cada 100 veces.",
                        "Chivas: 15 goles recibidos en 17 jornadas, la mejor defensa."])],
              takeaway="El empate es el mejor resultado para quien tiene la ventaja de la tabla. Monterrey ahora necesita ganar en Guadalajara.",
              title_size=50),
        slide(5, T, "Lo que probamos", "Una noche floja no cambia la semana: 5 de 10, justo lo esperado",
              [Tests([(True, "1 de 3 está dentro de lo normal",
                       "Nuestros tres favoritos tenían 39%, 51% y 60%. Con eso, 1 acierto o menos pasa 1 de cada 2 noches.",
                       "suma de probabilidades (Poisson-binomial) · P(≤1) = 0.50 · n = 3"),
                      (True, "El error premia la cautela",
                       "Fallamos dos, pero con probabilidades cerca de 50%: el error de la noche (0.19) quedó bajo el de una moneda.",
                       "Brier 0.191 · esperado 0.243 · moneda 0.25"),
                      (True, "Calibrados en la semana",
                       "Lunes a jueves: 5 de 10 con 5.3 esperados. Error 0.23 vs 0.24 esperado.",
                       "Brier 0.229 · Monte Carlo 400,000 semanas: P(≥ obs) = 0.65 · n = 10")])],
              takeaway="Con 10 partidos, ningún resultado dice mucho solo. Por eso lo medimos todos los días.",
              title_size=48),
        slide(6, T, "Lo que aprendimos", "Lo que pasó el jueves, en 4 puntos",
              [Bullets(["1 de 3: esperábamos 1.5. Error 0.19 (moneda 0.25).",
                        "Cleveland (60%) ganó por 12 aun sin Mobley.",
                        "Kansas City ganó en Los Ángeles: le dábamos 49%.",
                        "0-0 en Monterrey: Chivas avanza 76 de cada 100."])],
              takeaway="¿Chivas cierra la serie en el Akron o Rayados le da la vuelta?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
