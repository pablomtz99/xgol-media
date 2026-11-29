"""xGol — portadas de las 4 ideas del 29 nov. Diseño v7. Sin xgol-data (add_repo no disponible en esta corrida); nflverse SÍ (2025 y 2026, hasta sem 12 jue/vie).
1) NFL lun 30 19:15 CDMX, Panthers (5-5) en Buccaneers (3-7). NFL v0: TB 54.0% (80%: 43–64). TB +14 de diferencial, Pitágoras 5.4 de 10, 1-6 en partidos por ≤8.
   nflverse 2010-25: 36 equipos ≥1.5 victorias debajo de Pitágoras tras 10 juegos: 25.6% → 47.5% el resto (p = 7e-07); con ≥2: n = 7, 14% → 43% (p = 0.012). (nfl_car_tb_1129.py)
2) NFL dom 29 15:05 CDMX, Patriots (5-5) en Chargers (1-9). Sin Maye ni Herbert: DeVito vs Uiagalelei (1.er inicio). v0 NE 58.4% → con suplentes NE 41.8% (80%: 32–52).
   Herbert 2026 vs suplentes 2025: −0.05 por jugada de pase, p = 0.55; Maye +0.23, p = 0.014. (nfl_ne_lac_1129.py)
3) NBA: Thunder 10-10 (campeón de 64 victorias). H0 nivel 2025-26: P(≤10 de 20) = 0.0053. Pitágoras 11.3. Proyección v1: 49.7 victorias (80%: 43–56); solo 2026-27: 44 (37–51).
   7 bajas; Holmgren vuelve ~2 ene. Próximo: lun 30 en Brooklyn. (nba_okc_1129.py)
4) Liga MX tras las vueltas del sábado (ligamx_semis_1129.py, 400,000): Toluca 29.9 (antes 19.3), Cruz Azul 28.7, Chivas 16.6, Monterrey 13.0 (antes 3.1), Pachuca 11.8; América 23.3 → 0."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1129")
LEGAL_NFL = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse; contexto: Buccaneers.com, Heavy, ClutchPoints."
LEGAL_NFL2 = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse; bajas: Boston Globe, Goal, CBS Sports."
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Datos: ESPN, News9, Hoops Nightly, Heavy, Basketball-Reference."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Resultados: Reuters, El Imparcial, La Jornada San Luis."


def covers():
    return {
        "1-nfl-car-tb": slide(1, 6, "NFL · Semana 12 · Lunes 30 · 19:15 CDMX · Panthers en Buccaneers",
            "Tampa va 3-7, pero sus puntos dicen 5-5. Nuestro modelo lo pone de favorito: 54%",
            [Matchup("Panthers", "5-5", "Buccaneers", "3-7", sep="visita a · récord"),
             Stats([("54%", "gana Tampa Bay (80%: 43–64%)", ACC),
                    ("1-6", "Tampa en partidos decididos por 8 o menos", NEG),
                    ("26% → 48%", "36 equipos así (2010-25) tras el juego 10", AMBER)])],
            takeaway="Tampa ha anotado 14 puntos más de los que recibió y aun así va 3-7. La historia dice que eso se corrige (p < 0.001). ¿Empieza el lunes?",
            style="cover", method=LEGAL_NFL, title_size=54),
        "2-nfl-ne-lac": slide(1, 6, "NFL · Semana 12 · Domingo 29 · 15:05 CDMX · Patriots en Chargers",
            "Sin Maye ni Herbert, el favorito cambia de lado: Patriots de 58% a 42%",
            [Matchup("Patriots", "5-5", "Chargers", "1-9", sep="visita a · récord"),
             Stats([("42%", "gana New England con DeVito (80%: 32–52%)", ACC),
                    ("p = 0.55", "Herbert 2026 no rindió más que un suplente promedio", AMBER),
                    ("0", "inicios previos en la NFL de DJ Uiagalelei", NEG)])],
            takeaway="Maye sí valía más que un suplente (p = 0.014); Herbert, no. Por eso pierde más New England. ¿Un 1-9 favorito en casa?",
            style="cover", method=LEGAL_NFL2, title_size=54),
        "3-nba-okc": slide(1, 6, "NBA · El campeón en caída · Lunes 30 · 18:30 CDMX",
            "64 victorias el año pasado, 10-10 hoy. Con aquel nivel, esto pasa 1 de cada 190 veces",
            [Matchup("Thunder", "10-10", "Nets", "", sep="lunes visita a · récord"),
             Stats([("50", "victorias proyectadas (80%: 43–56)", ACC),
                    ("7", "bajas; Holmgren volvería hacia el 2 de enero", NEG),
                    ("11-9", "lo que dicen sus puntos: no es mala suerte", AMBER)])],
            takeaway="Su nivel real bajó 5 puntos por partido. ¿Es el plantel lesionado o el campeón ya no existe?",
            style="cover", method=LEGAL_NBA, title_size=54),
        "4-ligamx-semis": slide(1, 6, "Liga MX · Liguilla · Tras las vueltas del sábado 28",
            "América (23%) se fue en casa. Toluca es ahora el favorito al título: 30%",
            [HBars([("Toluca · antes 19%", 30, ACC), ("Cruz Azul · antes 27%", 29, ACC), ("Chivas · antes 15%", 17, AMBER),
                    ("Monterrey · antes 3%", 13, ACC), ("Pachuca · antes 11%", 12, GHOST)], 32, "{}%", 380),
             Stats([("400,000", "liguillas simuladas", GHOST),
                    ("×4", "subió Monterrey tras eliminar al América", ACC)])],
            takeaway="Barras = probabilidad de ser campeón según el modelo xGol. Chivas y Pachuca se juegan hoy el último lugar. ¿Quién llega a la final?",
            style="cover", method=LEGAL_MX, title_size=52),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok", OUT)
