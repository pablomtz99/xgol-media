"""xGol — portadas de las 4 ideas del 30 nov. Diseño v7. Sin xgol-data (repo no adjunto en esta corrida); nflverse SÍ (pbp 2026 hasta dom 29).
1) NFL jue 3 dic 19:15 CDMX, Chiefs (8-3) en Rams (7-4). NFL v0: LA 51.2% (80%: 42–60). Rams defensa 1.ª por EPA; KC ofensiva 5.ª; neta KC 2.ª, LA 4.ª.
   Rachas de ≥5 victorias (games.csv 2010-25, 2,856 partidos, 337 con racha): logística con diferencial previo → racha +1.3 pts %, p = 0.67. (nfl_kc_la_1130.py)
2) NBA mar 1 dic 18:00 CDMX, Grizzlies (15-5, +9.2) en 76ers (16-5, +1.2). v1 simplificado: PHI 51.4% (80%: 40–63) con plantel completo; −4 por bajas → 41%.
   76ers: 11.3 victorias esperadas por diferencial; P(≥16 de 21) = 0.031. (nba_mem_phi_1130.py)
3) Liga MX semis: Chivas campeón 35.5%, Cruz Azul 28.1, Toluca 23.6, Monterrey 12.8; Chivas avanza 68.1%, Cruz Azul 55.7% aunque Toluca gana la serie 44.3% vs 39.0% (empate 16.6% → Cruz Azul).
   Superlíder campeón 13 de 59 (22%; IC95 12–35%). (ligamx_semis_1130.py)
4) Premier J13 mié 2 dic 14:15 CDMX, Brentford (6.º, 20) vs Arsenal (1.º, 29). Europa v0: BRE 47.8/24.6/27.6 (80% BRE 36–60). DG BRE +13, ARS +10.
   Arsenal 29 pts vs 23.6 esperados por goles (P = 0.13); defensa 9 GC vs 16.5 (P = 0.033, no sobrevive BH → indicio). (epl_bre_ars_1130.py)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1130")
LEGAL_NFL = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse; contexto: ESPN."
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords, diferencial y bajas: ESPN."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Resultados: SI, La Razón; fechas: juanfutbol, Publimetro."
LEGAL_EPL = "Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Resultados y tabla: ESPN, NBC Sports, Sky Sports."


def covers():
    return {
        "1-nfl-kc-la": slide(1, 6, "NFL · Semana 13 · Jueves 3 dic · 19:15 CDMX · Chiefs en Rams",
            "Los Rams llevan 5 victorias seguidas. La racha no les suma nada: nuestro modelo dice 51-49",
            [Matchup("Chiefs", "8-3", "Rams", "7-4", sep="visita a · récord"),
             Stats([("51%", "gana Los Ángeles (80%: 42–60%)", ACC),
                    ("p = 0.67", "las rachas de 5 no predicen el siguiente juego", AMBER),
                    ("1.ª vs 5.º", "defensa de los Rams vs ataque de Kansas City", ACC)])],
            takeaway="Probamos 337 rachas de 5 o más (2010-25): una vez que cuentas el nivel del equipo, la racha no cambia nada. ¿Quién manda el jueves?",
            style="cover", method=LEGAL_NFL, title_size=50),
        "2-nba-mem-phi": slide(1, 6, "NBA · Martes 1 dic · 18:00 CDMX · Grizzlies en 76ers",
            "Los 76ers van 16-5, pero sus puntos dicen 11-10. Así de afortunado: 3 de cada 100",
            [Matchup("Grizzlies", "15-5", "76ers", "16-5", sep="visita a · récord"),
             Stats([("51%", "gana Filadelfia con todos (80%: 40–63%)", ACC),
                    ("+1.2 vs +9.2", "puntos por partido: 76ers vs Grizzlies", NEG),
                    ("41%", "si faltan LeBron, Embiid y Brown", AMBER)])],
            takeaway="Filadelfia gana partidos cerrados; Memphis gana por paliza. ¿Cuál récord es más real?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "3-ligamx-semis": slide(1, 6, "Liga MX · Semifinales · Ida desde el miércoles 2 dic",
            "Toluca gana más veces la serie que Cruz Azul… y aun así Cruz Azul avanza 56%",
            [HBars([("Chivas · pasa 68%", 36, ACC), ("Cruz Azul · pasa 56%", 28, ACC),
                    ("Toluca · pasa 44%", 24, AMBER), ("Monterrey · pasa 32%", 13, GHOST)], 40, "{}%", 370),
             Stats([("17%", "series que acaban empatadas: pasa el mejor ubicado", AMBER),
                    ("22%", "superlíderes campeones en torneos cortos (13 de 59)", GHOST)])],
            takeaway="Barras = probabilidad de ser campeón según el modelo xGol (400,000 liguillas). Chivas, favorito con 36%. ¿Llega a la final?",
            style="cover", method=LEGAL_MX, title_size=50),
        "4-epl-bre-ars": slide(1, 6, "Premier League · Jornada 13 · Miércoles 2 dic · 14:15 CDMX",
            "Arsenal es líder por 6, pero Brentford tiene mejor diferencia de goles. Modelo xGol: Brentford 48%",
            [Matchup("Brentford", "6.º · 20 pts", "Arsenal", "1.º · 29 pts", sep="recibe a · tabla"),
             Stats([("48%", "gana Brentford (80%: 36–60%)", ACC),
                    ("+13 vs +10", "diferencia de goles en 12 partidos", ACC),
                    ("29 vs 24", "puntos de Arsenal vs los que dicen sus goles", AMBER)])],
            takeaway="Brentford viene de golear 0-4 en Old Trafford; Arsenal, de un 2-2 que mereció ganar. ¿El líder o los números?",
            style="cover", method=LEGAL_EPL, title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok", OUT)
