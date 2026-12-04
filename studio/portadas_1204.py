"""xGol — portadas de las 4 ideas del 4 dic. Diseño v7. Sin xgol-data (repo no adjunto). Cálculos: models/ideas_1204.py.
1) Liga MX semifinal vuelta dom 6 dic 20:00 CDMX, Chivas vs Monterrey (ida 0-0), Akron. v0: Chivas avanza 75.7% (80%: 65–84); MTY gana 24.3%; (bajas MTY de la ida no reverificadas → no se usan).
   Chivas GC 15 en 17 vs 25.6 esperados (P = 0.017, ligamx_mty_chv_1202.py).
2) Copa NBA cuartos sáb 5 dic 18:30 CDMX, Celtics (14-8, +8.0) en Pistons (14-7, +5.9). v1: DET 53.7% (80%: 42–65); sin Cunningham 40–46%. BOS 16.7 victorias esperadas por diferencial; P(≤14) = 0.135.
   DET 4 de 5 vs BOS: P(≥4 de 5 | 50%) = 0.19.
3) Copa NBA cuartos sáb 5 dic 21:00 CDMX, Grizzlies (15-8, +7.0) en Trail Blazers (15-7, +6.4). v1: POR 60.5% (80%: 49–71); sin Lillard 50–55%. MEM fuera 10-3 vs casa 5-5: Fisher p = 0.22.
   MEM +7.0 vs −5.9 en 2025-26 (z = 4.96).
4) Premier J14 sáb 5 dic 6:30 CDMX, Chelsea (8.º, 19, 24-24) vs Liverpool (3.º, 25, 21-12). Europa v0: CHE 34.2 / E 25.4 / LIV 40.4 (80% LIV 28–55). 0 victorias de LIV en 5 visitas:
   con P(no gana) = 0.596 → 0.075. Chelsea 19 pts vs 18.1 esperados por goles (P = 0.46)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1204")
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Hoops Nightly, nba-grid; bajas: Last Word on Sports, Casino.org (Eric Pincus)."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Ida y sede: El Financiero, 24 Horas; tabla: Publimetro, ClaroSports."
LEGAL_PL = "Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: VAVEL y fpldave (3 dic); contexto: Sports Mole, Khel Now."


def covers():
    return {
        "1-ligamx-chv-mty": slide(1, 6, "Liga MX · Semifinal vuelta · Domingo 6 dic · 20:00 CDMX",
            "Tras el 0-0, a Monterrey solo le sirve ganar en Guadalajara. Lo logra 24 de cada 100 veces",
            [Matchup("Chivas", "1.º · ida 0", "Monterrey", "6.º · ida 0", sep="recibe a · global"),
             Stats([("76%", "avanza Chivas (80%: 65–84%)", ACC),
                    ("0.88", "goles recibidos por partido de Chivas; la liga: 1.51", ACC),
                    ("1.9 – 1.2", "goles esperados en la vuelta (Chivas – Rayados)", GHOST)])],
            takeaway="Empate global = avanza Chivas. Recibir 15 goles en 17 jornadas por azar pasa 2 de cada 100 veces. Simulamos 400,000 vueltas en el Akron.",
            style="cover", method=LEGAL_MX, title_size=52),
        "2-nba-bos-det": slide(1, 6, "Copa NBA · Cuartos · Sábado 5 dic · 18:30 CDMX · Detroit",
            "La mejor defensa de la NBA visita Detroit. Nuestro modelo ve casi una moneda: 54 a 46",
            [Matchup("Celtics", "14-8", "Pistons", "14-7", sep="visita a · récord"),
             Stats([("54%", "gana Detroit según nuestro modelo (80%: 42–65%)", ACC),
                    ("103.0", "puntos permitidos por Boston: n.º 1; +8.0 por noche", GHOST),
                    ("40–46%", "Detroit, si Cunningham no vuelve", NEG)])],
            takeaway="Por sus puntos, Boston debería ir cerca de 17-5. Detroit le ganó 4 de los últimos 5. Partido único: ¿pesa la defensa o la casa?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "3-nba-mem-por": slide(1, 6, "Copa NBA · Cuartos · Sábado 5 dic · 21:00 CDMX · Portland",
            "Memphis va 10-3 de visita y 5-5 en casa. ¿Superpoder viajero? La prueba dice que no",
            [Matchup("Grizzlies", "15-8", "Trail Blazers", "15-7", sep="visita a · récord"),
             Stats([("61%", "gana Portland (80%: 49–71%)", ACC),
                    ("p = 0.22", "visita vs casa de Memphis: puede ser azar", AMBER),
                    ("−5.9 → +7.0", "diferencia por noche de Memphis: año pasado → hoy", GHOST)])],
            takeaway="Portland podría jugar sin Lillard (50–55%). Memphis, sin Grant ni Pippen Jr. ¿Gana la casa o el equipo que mejor viaja?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "4-pl-che-liv": slide(1, 6, "Premier League · Jornada 14 · Sábado 5 dic · 6:30 CDMX",
            "Liverpool no gana en Stamford Bridge en sus últimas 5 visitas. Con su nivel de hoy, eso pasaría 8 de cada 100",
            [Matchup("Chelsea", "8.º · 19 pts", "Liverpool", "3.º · 25 pts", sep="recibe a · tabla"),
             Stats([("40%", "gana Liverpool (80%: 28–55%); empate 25%", ACC),
                    ("24-24", "goles de Chelsea: diferencia cero en 13 jornadas", GHOST),
                    ("52%", "de los partidos simulados tienen 3 goles o más", AMBER)])],
            takeaway="El modelo xGol pone a Liverpool arriba, pero no de favorito claro: no gana 60 de cada 100 veces. ¿Pesa más la historia o la tabla?",
            style="cover", method=LEGAL_PL, title_size=48),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
