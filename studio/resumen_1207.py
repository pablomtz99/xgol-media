"""xGol — Resumen del domingo 6 dic: 6 probabilidades fijadas ANTES (portadas_1205 ideas 1–4; portadas_1206 idea 2; portadas_1204 idea 1). Cálculo: studio/models/resumen_1207.py.
Bears 27-9 Jaguars (Jaguars.com); Steelers 13-10 Texans (Fox Sports); Broncos 41-10 Dolphins (theScore); Tottenham 1-1 Arsenal (VAVEL, Khelnow); Atlético 5-6 Betis (Fox Sports, ESPN Deportes);
Chivas 1-1 Monterrey, global 1-1, avanza Chivas (La Jornada Zacatecas, El Financiero).
3 de 6 (esperados 3.5; P(≤3) = 0.50). Brier noche 0.203 (esperado 0.230). Semana lun–dom 10 de 22 (esperados 12.2; P(≤10) = 0.23), Brier 0.222 vs 0.237, MC P(≥obs) = 0.73. Tramo ≥60%: 4 de 5."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
from resumen_1105 import Results

OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/res1207")
K = "Resumen · NFL, Premier, LaLiga y Liga MX · Domingo 6 de diciembre"
METHOD = ("Método: probabilidades fijadas del 2 al 6 dic, antes de cada partido. NFL: nuestro modelo NFL v0 (margen = 0.5 × diferencia de puntos que suma cada jugada × 61.6 + 1.5 de localía; "
          "probabilidad = Φ(margen / 13.5); margen esperado = 13.5 × Φ⁻¹(probabilidad)). Futbol: modelos xGol Europa v0 y Liga MX v0 (goles Poisson por equipo; en Liga MX, serie con la ida y desempate por posición). "
          "Error (Brier) = (probabilidad − resultado)²; menos es mejor; una moneda da 0.25. Suma de aciertos: Poisson-binomial; Monte Carlo 400,000 semanas. "
          "Resultados: Jaguars.com, Fox Sports, theScore, VAVEL, Khelnow, ESPN Deportes, La Jornada Zacatecas, El Financiero. Datos NFL: nflverse (CC-BY 4.0). "
          "Análisis independiente, no afiliado a la NFL, la Premier League, LaLiga, la Liga MX ni a los clubes. No es recomendación de apuesta.")


def R():
    T = 9
    return [
        slide(1, T, K, "3 de 6 el domingo, con un error menor que el de una moneda",
              [Results([(False, "Bears 27 · Jaguars 9", "Jacksonville 59%"),
                        (True, "Steelers 13 · Texans 10", "Pittsburgh 52%"),
                        (True, "Broncos 41 · Dolphins 10", "Denver 66%"),
                        (False, "Tottenham 1 · Arsenal 1", "Arsenal 38%"),
                        (False, "Atlético 5 · Betis 6", "Atlético 57%"),
                        (True, "Chivas 1 · Monterrey 1", "Chivas avanza 76%")]),
               Stats([("3 de 6", "aciertos; esperábamos 3.5", AMBER),
                      ("0.20", "error de la noche (Brier); moneda = 0.25", ACC)])],
              takeaway="Lo publicamos ganemos o perdamos. Porcentaje = lo que le dimos a nuestro favorito antes del partido.",
              style="cover", title_size=48),
        slide(2, T, "NFL · Jaguars en Bears · Qué pasó", "Jacksonville ganaba 9-0. Cuatro pérdidas de balón después, perdió 27-9",
              [Table(("Jaguars", "Bears"),
                     [("Marcador en el 2.º cuarto", "9", "0"),
                      ("Medio tiempo", "9", "10"),
                      ("Pérdidas de balón", "4", "0"),
                      ("Intercepciones lanzadas", "3", "0"),
                      ("Final", "9", "27")], colors=[GHOST, ACC]),
               Stats([("59%", "le dimos a Jacksonville antes del partido", NEG),
                      ("+3 → −18", "margen que esperábamos → margen final", NEG),
                      ("6 de 100", "veces esperábamos una derrota así o peor", AMBER)])],
              takeaway="Lawrence lanzó 3 intercepciones en las 4 primeras series de la 2.ª mitad. Odunze: 129 yardas y 2 touchdowns. Chicago, 10-2.",
              title_size=46),
        slide(3, T, "NFL · Texans en Steelers · Qué pasó", "Lo vimos como volado y fue volado: Pittsburgh por 3, con gol de campo al final",
              [Table(("Texans", "Steelers"),
                     [("Yardas totales", "287", "350"),
                      ("Yardas por jugada", "4.9", "6.1"),
                      ("Pérdidas de balón", "1", "1"),
                      ("Final", "10", "13")], colors=[GHOST, ACC]),
               Stats([("52%", "le dimos a Pittsburgh (80%: 41–63%)", ACC),
                      ("+0.5 → +3", "margen que esperábamos → margen final", ACC),
                      ("286", "yardas de pase de Rudolph, ya sin Rodgers (20 de 29)", GHOST)])],
              takeaway="Con solo 20 pases de Rudolph no sabíamos si cambiaba algo. Esta vez sumó 9.9 yardas por pase. Pittsburgh, 8-4.",
              title_size=44),
        slide(4, T, "NFL · Dolphins en Broncos · Qué pasó", "Denver ganó por 31 y no despejó ni una vez",
              [Table(("Dolphins", "Broncos"),
                     [("Medio tiempo", "3", "20"),
                      ("Yardas totales", "177", "397"),
                      ("Primeros intentos", "13", "28"),
                      ("Tercera oportunidad", "1/10", "9/13"),
                      ("Final", "10", "41")], colors=[GHOST, ACC]),
               Stats([("66%", "le dimos a Denver (80%: 59–73%)", ACC),
                      ("+5.6 → +31", "margen que esperábamos → margen final", ACC),
                      ("23 de 27", "pases completos de Bo Nix, 258 yardas y 3 touchdowns", GHOST)])],
              takeaway="Denver llegaba 6-0 en partidos cerrados y esta vez no hizo falta: 20-3 al medio. Va 9-3.",
              title_size=50),
        slide(5, T, "Premier League · Tottenham vs Arsenal · Qué pasó", "El empate, el resultado al que le dimos 1 de cada 4, llegó al 74'",
              [Table(("Tottenham", "Arsenal"),
                     [("Medio tiempo", "1", "0"),
                      ("Pases", "162", "289"),
                      ("Precisión de pase", "82%", "92%"),
                      ("Final", "1", "1")], colors=[GHOST, ACC]),
               Stats([("36 · 26 · 38", "Tottenham · empate · Arsenal, nuestro reparto", GHOST),
                      ("0.83", "error del partido; repartir parejo da 0.67", NEG),
                      ("6", "derbis seguidos sin perder para Arsenal", AMBER)])],
              takeaway="Kudus abrió de chilena al 37'; Gabriel empató de cabeza al 74' tras balón parado de Rice.",
              title_size=46),
        slide(6, T, "LaLiga · Atlético vs Betis · Qué pasó", "11 goles en el Metropolitano. Betis ganó 6-5 en la última jugada",
              [Table(("Atlético", "Betis"),
                     [("Medio tiempo", "2", "1"),
                      ("Goles del 46' al 55'", "0", "3"),
                      ("Goles del 64' al 81'", "3", "0"),
                      ("Final", "5", "6")], colors=[GHOST, ACC]),
               Stats([("57%", "le dimos al Atlético; a Betis, 22% (1 de cada 4.6)", NEG),
                      ("0.93", "goles recibidos por partido del Atlético antes del domingo", AMBER),
                      ("90+9'", "gol de Ezzalzouli, su segundo, para el 6-5", ACC)])],
              takeaway="El Atlético ganaba 2-0, perdía 2-4, se puso 5-4... y Parrott (86') y Ezzalzouli lo dejaron sin nada.",
              title_size=50),
        slide(7, T, "Liga MX · Semifinal de vuelta · Chivas vs Monterrey", "Al líder le bastaba el empate. Empató 1-1 y va a la final contra Cruz Azul",
              [Table(("Chivas", "Monterrey"),
                     [("Ida (en Monterrey)", "0", "0"),
                      ("Vuelta (Estadio Akron)", "1", "1"),
                      ("Global", "1", "1"),
                      ("Goles recibidos, fase regular", "15", "25")], colors=[ACC, GHOST]),
               Stats([("76%", "le dimos a Chivas de avanzar (80%: 65–84%)", ACC),
                      ("1.º", "lugar en la tabla: el empate global le bastaba", GHOST),
                      ("0.06", "error del pronóstico; moneda = 0.25", ACC)])],
              takeaway="Final del Apertura: Chivas, la mejor defensa (15 recibidos), contra los 37 goles de Cruz Azul. Ida el jueves, vuelta el domingo en el Akron.",
              title_size=44),
        slide(8, T, "Lo que probamos", "Semana de 10 de 22, pero con un error menor del esperado",
              [Tests([(True, "3 de 6 era lo normal",
                       "Con estas probabilidades, 3 o menos aciertos pasa 50 de cada 100 domingos.",
                       "Poisson-binomial · esperados 3.47 · n = 6"),
                      (True, "Los favoritos claros cumplieron",
                       "Cuando dimos 60% o más esta semana, acertamos 4 de 5 (esperábamos 69%).",
                       "tramo ≥ 60% · prob. media 0.694 · n = 5"),
                      (True, "La semana sigue calibrada",
                       "Error 0.222 vs 0.237 esperado. Un error así o peor pasa 73 de cada 100 semanas.",
                       "Brier lun–dom · Monte Carlo 400,000 semanas: P(≥ obs) = 0.73 · n = 22")])],
              takeaway="Chicago por 18 y Denver por 31: márgenes que pasan 3–6 de cada 100 partidos. El rango importa tanto como el número.",
              title_size=46),
        slide(9, T, "Lo que aprendimos", "El domingo, en 4 puntos",
              [Bullets(["3 de 6 (3.5 esperados). Error 0.20.",
                        "Chicago castigó 4 pérdidas: 27-9.",
                        "Denver por 31; Pittsburgh por 3.",
                        "Betis 6-5 al 90+9'; Chivas, a la final."])],
              takeaway="Semana completa: 10 de 22 con 12.2 esperados. ¿Chivas o Cruz Azul? La final, este jueves y domingo.",
              style="end", method=METHOD, title_size=58),
    ]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, im in enumerate(R(), 1):
        im.save(f"{OUT}/{i:02d}.png")
    print("ok", OUT)
