"""xGol — portadas de las 4 ideas del 3 dic. Diseño v7. Sin xgol-data (repo no adjunto). Cálculos: models/ideas_1203.py y models/ligamx_vuelta_tol_caz_1203.py.
1) NBA jue 3 dic 19:00 CDMX, Cavaliers (9-12, −0.7) en Bulls (8-12, −5.2). v1 simplificado: CLE 59.5% (80%: 48–71); sin Mobley y con Harden en duda: 49–54%.
   CHI 4 seguidas: con su nivel P = 0.022 por tramo, pero alguna racha ≥4 en 20 juegos = 0.22. CLE: 52 victorias en 2025-26 → −0.7 (z = −1.76, p = 0.04 una cola).
2) Copa NBA cuartos vie 4 dic 18:00 CDMX, 76ers (18-5, +2.1) en Hawks (13-8, +3.1). v1: ATL 57.3% (80%: 46–68). PHI: 13.1 victorias esperadas por diferencial; P(≥18) = 0.028.
3) Copa NBA cuartos vie 4 dic 20:30 CDMX, Spurs (18-5, +10.5) en Mavericks (12-9, −0.5). v1: SAS 74.1% (80%: 64–83); Castle en duda → 65–70%. DAL subió +5.1 vs 2025-26 (z = 1.86, p = 0.03).
4) Liga MX semifinal vuelta sáb 5 dic 21:00 CDMX, Cruz Azul vs Toluca (ida 2-1 TOL), Estadio Banorte. v0: CAZ avanza 44.0% (80%: 32–57) con Toluca titular; 55% (Toluca nivel promedio) y 62% (debajo) — escenarios por plantel dividido."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1203")
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: Standings Today; bajas: Sportsmole, iHeart, Hoops Nightly."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Ida y sede: Excélsior, ClaroSports; plantel: Infobae, Vamos Azul."


def covers():
    return {
        "1-nba-cle-chi": slide(1, 6, "NBA · Jueves 3 dic · 19:00 CDMX · Cavaliers en Bulls",
            "Chicago ganó 4 seguidas. Con su nivel, una racha así sale 22 de cada 100 veces en 20 juegos",
            [Matchup("Cavaliers", "9-12", "Bulls", "8-12", sep="visita a · récord"),
             Stats([("60%", "gana Cleveland (80%: 48–71%)", ACC),
                    ("−5.2", "diferencia por noche de Chicago (CLE −0.7)", NEG),
                    ("52 → 9-12", "victorias de Cleveland el año pasado → hoy", AMBER)])],
            takeaway="Racha caliente contra calidad fría. Cleveland llega sin Mobley y con Harden en duda. ¿Quién pesa más?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "2-nba-phi-atl": slide(1, 6, "Copa NBA · Cuartos · Viernes 4 dic · 18:00 CDMX · Atlanta",
            "Philadelphia es 18-5. Por sus puntos, debería ir 13-10",
            [Matchup("76ers", "18-5", "Hawks", "13-8", sep="visita a · récord"),
             Stats([("57%", "gana Atlanta según nuestro modelo (80%: 46–68%)", ACC),
                    ("3 de 100", "veces llega a 18-5 un equipo con +2.1 por noche", AMBER),
                    ("+3.1 / +2.1", "diferencia por noche: Atlanta supera al líder del Este", GHOST)])],
            takeaway="El líder del Este llega de visita y nuestro modelo no lo pone de favorito. Partido único: el que pierde, se va. ¿Récord o puntos?",
            style="cover", method=LEGAL_NBA, title_size=58),
        "3-nba-sas-dal": slide(1, 6, "Copa NBA · Cuartos · Viernes 4 dic · 20:30 CDMX · Dallas",
            "Dallas mejoró 5 puntos por noche. Contra San Antonio, igual gana solo 1 de cada 4",
            [Matchup("Spurs", "18-5", "Mavericks", "12-9", sep="visita a · récord"),
             Stats([("74%", "gana San Antonio de visita (80%: 64–83%)", ACC),
                    ("+10.5", "diferencia por noche de San Antonio: n.º 1", ACC),
                    ("p = 0.03", "la mejora de Dallas no parece casualidad", AMBER)])],
            takeaway="Wembanyama promedia 31 puntos y le metió 52 a Dallas en noviembre. Flagg, 24.6. ¿Le alcanza a la mejora para el n.º 1?",
            style="cover", method=LEGAL_NBA, title_size=52),
        "4-ligamx-caz-tol": slide(1, 6, "Liga MX · Semifinal vuelta · Sábado 5 dic · 21:00 CDMX",
            "Si Toluca juega con suplentes, Cruz Azul pasa de 44 a 62 de cada 100",
            [Matchup("Cruz Azul", "2.º · ida 1", "Toluca", "5.º · ida 2", sep="recibe a · global"),
             Stats([("44%", "avanza Cruz Azul vs Toluca completo (80%: 32–57%)", ACC),
                    ("1-0", "le basta a Cruz Azul: empate global, avanza el mejor ubicado", GHOST),
                    ("11", "jugadores de Toluca a Catar (Copa Intercontinental), según reportes", NEG)])],
            takeaway="Simulamos 400,000 vueltas en el Estadio Banorte con tres versiones de Toluca. ¿Cuánto vale un plantel dividido?",
            style="cover", method=LEGAL_MX, title_size=54),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
