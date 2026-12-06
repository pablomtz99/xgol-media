"""xGol — portadas de las 4 ideas del 6 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1206.py (nflverse pbp 2026 sem 1–13).
1) NFL MNF lun 7 dic 19:15 CDMX, Cowboys (5-7) en Seahawks (6-5). v0: SEA 57.8% (80%: 48–68). DAL ataque 4.º / defensa 31.º; SEA defensa de pase 3.ª. DAL +24 de diferencia, 2-6 en cerrados; P(≤5 vict | dif) = 0.24.
   Descanso +3 días (2010–2025, n = 907): +0.03 pts vs esperado por el mercado, p = 0.94 → mito. SEA: Lock 0.30 vs Darnold −0.06 EPA/dropback, p = 0.039 (indicio).
2) NFL SNF dom 6 dic 19:20 CDMX, Texans (5-6, +40) en Steelers (7-4, +35). v0: PIT 51.6% (80%: 41–63). PIT ataque 21.º, éxito 28.º; cerrados PIT 4-2, HOU 2-5; HOU P(≤5 | dif) = 0.23.
   Rudolph (20 dropbacks) vs Rodgers (390): −0.01 EPA, p = 0.97 → inconcluso (detectable ≈ 1.0).
3) Copa NBA semis mar 8 dic (BOS en ATL 18:00, SAS en MEM 20:30 CDMX), final vie 11 en Indianápolis. v1 + Monte Carlo 400,000: SAS 37.6% (80%: 29–49), BOS 28.5% (20–37), ATL 17.8% (12–26), MEM 16.1% (10–23).
   MEM 5-5 en casa vs 11-3 fuera: Fisher p = 0.20 → mito.
4) Liga MX final jue 10 / dom 13 dic. v0 + 400,000 series (tiempo extra y penales 50/50): vs Chivas, Chivas 52.6% (80%: 35–67); vs Monterrey, Cruz Azul 57.6% (80%: 40–75). Cruz Azul campeón hoy: 49.9%."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1206")
LEGAL_NFL1 = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0); contexto: Seahawks.com, SI, DallasCowboys.com."
LEGAL_NFL2 = "Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0); contexto: Steelers.com, RotoWire, ClutchPoints."
LEGAL_NBA = "Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y puntos: ESPN (5 dic) y resultados de cuartos (NBA.com, AP); sedes: SI, ESPN."
LEGAL_MX = "Análisis independiente, no afiliado a la Liga MX ni a los clubes. No es recomendación de apuesta. Tabla: Publimetro, ClaroSports; semifinales y fechas: ESPN, El Financiero, La Razón."


def covers():
    return {
        "1-nfl-dal-sea": slide(1, 6, "NFL · Semana 13 · Lunes 7 dic · 19:15 CDMX · Seattle",
            "Dallas va 5-7, pero tiene el 4.º mejor ataque. Seattle lo recibe con 58 de cada 100",
            [Matchup("Cowboys", "5-7", "Seahawks", "6-5", sep="visita a · récord"),
             Stats([("58%", "Seattle, según nuestro modelo (80%: 48–68%)", ACC),
                    ("4.º vs 3.º", "ataque de pase de Dallas vs defensa de pase de Seattle", GHOST),
                    ("2-6", "Dallas en partidos cerrados, pese a +24 de diferencia", AMBER)])],
            takeaway="¿Los 11 días de descanso de Dallas pesan? Desde 2010, 907 casos dicen que no (p = 0.94). Lo que sí pesa: quién lanza en Seattle.",
            style="cover", method=LEGAL_NFL1, title_size=50),
        "2-nfl-hou-pit": slide(1, 6, "NFL · Semana 13 · Domingo 6 dic · 19:20 CDMX · Pittsburgh",
            "Pittsburgh va 7-4 y Houston 5-6, pero nuestro modelo ve un volado: 52 de cada 100",
            [Matchup("Texans", "5-6 · +40", "Steelers", "7-4 · +35", sep="visita a · récord y diferencia"),
             Stats([("52%", "Pittsburgh (80%: 41–63%); Houston 48%", ACC),
                    ("21.º", "ataque de Pittsburgh por puntos que suma cada jugada", NEG),
                    ("4-2 vs 2-5", "en partidos cerrados: ahí está la diferencia de récord", AMBER)])],
            takeaway="Pittsburgh liberó a Rodgers y abre Rudolph: 20 jugadas de pase no alcanzan para saber si cambia algo. ¿Récord o realidad?",
            style="cover", method=LEGAL_NFL2, title_size=50),
        "3-nba-copa": slide(1, 6, "Copa NBA · Semifinales martes 8 dic · Final viernes 11 · Indianápolis",
            "San Antonio gana la Copa 38 de cada 100: favorito, pero los otros tres juntos suman más",
            [HBars([("Spurs", 38, ACC), ("Celtics", 29, GHOST), ("Hawks", 18, GHOST), ("Grizzlies", 16, GHOST)], 45, fmt="{}%", labw=260),
             Stats([("29–49%", "rango 80% de los Spurs campeones", ACC),
                    ("44% · 37%", "Atlanta vs Boston y Memphis vs San Antonio, en casa", GHOST),
                    ("400,000", "Copas simuladas con nuestro modelo NBA v1", GHOST)])],
            takeaway="Memphis juega en casa, donde va 5-5 (11-3 fuera). ¿Maldición? La prueba dice que no (p = 0.20). ¿Quién levanta la Copa?",
            style="cover", method=LEGAL_NBA, title_size=48),
        "4-ligamx-final": slide(1, 6, "Liga MX · Final del Apertura 2026 · Jueves 10 y domingo 13 dic",
            "Cruz Azul busca su primer bicampeonato. Nuestro modelo le da 1 de cada 2",
            [Hero("50%", "Cruz Azul campeón, combinando sus dos posibles rivales (Chivas avanza 76%); rangos por escenario abajo", ACC),
             Stats([("53%", "Chivas campeón si llega a la final (80%: 35–67%)", GHOST),
                    ("58%", "Cruz Azul si el rival es Monterrey (80%: 40–75%)", ACC),
                    ("2.18", "goles por partido de Cruz Azul en la fase regular (37 en 17)", AMBER)])],
            takeaway="Los 2.18 goles por partido de Cruz Azul contra la mejor defensa (Chivas, 0.88 recibidos) o contra Monterrey (1.47). ¿Quién quieres que llegue?",
            style="cover", method=LEGAL_MX, title_size=52),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png")
    print("ok")
