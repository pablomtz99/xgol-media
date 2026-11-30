"""xGol — Resumen del domingo 29 nov: 6 probabilidades fijadas ANTES (portadas_1127 ideas 1-3, portadas_1128 idea 1, portadas_1129 idea 2; ligamx_semis_1129.py).
Cálculo: studio/models/resumen_1130.py. 2 de 6 (esperados 3.67; P(≤2) = 0.147). Brier binario 0.195 (esperado 0.183; P(≥obs) = 0.39); futbol 1X2 0.82 (uniforme 0.667).
Semana jue–dom 8 de 18 (esp. 11.2; P(≤8) = 0.084). Spiegelhalter z = 1.5 (p ≈ 0.13).
Resultados: ESPN, NBC Sports (ARS 2-2 MCI); Bundesliga.com, ESPN (BVB 1-2 B04); nflverse (NE 35-10 LAC; SF 20-17 SEA, jugada por jugada);
SI, Claro Sports (Chivas 4-1 Pachuca); La Razón, Excélsior, ESPN (Cruz Azul 2-2 León)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1130")
K = "Resumen · NFL, Premier, Bundesliga y Liga MX · Domingo 29 nov"
METHOD = ("Método: probabilidades fijadas antes de cada partido. NFL: Modelo NFL v0 (EPA neta por jugada, ×0.5 por regresión a la media, localía +1.5, σ = 13.5) "
          "con ajuste por mariscal suplente (EPA por pase encogida al nivel de suplentes 2025). Futbol europeo: modelo xGol Europa v0 (diferencia de goles encogida, Poisson, localía +0.30). "
          "Liga MX: modelo xGol Liga MX v0 (Poisson, 400,000 simulaciones de la vuelta con el marcador de la ida). Error (Brier) = (probabilidad − resultado)²; moneda = 0.25; "
          "en futbol con 3 resultados, uniforme = 0.67. p = qué tan probable es un resultado así por azar si nuestras probabilidades fueran correctas. "
          "Datos: nflverse. Resultados: ESPN, NBC Sports, Bundesliga.com, SI, Claro Sports, La Razón. Análisis independiente, no afiliado a ninguna liga. No es recomendación de apuesta.")


def R():
    T = 6
    return [
        slide(1, T, K, "Domingo de 2 de 6. Lo publicamos igual: así se ve un mal día",
              [Results([(True, "49ers 20 · Seahawks 17", "San Francisco 60%"),
                        (True, "Cruz Azul avanza · global 6-2", "Cruz Azul 99.8%"),
                        (False, "Patriots 35 · Chargers 10", "Los Ángeles 58%"),
                        (False, "Chivas avanza · global 5-3", "Pachuca 53%"),
                        (False, "Arsenal 2 · Man City 2", "Arsenal 47%"),
                        (False, "Dortmund 1 · Leverkusen 2", "Dortmund 49%")]),
               Stats([("2 de 6", "aciertos; esperábamos 3.7", NEG),
                      ("15 de 100", "días salen así o peor por puro azar", AMBER),
                      ("8 de 18", "de jueves a domingo (esperábamos 11)", NEG)])],
              takeaway="Porcentaje = lo que le dimos a nuestro favorito antes del partido. Cuatro de las seis eran casi monedas (47–58%).",
              style="cover", title_size=52),
        slide(2, T, "NFL · Patriots en Chargers · La sorpresa del día", "Con dos suplentes, le dimos 58% a Los Ángeles. DeVito ganó por 25",
              [Table(("Patriots", "Chargers"),
                     [("Puntos", "35", "10"),
                      ("Puntos por jugada (EPA)", "+0.19", "−0.26"),
                      ("Jugadas exitosas", "57%", "35%"),
                      ("Por pase (EPA)", "+0.23", "−0.31"),
                      ("Balones perdidos", "1", "3")], colors=[ACC, NEG]),
               Stats([("42%", "le dimos a New England (80%: 32–52%)", NEG),
                      ("35", "jugadas de pase de Uiagalelei en su 1.er inicio", AMBER),
                      ("+0.45", "puntos por jugada de diferencia", ACC)])],
              takeaway="El ajuste por suplentes movió el lado equivocado: el modelo supuso que DeVito rendiría como un suplente promedio y jugó como titular.",
              title_size=46),
        slide(3, T, "NFL · Seahawks en 49ers", "A San Francisco le dimos 60% sin Purdy. Ganó por 3 con 9 capturas",
              [Table(("Seahawks", "49ers"),
                     [("Puntos", "17", "20"),
                      ("Puntos por jugada (EPA)", "−0.07", "−0.03"),
                      ("Jugadas exitosas", "39%", "40%"),
                      ("Capturas recibidas", "9", "1"),
                      ("Intercepciones", "2", "1")], colors=[NEG, ACC]),
               Stats([("60%", "a San Francisco con Mac Jones (80%: 49–71%)", ACC),
                      ("9", "capturas a Darnold", ACC),
                      ("10-1", "49ers; líderes del Oeste de la NFC", ACC)])],
              takeaway="Casi un empate en puntos por jugada. Lo decidió la presión: nueve veces derribaron a Darnold antes de lanzar.",
              title_size=46),
        slide(4, T, "Futbol · Premier, Bundesliga y Liga MX", "Arsenal mereció ganar por ocasiones; Leverkusen sí fue mejor que Dortmund",
              [Table(("Lo que dimos", "Resultado"),
                     [("Arsenal gana (vs City)", "47%", "2-2"),
                      ("Dortmund gana (vs Leverkusen)", "49%", "1-2"),
                      ("Pachuca avanza (ida 2-1)", "53%", "1-4"),
                      ("Cruz Azul avanza (ida 4-0)", "99.8%", "2-2")], colors=[MUTED, TXT]),
               Stats([("1.90 vs 0.84", "goles esperados Arsenal–City", AMBER),
                      ("0.99 vs 2.69", "goles esperados Dortmund–Leverkusen", NEG),
                      ("4-1", "Chivas remontó; Rangel atajó un penal al 90+7'", ACC)])],
              takeaway="En Liga MX, Chivas remontó la serie con 4 goles. Semifinales: Monterrey–Chivas y Toluca–Cruz Azul, desde el miércoles.",
              title_size=44),
        slide(5, T, "Lo que probamos · Calibración", "Fin de semana malo. ¿Es mala racha o el modelo se descalibró?",
              [Tests([(True, "2 de 6 cabe en el azar",
                       "Esperábamos 3.7. Así o peor pasa 15 de cada 100 días.",
                       "P(≤2 de 6) = 0.147 · n = 6"),
                      (True, "En los partidos de sí o no, el error fue normal",
                       "0.195 vs 0.183 esperado: pasa 39 de cada 100 días.",
                       "Brier 0.195 · Monte Carlo 400,000 · P(≥ obs) = 0.39"),
                      (None, "Jueves a domingo: 8 de 18",
                       "Esperábamos 11.2. Así o peor pasa 8 de cada 100 veces.",
                       "P(≤8 de 18) = 0.084 · Spiegelhalter z = 1.5, p ≈ 0.13"),
                      (False, "«Los favoritos fuertes nunca fallan»",
                       "Con 70% o más, 3 de 5 esta semana (dijimos 84%).",
                       "n = 5: muestra chica; se vigila en el acumulado")])],
              takeaway="Indicio, no prueba: lo revisamos con el acumulado de la temporada, no con una semana.",
              title_size=44),
        slide(6, T, "Lo que aprendimos", "Suplentes, presión y remontadas: lo que un domingo le enseña al modelo",
              [Bullets(["2 de 6; esperábamos 3.7. Pasa 15 de cada 100 días por azar.",
                        "Semana: 8 de 18 (p = 0.08). Indicio a vigilar, no prueba.",
                        "Suplentes NFL: tratarlos como «promedio» falló con DeVito.",
                        "Arsenal mereció más (1.90 vs 0.84 en goles esperados)."])],
              takeaway="¿DeVito es la excepción o subestimamos a los suplentes?",
              style="end", method=METHOD, title_size=52),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
