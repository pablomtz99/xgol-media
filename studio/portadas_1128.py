"""xGol — portadas de las 4 ideas del 28 nov. Diseño v7. Sin xgol-data (add_repo no disponible en esta corrida); nflverse SÍ (2025 y 2026).
1) NFL dom 29 15:25 CDMX, Seahawks (6-4) en 49ers (9-1), Purdy fuera → Mac Jones. NFL v0 69.3% → con Jones 60.2% (80%: 49–71%) (nfl_sea_sf_1128.py).
   2025 con SF: Purdy 0.100 vs Jones 0.113 EPA/jugada de pase (t = −0.12, p = 0.90). Purdy 2026 0.304 vs 2025 0.100 (p = 0.057, indicio). Darnold 2026 −0.06.
2) NBA sáb 28 19:00 CDMX, Thunder (10-9) en Bucks (2-18, back-to-back). NBA v1: OKC 80.5% (71–88); solo 2026-27: 70%. P(≤10 de 19 | 78% de 2025-26) = 0.0125. OKC sin 7.
3) Libertadores final sáb 28 14:00 CDMX, Palmeiras–Estudiantes (Centenario). Copa v0: Palmeiras campeón 50.6% (80%: 39–62%); penales 27.2%; ≤2 goles en 90' 71%.
   Estudiantes 7 empates en 12 (p = 0.065 vs 32%). Semifinal de Palmeiras excluida (marcadores no verificados).
4) Liga MX campeón tras idas de cuartos (ligamx_campeon_1128.py, 400,000): CAZ 27.0 (antes 18.8), AME 23.3, TOL 19.3, CHV 15.0 (antes 20.8), PAC 11.1."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1128")
LEGAL_NFL = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse; bajas: 49ers Webzone, Seahawks Wire, CBS Sports."
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Datos: Hoops Nightly, Predictem, Sports Mole, Basketball-Reference."
LEGAL_LIB = "Análisis independiente, no afiliado a la CONMEBOL ni a los clubes. No es recomendación de apuesta. Resultados: Wikipedia (CONMEBOL), C5N."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Resultados: La Silla Rota, EFE; tabla: ESPN, 88.9 Noticias."


def covers():
    return {
        "1-nfl-sea-sf": slide(1, 6, "NFL · Semana 12 · Domingo 29 · 15:25 CDMX · Seahawks en 49ers",
            "Sin Purdy, San Francisco baja de 69% a 60%",
            [Matchup("Seahawks", "6-4", "49ers", "9-1", sep="visita a · récord"),
             Stats([("60%", "gana San Francisco con Mac Jones (80%: 49–71%)", ACC),
                    ("0.11 vs 0.10", "puntos por pase de Jones y Purdy en 2025, mismo sistema", AMBER),
                    ("3.3", "puntos que vale el Purdy de 2026 para nuestro modelo", NEG)])],
            takeaway="En 2025 rindieron igual con Shanahan (p = 0.90). En 2026 Purdy lidera la NFL. ¿A cuál Purdy extraña San Francisco?",
            style="cover", method=LEGAL_NFL, title_size=60),
        "2-nba-okc-mil": slide(1, 6, "NBA · Sábado 28 · 19:00 CDMX · Thunder en Bucks",
            "64 victorias en 2025-26 y hoy 10-9: con aquel nivel, 1 en 80",
            [Matchup("Thunder", "10-9", "Bucks", "2-18", sep="visita a · récord"),
             Stats([("80%", "gana Oklahoma City (80%: 71–88%)", ACC),
                    ("7", "bajas del Thunder, entre ellas Holmgren", NEG),
                    ("2.ª", "noche seguida para Milwaukee, 1-9 en casa", AMBER)])],
            takeaway="Sus puntos dicen 11-8: no es mala suerte. Con 7 bajas, ¿crisis o paréntesis?",
            style="cover", method=LEGAL_NBA, title_size=54),
        "3-libertadores-final": slide(1, 6, "Copa Libertadores · Final · Sábado 28 · 14:00 CDMX · Montevideo",
            "Final a cara o cruz: Palmeiras 51, Estudiantes 49. Penales, 1 de cada 4",
            [Matchup("Palmeiras", "3 títulos", "Estudiantes", "4 títulos", sep="final · Estadio Centenario"),
             Stats([("51%", "campeón Palmeiras (80%: 39–62%)", ACC),
                    ("27%", "se define en penales", AMBER),
                    ("7 de 12", "partidos de Estudiantes terminaron empatados", NEG)])],
            takeaway="Palmeiras pasó 2 de sus 4 series en penales; Estudiantes eliminó a Flamengo así. ¿Otra vez desde los 11 pasos?",
            style="cover", method=LEGAL_LIB, title_size=54),
        "4-ligamx-campeon": slide(1, 6, "Liga MX · Liguilla · Vueltas de cuartos: sábado 28 y domingo 29",
            "Cruz Azul ya es favorito al título: 27%. Aun así, 3 de cada 4 veces no gana",
            [HBars([("Cruz Azul · antes 19%", 27, ACC), ("América · antes 23%", 23, ACC), ("Toluca · antes 15%", 19, ACC),
                    ("Chivas · antes 21%", 15, NEG), ("Pachuca · antes 9%", 11, GHOST)], 30, "{}%", 380),
             Stats([("400,000", "liguillas simuladas tras las idas", GHOST),
                    ("99.8%", "Cruz Azul a semifinales tras el 4-0", ACC)])],
            takeaway="Barras = probabilidad de ser campeón según el modelo xGol. Cruz Azul nunca ha sido bicampeón en torneos cortos. ¿Esta vez?",
            style="cover", method=LEGAL_MX, title_size=52),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok", OUT)
