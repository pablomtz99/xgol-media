"""xGol — portadas de las 4 ideas del 2 dic. Diseño v7. Sin xgol-data (repo no adjunto); nflverse SÍ (pbp 2026 sem 1–12).
1) NFL jue 3 dic 19:15 CDMX, Chiefs (8-3) en Rams (7-4). v0: LA 51.2% (80%: 42–61). KC división 64% (80%: 51–77); gana jue 76%, pierde 53%. KC +105 vs DEN +4 (mismo 8-3).
   KC 8 TD de pase permitidos vs 16.7 esperados (P = 0.015; sobrevive BH de 3). (models/nfl_kc_la_1202.py)
2) NBA mié 2 dic 18:00 CDMX, Grizzlies (15-7, +7.7) en Pistons (13-7, +5.8). v1 simplificado + back-to-back MEM −2.1: DET 70.5% (80%: 60–80); sin Cunningham 58–63%.
   MEM 25-57 en 2025-26 (−5.9) → +7.7: z = 5.11, p = 1.6e-07. (models/nba_mem_det_1202.py)
3) Liga MX semifinal ida jue 3 dic 21:00 CDMX, Monterrey vs Chivas, BBVA. v0: MTY 38.5/24.2/37.3; Chivas avanza 68.1% (80%: 52–82); MTY +1 en ida → Chivas 52.8%.
   Bajas MTY (−15% ataque, supuesto) → 74.6%. Chivas GC 15 vs 25.6 (P = 0.017); invicto de visita 8 de 8, P = 0.032. (models/ligamx_mty_chv_1202.py)
4) Premier J13 mié 2 dic 13:30 CDMX, Man City (2.º, 23) vs Leeds (7.º, 20). Europa v0: 44.3/24.8/30.9 (80% City 33–57). Mismo DG +8.
   City 5 sin ganar: P(racha ≥5 en 12 | su nivel) = 0.18. Leeds 9 GC vs 16.8 (P = 0.029; no sobrevive BH → indicio). (models/epl_mci_lee_1202.py)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1202")
LEGAL_NFL = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse; contexto: ESPN."
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y bajas: ESPN; diferencial: hoopsnightly."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Fechas: Publimetro, ClaroSports; bajas: Excélsior."
LEGAL_EPL = "Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: NBC Sports, goal.com; bajas: Sports Mole."


def covers():
    return {
        "1-nfl-kc-la": slide(1, 6, "NFL · Jueves 3 dic · 19:15 CDMX · Chiefs en Rams",
            "Si Kansas City gana el jueves, se queda con su división 76 de cada 100 veces. Si pierde, 53",
            [Matchup("Chiefs", "8-3", "Rams", "7-4", sep="visita a · récord"),
             Stats([("51%", "gana Los Ángeles (80%: 42–61%)", ACC),
                    ("8", "pases de anotación permitidos por KC; la media: 17", ACC),
                    ("+105 / +4", "diferencia de puntos de KC y Denver, ambos 8-3", AMBER)])],
            takeaway="La defensa n.º 1 por puntos por jugada contra el ataque n.º 5. Simulamos 200,000 finales de temporada. ¿Quién cede?",
            style="cover", method=LEGAL_NFL, title_size=52),
        "2-nba-mem-det": slide(1, 6, "NBA · Miércoles 2 dic · 18:00 CDMX · Grizzlies en Pistons",
            "Memphis ganó 25 juegos el año pasado. Hoy juega 13.6 puntos mejor por noche",
            [Matchup("Grizzlies", "15-7", "Pistons", "13-7", sep="visita a · récord"),
             Stats([("70%", "gana Detroit según nuestro modelo (80%: 60–80%)", ACC),
                    ("p < 0.001", "el salto de Memphis no es casualidad", AMBER),
                    ("2.ª noche", "seguida para Memphis: −2.1 pts en promedio", NEG)])],
            takeaway="Memphis llega sin Edey, Grant ni Pippen y anoche perdió en Filadelfia. Cunningham, en duda. ¿Le creemos al 15-7?",
            style="cover", method=LEGAL_NBA, title_size=54),
        "3-ligamx-mty-chv": slide(1, 6, "Liga MX · Semifinal ida · Jueves 3 dic · 21:00 CDMX · Estadio BBVA",
            "Aunque Monterrey gane 1-0 en casa, Chivas todavía avanza 53 de cada 100 veces",
            [Matchup("Monterrey", "6.º · 27 pts", "Chivas", "1.º · 33 pts", sep="recibe a · tabla"),
             Stats([("68%", "avanza Chivas (80%: 52–82%)", ACC),
                    ("39%", "gana Monterrey la ida (80%: 28–50%)", GHOST),
                    ("5 bajas", "en Rayados: con ellas, Chivas sube a 75%", NEG)])],
            takeaway="Chivas no perdió de visita en 8 partidos: con su nivel, eso pasa 3 de cada 100 veces. Simulamos 400,000 series. ¿Se acaba en el BBVA?",
            style="cover", method=LEGAL_MX, title_size=54),
        "4-epl-mci-lee": slide(1, 6, "Premier League · Jornada 13 · Miércoles 2 dic · 13:30 CDMX · Etihad",
            "Man City y Leeds tienen la misma diferencia de goles: +8. Los separan 3 puntos y la localía",
            [Matchup("Man City", "2.º · 23 pts", "Leeds", "7.º · 20 pts", sep="recibe a · tabla"),
             Stats([("44%", "gana City (80%: 33–57%); empate 25%", ACC),
                    ("5", "partidos de City sin ganar: le pasa a 1 de cada 5 equipos de su nivel", AMBER),
                    ("9", "goles recibidos por Leeds en 12; la media: 16.8", GHOST)])],
            takeaway="¿Crisis en el Etihad o mala racha que cabe en lo normal? Leeds llega sin Bogle (suspendido).",
            style="cover", method=LEGAL_EPL, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok", OUT)
