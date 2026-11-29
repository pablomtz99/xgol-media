"""xGol — Resumen del sábado 28 nov: 5 probabilidades fijadas ANTES (portadas_1126 idea 4, portadas_1127 idea 4, portadas_1128 ideas 2 y 3; no publicadas).
Cálculo: studio/models/resumen_1129.py. 3 de 5 (esperados 3.69; P(≤3) = 0.39). Brier 0.314 (esperado 0.179; P(≥obs) = 0.12). Semana jue–sáb 6 de 12 (esp. 7.53; P(≤6) = 0.26).
Resultados: Prensa Libre, Telemundo, C5N (Palmeiras 1-0); ESPN, News9 (MIL 119-111 OKC); ESPN, AP vía ABC News (HOU 131-93 PHI);
Reuters vía Yahoo, El Imparcial, El Tiempo (Atlas 2-2 Toluca); Reuters vía Yahoo, La Jornada San Luis (América 0-2 Monterrey)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1129")
K = "Resumen · NBA, Libertadores y Liga MX · Sábado 28 de noviembre"
METHOD = ("Método: probabilidades fijadas antes de cada partido. NBA: Modelo NBA v1 (calidad por diferencial ajustado por rival + 90% del nivel 2025-26, localía +2, "
          "segunda noche seguida −2.1, σ = 14.7). Libertadores: modelo xGol Copa v0 (goles de la campaña encogidos al promedio, Poisson, tiempo extra y penales 50/50). "
          "Liga MX: modelo xGol Liga MX v0 (diferencia de goles encogida, Poisson, 400,000 simulaciones de la vuelta con el marcador de la ida). Error (Brier) = (probabilidad − resultado)²; "
          "una moneda da 0.25. p = qué tan probable es un resultado así por azar si nuestras probabilidades fueran correctas. Resultados: ESPN, AP, Reuters, Prensa Libre, C5N. "
          "Análisis independiente, no afiliado a ninguna liga. No es recomendación de apuesta.")


def R():
    T = 6
    return [
        slide(1, T, K, "Sábado de 3 de 5: dos favoritos fuertes cayeron la misma noche",
              [Results([(True, "Palmeiras 1 · Estudiantes 0", "Palmeiras campeón 51%"),
                        (True, "Rockets 131 · 76ers 93", "Houston 75%"),
                        (True, "Toluca avanza · global 4-2", "Toluca 85%"),
                        (False, "Bucks 119 · Thunder 111", "Oklahoma City 81%"),
                        (False, "Monterrey avanza · global 2-0", "América 77%")]),
               Stats([("3 de 5", "aciertos; esperábamos 3.7", AMBER),
                      ("1 en 22", "noches en que fallan Thunder y América a la vez", NEG),
                      ("0.31", "error de la noche (una moneda da 0.25)", NEG)])],
              takeaway="Porcentaje = lo que le dimos a nuestro favorito antes del partido. Salió peor que una moneda y lo publicamos igual.",
              style="cover", title_size=54),
        slide(2, T, "NBA · Thunder en Bucks · La sorpresa de la noche", "Al Thunder le dimos 81%. Un equipo de 2-18 se lo ganó en la línea de tiros libres",
              [Table(("Thunder", "Bucks"),
                     [("Puntos", "111", "119"),
                      ("Tiros libres", "5 de 9", "19 de 27"),
                      ("Rebotes", "42", "51"),
                      ("Triples", "18 de 43", "16 de 44"),
                      ("Tercer cuarto", "18", "34")], colors=[NEG, ACC]),
               Stats([("81%", "a Oklahoma City (80%: 71–88%)", NEG),
                      ("34", "puntos de Gilgeous-Alexander", AMBER),
                      ("30 y 13", "puntos y rebotes de Kel'el Ware, su récord", ACC)])],
              takeaway="Oklahoma City metió más triples, pero perdió por 14 la batalla de tiros libres y por 9 la de rebotes. Cuarta derrota seguida: 10-10. Milwaukee, 3-18.",
              title_size=46),
        slide(3, T, "NBA · 76ers en Rockets", "A Houston le dimos 75% y ganó por 38: Filadelfia llegó sin LeBron, Embiid ni Brown",
              [Table(("76ers", "Rockets"),
                     [("Puntos", "93", "131"),
                      ("Tiros de campo", "43%", "59%"),
                      ("Triples", "9 de 34", "17 de 35"),
                      ("Asistencias", "23", "36"),
                      ("Pérdidas", "11", "7")], colors=[NEG, ACC]),
               Stats([("75%", "a Houston (80%: 65–84%)", ACC),
                      ("21 y 20", "puntos de Şengün y Amen Thompson", ACC),
                      ("10-1", "Houston en casa; queda 15-5", ACC)])],
              takeaway="El modelo no veía las tres bajas; aun así ya tenía a Houston claro. Filadelfia, 16-5: su récord sigue por encima de sus puntos.",
              title_size=46),
        slide(4, T, "Futbol · Final de la Libertadores y vueltas de la Liga MX", "Palmeiras campeón en una final a cara o cruz; en casa del América, el 77% se cayó",
              [Table(("Lo que dimos", "Resultado"),
                     [("Palmeiras campeón (Montevideo)", "51%", "1-0"),
                      ("Toluca avanza (ida 2-0)", "85%", "2-2"),
                      ("América avanza (ida 0-0)", "77%", "0-2")], colors=[MUTED, TXT]),
               Stats([("52'", "gol de Ramón Sosa; 4.ª Libertadores de Palmeiras", ACC),
                      ("2 penales", "para Monterrey: Orellano y Đurđević", NEG),
                      ("90+5'", "Helinho cerró la serie de Toluca: 3 goles en la eliminatoria", ACC)])],
              takeaway="Le dimos a Palmeiras 51%: acertamos el lado, pero era casi una moneda. Semifinales: Toluca y Monterrey ya esperan; Chivas–Pachuca y Cruz Azul–León, hoy.",
              title_size=46),
        slide(5, T, "Lo que probamos · Calibración", "Un mal sábado no basta para decir que el modelo falla",
              [Tests([(True, "3 de 5 cabe en el azar",
                       "Esperábamos 3.7. Así o peor pasa 39 de cada 100 noches.",
                       "P(≤3 de 5) = 0.393 · n = 5"),
                      (None, "El error de la noche fue alto",
                       "0.31 vs 0.18 esperado: pasa 12 de cada 100 noches.",
                       "Brier 0.314 · Monte Carlo 400,000 · P(≥ obs) = 0.116"),
                      (True, "Semana jue–sáb: 6 de 12, dentro de lo normal",
                       "Esperábamos 7.5. Así o peor pasa 26 de cada 100 veces.",
                       "P(≤6 de 12) = 0.256 · probabilidades fijadas antes"),
                      (False, "«El Thunder solo tenía mala suerte»",
                       "10-10, y sus puntos dicen 11-9: su nivel real bajó.",
                       "con el 78% de 2025-26: P(≤10 de 20) = 0.005 · Pitágoras 11.3 de 20")])],
              takeaway="El Thunder obliga a revisar cuánto pesa la temporada pasada.",
              title_size=44),
        slide(6, T, "Lo que aprendimos", "Bajas, tiros libres y penales: lo que no ve un modelo de marcadores",
              [Bullets(["3 de 5; esperábamos 3.7. Error 0.31: noche mala, cabe en el azar (p = 0.12).",
                        "Thunder: 7 bajas y 4 derrotas seguidas. Revisamos el peso de 2025-26.",
                        "Houston y Toluca, como se esperaba; Palmeiras, en una final pareja.",
                        "América, fuera en casa con dos penales en contra."])],
              takeaway="¿El Thunder de 10-10 es crisis pasajera o el campeón ya no existe?",
              style="end", method=METHOD, title_size=54),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
