"""xGol — Resumen del sábado 5 dic: 4 probabilidades fijadas ANTES (portadas_1204 ideas 2, 3 y 4; portadas_1203 idea 4). Cálculo: studio/models/resumen_1206.py.
Celtics 117-103 Pistons; Grizzlies 102-88 Trail Blazers (NBA.com, Field Level Media, AP); Chelsea 3-0 Liverpool (Fox Sports); Cruz Azul 2-0 Toluca, global 3-2 (ESPN, El Financiero, La Razón).
0 de 4 (esperados 2.11; P(0 de 4) = 0.05). Brier noche 0.283 (esperado 0.244). Semana lun–sáb 7 de 16 (esperados 8.7), Brier 0.229 vs 0.239, MC P(≥obs) = 0.63."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1206")
K = "Resumen · Copa NBA, Premier y Liga MX · Sábado 5 de diciembre"
METHOD = ("Método: probabilidades fijadas el 3 y 4 dic, antes de cada partido. NBA: nuestro modelo NBA v1 simplificado (diferencial 2026-27 mezclado con el nivel 2025-26, local +2, σ = 14.7; "
          "margen esperado = 14.7 × Φ⁻¹(probabilidad)). Futbol: modelos xGol Europa v0 y Liga MX v0 (goles Poisson por equipo; en Liga MX, serie con la ida y desempate por posición). Error (Brier) = (probabilidad − resultado)²; menos es mejor; una moneda da 0.25. "
          "Suma de aciertos: Poisson-binomial; Monte Carlo 400,000 semanas. Resultados: NBA.com, Field Level Media, AP, Fox Sports, ESPN, El Financiero, La Razón. "
          "Análisis independiente, no afiliado a la NBA, la Premier League, la Liga MX ni a los clubes. No es recomendación de apuesta.")


def R():
    T = 7
    return [
        slide(1, T, K, "0 de 4 el sábado: nuestros cuatro favoritos perdieron",
              [Results([(False, "Celtics 117 · Pistons 103", "Detroit 54%"),
                        (False, "Grizzlies 102 · Blazers 88", "Portland 61%"),
                        (False, "Chelsea 3 · Liverpool 0", "Liverpool 40%"),
                        (False, "Cruz Azul 2 · Toluca 0", "Toluca avanza 56%")]),
               Stats([("0 de 4", "aciertos; esperábamos 2.1 (0 de 4 pasa 5 de cada 100 noches)", NEG),
                      ("0.28", "error de la noche (Brier); moneda = 0.25", NEG)])],
              takeaway="Lo publicamos ganemos o perdamos. Porcentaje = lo que le dimos a nuestro favorito el 3 o 4 dic, antes del partido.",
              style="cover", title_size=48),
        slide(2, T, "Copa NBA · Celtics en Pistons · Qué pasó", "Detroit ganaba por 8 al medio. Boston ganó la 2.ª mitad 66-44",
              [Table(("Boston", "Detroit"),
                     [("Medio tiempo", "51", "59"),
                      ("Tras 3 cuartos", "89", "82"),
                      ("Segunda mitad", "66", "44"),
                      ("Final", "117", "103"),
                      ("Máximo anotador", "27", "22")], colors=[ACC, GHOST]),
               Stats([("54%", "le dimos a Detroit, si jugaba Cunningham", NEG),
                      ("40–46%", "nuestro rango sin él: no jugó (6.º partido fuera)", AMBER),
                      ("+1.4 → −14", "margen que esperábamos → margen final", NEG)])],
              takeaway="Tatum 27, Pritchard 23 desde la banca. Ausar Thompson hizo triple-doble (18-13-10). Sin Cunningham ni Duren, Detroit no aguantó.",
              title_size=46),
        slide(3, T, "Copa NBA · Grizzlies en Trail Blazers · Qué pasó", "Memphis metió una racha de 17-0 y Portland tiró 36%",
              [Table(("Memphis", "Portland"),
                     [("Primer cuarto", "19", "23"),
                      ("Medio tiempo", "51", "42"),
                      ("Tras 3 cuartos", "74", "60"),
                      ("Final", "102", "88"),
                      ("Rebotes", "59", "48")], colors=[ACC, GHOST]),
               Stats([("61%", "le dimos a Portland antes del partido", NEG),
                      ("12 de 100", "veces esperábamos que Portland perdiera por 14 o más", AMBER),
                      ("24", "puntos de Cam Spencer desde la banca, 5 triples", ACC)])],
              takeaway="Memphis ya va 11-3 de visita esta temporada. El martes, por fin, juega la semifinal en casa: contra San Antonio.",
              title_size=50),
        slide(4, T, "Premier League · Chelsea vs Liverpool · Qué pasó", "Chelsea ganó 3-0: el resultado al que le dimos 34%",
              [Table(("Chelsea", "Liverpool"),
                     [("Remates", "22", "10"),
                      ("A puerta", "10", "2"),
                      ("Goles esperados (xG)", "2.28", "0.57"),
                      ("Posesión", "53%", "47%")], colors=[ACC, GHOST]),
               Stats([("34 · 25 · 40", "Chelsea · empate · Liverpool, nuestro reparto", GHOST),
                      ("0.66", "error del partido; repartir parejo da 0.67", AMBER),
                      ("60'", "Liverpool se quedó con 10 (Barcola, doble amarilla)", NEG)])],
              takeaway="Caicedo abrió al 17'; Emegha y Estêvão cerraron al 82' y 87'. Liverpool remató 2 veces a puerta en todo el partido.",
              title_size=50),
        slide(5, T, "Liga MX · Semifinal de vuelta · Cruz Azul vs Toluca", "Cruz Azul necesitaba ganar por lo que fuera. Ganó 2-0 y va a la final",
              [Table(("Cruz Azul", "Toluca"),
                     [("Ida (en Toluca)", "1", "2"),
                      ("Vuelta (Estadio Banorte)", "2", "0"),
                      ("Global", "3", "2"),
                      ("Goles que esperaba el modelo", "1.65", "1.37")], colors=[ACC, GHOST]),
               Stats([("56%", "le dimos a Toluca de avanzar con su plantel titular", NEG),
                      ("44%", "le dimos a Cruz Azul de ganar la vuelta: le bastaba", AMBER),
                      ("23 de 100", "veces esperábamos que la ganara por 2 o más", AMBER)])],
              takeaway="Gabriel Fernández (56') y Paradela (67') le dieron la vuelta. Empate global también le servía a Cruz Azul por su mejor posición. Final: 10 y 13 de diciembre.",
              title_size=46),
        slide(6, T, "Lo que probamos", "Una noche muy mala, una semana todavía normal: 7 de 16 con 8.7 esperados",
              [Tests([(False, "0 de 4 no estaba en el guion",
                       "Con 54%, 61%, 40% y 56%, fallar los cuatro pasa 5 de cada 100 noches. Raro, no imposible.",
                       "producto de (1 − p) · P = 0.048 · n = 4"),
                      (False, "Las derrotas fueron amplias",
                       "Detroit y Portland perdieron por 14; esperábamos +1.4 y +3.9. Cada una pasa 12–16 de cada 100.",
                       "z = −1.05 y −1.22 · σ = 14.7"),
                      (True, "La semana sigue calibrada",
                       "Error 0.229 vs 0.239 esperado. Un resultado así o peor pasa 63 de cada 100 semanas.",
                       "Brier lun–sáb · Monte Carlo 400,000 semanas: P(≥ obs) = 0.63 · n = 16")])],
              takeaway="Lección: la baja de Cunningham ya estaba en nuestro rango (40–46%). Cuando hay duda, el número del día debe ser el de sin él.",
              title_size=46),
        slide(7, T, "Lo que aprendimos", "Lo que pasó el sábado, en 4 puntos",
              [Bullets(["0 de 4: esperábamos 2.1. Error 0.28 (moneda 0.25).",
                        "Boston remontó con una 2.ª mitad de 66-44.",
                        "Memphis: racha de 17-0; Chelsea: 22 remates.",
                        "Cruz Azul, a la final. Semana: 7 de 16 (8.7 esperados)."])],
              takeaway="Copa NBA: Boston en Atlanta y San Antonio en Memphis, el martes. Liga MX: ¿Chivas o Monterrey contra Cruz Azul?",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
