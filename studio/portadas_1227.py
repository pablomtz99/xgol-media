"""xGol — portadas de las 4 ideas del 27 dic. Diseño v7. Sin xgol-data (repo privado no accesible). Cálculos: models/ideas_1227.py.
1) NFL dom 27 (12:00–15:05 CDMX), 7 partidos sin SF@KC ni JAX@DAL (ya propuestos). Favoritos: NO 62%, TB 55%, LV 55%, MIA 54%, BAL 53%, NYJ 52%, CAR 50.3%.
   Esperados 3.8 (80%: 2–5); P(los 7) = 1.4% (1 en 74). Localía 2010–25: semanas 15+ 55.7% vs 55.5% (p = 0.92). QB suplentes (reporte de lesiones 25 dic):
   NE DeVito (Maye fuera), BAL Brissett (Jackson IR), PIT Howard (Rudolph fuera), NO Rattler (Shough fuera), ARI Beck (Slovis fuera), ATL D. Jones (Penix IR).
2) NFL lun 28 19:15 CDMX, Giants (8-5-1) en Lions (11-3). NYG −14 de diferencia, pitagórica 6.6; 7-2 en cerrados. 2010–25: 70 equipos ≥ +1.5 sobre su pitagórica
   en 14: ganan después 96 de 161 (60%) vs 71% de su récord (z = −3.28, p = 0.001) y 55% pitagórico (p = 0.23). DET 63% (80%: 55–71). DET 52 capturas (tasa 2.ª),
   NYG permite 8.1% (27.º): esperado 10.3% (log5). St. Brown en duda (costilla; ESPN, SI 25 dic). NYG sin Banks, Adebo, Runyan, Mooney; Dart en IR (ESPN 27 dic).
3) Premier mar 29 14:15 CDMX, Everton (14.º, 18) vs Man City (2.º, 34). Europa v0: EVE 27.4 / E 24.2 / MCI 48.4 (80% MCI 36–60). Haaland 16 de 34 goles (theScore 98440).
   Everton 5 sin ganar (LDLLL, theScore): P(0 V en 5 | sus goles) = 0.20. Bajas (footballdream 23 dic): EVE sin Nørgaard; MCI sin Kovačić.
4) Premier mar 29 13:30 CDMX, Tottenham (11.º, 23) vs Brighton (3.º, 33). Europa v0: TOT 23.6 / E 23.3 / BHA 53.1 (80% BHA 42–64). BHA 11 GC en 17 vs 23.8 media:
   Poisson P = 0.003 (con 20 equipos 0.056 → indicio). P(BHA sin recibir) 33%; menos de 3 goles 45%. TOT 18 GF (14.º). Bajas (footballdream 23 dic):
   TOT sin Sávio, Adarabioyo, Simons, Odobert, Mudryk; BHA sin Dunk, Ferguson, Yalcouyé, Mitoma. Tabla tras el 26 dic: TUDN."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1227")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–16; 2010–2025). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 129 de 196. ")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: TUDN (tras el 26 dic). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango por remuestreo. ")


def covers():
    return {
        "1-nfl-domingo": slide(1, 6, "NFL · Domingo 27 · 12:00 a 15:05 CDMX · Probabilidad compuesta",
            "Siete partidos sin favorito claro. Que ganen los siete favoritos: 1 en 74",
            [HBars([("Saints", 62, ACC), ("Bucs", 55, GHOST), ("Raiders", 55, GHOST), ("Dolphins", 54, GHOST),
                    ("Ravens", 53, GHOST), ("Jets", 52, GHOST), ("Panthers", 50, AMBER)], 100, "{}%", 300),
             Stats([("3.8", "aciertos (80%: 2–5)", ACC),
                    ("p = 0.92", "localía igual en dic.", AMBER),
                    ("6", "con QB suplente", NEG)])],
            takeaway="Seis equipos salen sin su quarterback titular y el modelo no lo ve. ¿Cuál es tu sorpresa?",
            style="cover", method=LEGAL_NFL + "Probabilidad compuesta: convolución de las 7 probabilidades (independientes). Localía 2010–25: 55.7% vs 55.5%. "
                                              "Bajas: reportes de lesiones del 25 dic; el modelo no ve al quarterback.", title_size=46),
        "2-nfl-nyg-det": slide(1, 6, "NFL · Lunes 28 · 19:15 CDMX · Regresión a la media",
            "Los Giants van 8-5-1 con más puntos en contra que a favor. Desde 2010, esos equipos ganan 60% después, no 71%",
            [Matchup("Giants", "8-5-1", "Lions", "11-3", sep="visitan a · récord"),
             Stats([("7-2", "Nueva York en partidos cerrados", AMBER),
                    ("p = 0.001", "frente a lo que dice su récord", AMBER),
                    ("63%", "Lions (80%: 55–71)", ACC)])],
            takeaway="Detroit lleva 52 capturas y Nueva York es de los que más permite: esperamos 3 a 4. St. Brown, en duda. ¿Le alcanza a McCarthy?",
            style="cover", method=LEGAL_NFL + "Pitagórica: PF^2.37/(PF^2.37+PA^2.37). 70 equipos con ≥ 1.5 victorias sobre su pitagórica en sus primeros 14 (2010–2025): "
                                              "96 de 161 después (60%) vs 71% de su récord, z = −3.28. Capturas: log5 con tasas por intento de pase. Bajas: ESPN, SI (25–27 dic).",
            title_size=42),
        "3-pl-eve-mci": slide(1, 6, "Premier League · Martes 29 · 14:15 CDMX · Previa en números",
            "Casi la mitad de los goles de City son de Haaland. En Everton, City gana menos de la mitad de las veces",
            [Matchup("Everton", "14.º · 18 pts", "Man City", "2.º · 34 pts", sep="recibe al"),
             Stats([("16 de 34", "goles de City que anotó Haaland", ACC),
                    ("p = 0.20", "Everton, 5 sin ganar: cabe en el azar", AMBER),
                    ("48%", "City (80%: 36–60); empate 24%", ACC)])],
            takeaway="City viene de ganar 2-1 en Newcastle; Everton no gana en cinco y no tiene a Nørgaard. ¿Se corta la racha?",
            style="cover", method=LEGAL_PL + "Everton 27%. Prueba: Monte Carlo de 5 partidos con los goles de Everton (P de no ganar ninguno = 0.20). "
                                             "Goles de Haaland: theScore. Bajas: footballdream (23 dic).", title_size=44),
        "4-pl-tot-bha": slide(1, 6, "Premier League · Martes 29 · 13:30 CDMX · ¿Cómo será el partido?",
            "Brighton recibió 11 goles en 17 partidos. Ante Tottenham, 1 de cada 3 veces no recibe ninguno",
            [Matchup("Tottenham", "11.º · 23 pts", "Brighton", "3.º · 33 pts", sep="recibe a"),
             Stats([("p = 0.003", "11 recibidos vs 24 de media (con 20 equipos: 0.06)", AMBER),
                    ("45%", "de que haya menos de 3 goles", GHOST),
                    ("53%", "Brighton (80%: 42–64)", ACC)])],
            takeaway="Tottenham anota poco (18 goles, 14.º) y tiene cinco bajas; Brighton llega sin Dunk ni Mitoma tras golear 4-0. ¿Aguanta el muro?",
            style="cover", method=LEGAL_PL + "Tottenham 24%, empate 23%. Prueba: Poisson con la media de la liga (23.8 en 17); corregida por 20 equipos, 0.06: indicio, no prueba. "
                                             "Bajas: footballdream (23 dic).", title_size=44),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
