"""xGol — portadas de las 4 ideas del 7 dic. Diseño v7. Sin xgol-data (repo privado no accesible en esta corrida).
1) UCL J6 mar 8 dic 14:00 CDMX, Barcelona–Man City (Camp Nou). Modelo xGol UCL v0.1 con J1–J5 (models/ucl_j6_1207.py): BAR 57.7 / E 18.3 / MCI 24.0 (80% BAR 45–65); goles esperados 2.60–1.68; P(3+) 0.80.
   Fuera de muestra J4+J5 (36): Brier 0.531 vs 0.667 uniforme, P(mejora) 0.99. BAR 18 GF vs 13.7 esperados por rival. Sin Yamal/De Jong: ataque ×0.9 → 52.8%, ×0.8 → 47.5%.
   Tabla (okgbest, Goal): BAR 4.º 12 pts, MCI 8.º 10 pts. Forma (Goal, Khel Now): BAR 5 V seguidas; MCI 1V 4E en 5.
2) NFL rompemitos pérdidas (models/nfl_1207.py, nflverse 2023–2026): margen de pérdidas sem 1–8 → 9–18, 96 equipos-temporada 2023–2025: r 0.23 (p 0.023; IC80 0.12–0.34) vs EPA neta r 0.53.
   Top 10: +1.21 → +0.49 por partido. 1 pérdida de margen ≈ 4.5 pts. CHI 10-2 con −4 en pérdidas (23.º). SF y WAS +11.
3) Liga MX final (models/ligamx_final_1207.py): Chivas campeón 53.4% (80%: 35–70); ida en casa de Cruz Azul: CAZ 43.9 / E 23.9 / CHV 32.2; penales 7.6%.
   Chivas 15 GC en 17 (0.88): con defensa promedio P(≤15) = 0.017; Cruz Azul 37 GF: P(≥37) = 0.020.
4) NFL power ranking sem 13 (antes del MNF): EPA neta ajustada por rival (ridge λ=4). 1 SF 11-1, 2 KC 9-3, 3 BUF 10-2, 4 LA 7-5, 5 JAX 8-4 … 7 CHI 10-2, 10 DEN 9-3 (+2.0 sobre lo esperado), 11 HOU 5-7 (−2.1).
   OOS 2025 sem 10–18 (137): 62% aciertos, r 0.36. Monte Carlo 100,000: CHI 12.6 victorias (80% 11–14)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1207")
LEGAL_UCL = "Análisis independiente, no afiliado a la UEFA ni a los clubes. No es recomendación de apuesta. Resultados y tabla: ParisFans, okgbest, Goal.com, Yahoo Sports; bajas: Sports Mole, Goal.com, Khel Now."
LEGAL_NFL = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0), temporadas 2023–2026."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Tabla: Infobae, Publimetro, ClaroSports; fechas y sedes: Infobae, La Razón."


def covers():
    return {
        "1-ucl-bar-mci": slide(1, 6, "Champions League · Jornada 6 · Martes 8 dic · 14:00 CDMX",
            "Barcelona ganó sus últimos 5; el City empató 4 de 5. El modelo xGol: Barça 58 de cada 100",
            [Matchup("Barcelona", "4.º · 12 pts", "Man City", "8.º · 10 pts", sep="recibe a · tabla de Champions"),
             Stats([("58%", "Barcelona (80%: 45–65%); empate 18%, City 24%", ACC),
                    ("4.3", "goles esperados; 3 o más en 8 de cada 10", AMBER),
                    ("48–53%", "Barça si su ataque baja 10–20% sin Yamal ni De Jong", NEG)])],
            takeaway="Barça metió 18 goles en 5 jornadas; por sus rivales esperábamos 13.7. ¿Pesa más su racha o sus bajas?",
            style="cover", method=LEGAL_UCL, title_size=46),
        "2-nfl-perdidas": slide(1, 6, "NFL · Rompemitos · Pérdidas de balón · 2023–2026",
            "Los que más balones roban en la 1.ª mitad de la temporada conservan solo 4 de cada 10",
            [Hero("+1.2 → +0.5", "margen de pérdidas por partido de los 10 mejores: semanas 1–8 → semanas 9–18 (2023–2025)", ACC),
             Stats([("r = 0.23", "las pérdidas casi no se repiten (p = 0.02); la eficiencia por jugada, r = 0.53", AMBER),
                    ("4.5", "puntos vale cada pérdida de diferencia en ese partido", GHOST),
                    ("10-2", "Chicago, con −4 en pérdidas: gana sin ellas", ACC)])],
            takeaway="Jacksonville perdió 4 balones el domingo. ¿Problema o mala racha? 96 casos dicen: casi siempre racha.",
            style="cover", method=LEGAL_NFL, title_size=48),
        "3-ligamx-final": slide(1, 6, "Liga MX · Final del Apertura 2026 · 10 y 13 de diciembre",
            "La mejor defensa contra un ataque de 37 goles: Chivas campeón 53 de cada 100",
            [Matchup("Cruz Azul", "2.º · 32 pts", "Chivas", "1.º · 33 pts", sep="ida en casa de · tabla"),
             Stats([("53%", "Chivas campeón (80%: 35–70%); Cruz Azul 47%", ACC),
                    ("0.88 · 2.18", "goles recibidos por Chivas · anotados por Cruz Azul, por partido", AMBER),
                    ("8 de 100", "finales que llegarían a penales", GHOST)])],
            takeaway="Ninguno es casualidad: con números promedio, esa defensa o ese ataque saldrían 2 de cada 100 veces. ¿Quién gana el choque?",
            style="cover", method=LEGAL_MX, title_size=50),
        "4-nfl-ranking": slide(1, 6, "NFL · Power ranking · Semana 13 · Antes del lunes por la noche",
            "Chicago va 10-2, pero nuestro modelo lo pone 7.º. San Francisco es el n.º 1",
            [HBars([("49ers 11-1", 17, ACC), ("Chiefs 9-3", 14, GHOST), ("Bills 10-2", 12, GHOST), ("Rams 7-5", 11, GHOST),
                    ("Bears 10-2 (7.º)", 6, AMBER)], 20, fmt="+{}", labw=330),
             Stats([("+2.0", "victorias de más de Denver (9-3) según sus puntos", AMBER),
                    ("12.6", "victorias finales de Chicago (80%: 11–14)", ACC),
                    ("62%", "aciertos fuera de muestra (2025, n = 137)", GHOST)])],
            takeaway="Barra = puntos que suma cada jugada, neto y ajustado por rival (×100). Houston va 5-7 y es 11.º: ¿el más subestimado?",
            style="cover", method=LEGAL_NFL, title_size=50),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
