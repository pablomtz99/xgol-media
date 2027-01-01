"""xGol — portadas de las 4 ideas del 1 ene 2027. Diseño v7. Sin xgol-data (sin NBA). Cálculos: models/ideas_0101.py.
1) NFL dom 3 ene 12:00 CDMX, Bills (13-2) en Dolphins (1-14). Modelo NFL: MIA 29.5% (80%: 25–35). MIA pitagórica 3.3 V; P(≤1 de 15 | su nivel) = 0.13; cerrados 1-6.
   BUF pitagórica 10.1; cerrados 8-2: P(≥8 de 10 | 50%) = 0.055. Bajas BUF: Moore, Knox no entrenaron jue; Kincaid (SI, 31 dic). MIA: menores (Dolphins Wire, 31 dic). Sem 11: BUF 26-9.
2) NFL dom 3 ene 12:00 CDMX, Seahawks (10-5) en Panthers (9-6). CAR 51.1% (80%: 42–61). CAR 30 balones recuperados (1.º). SEA def 3.ª. SEA neto últimas 4 +0.247 vs +0.064: Welch p = 0.12.
   CAR ya clasificado (panthers.com 30 dic); SEA no. Bajas SEA: Jobe, D. Lawrence, Q. Nelson no entrenaron jue (seahawks.com 31 dic). CAR: D. Lewis, Waller no entrenaron.
3) NFL dom 3 ene 12:00 CDMX, Vikings (10-5) en Jets (6-9). NYJ 55.2% (80%: 46–64). MIN ataque 25.º, defensa 5.º; NYJ cerrados 2-6 (P ≤2 de 8 = 0.145). Smith (rodilla) limitado (Memesita/Daily Norseman 1 ene); sin él, NYJ 46%.
4) Premier sáb 2 ene 09:00 CDMX, Liverpool (4.º, 33) vs Coventry (17.º, 16). Europa v0: LIV 72 / E 17 / COV 11 (80% LIV 61–82). Con bajas (supuesto) 66%.
   Liverpool 12 goles en 9 en casa vs 17 en 9 fuera (The False 9): P(≤12 de 29 | localía) = 0.11 → no significativo. Bajas (Sports Mole 31 dic, The False 9 1 ene)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas0101")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: footballwebpages y Sky (tras el 30 dic; 18 partidos por equipo). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango 80% por remuestreo. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–17). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 138 de 207. ")


def covers():
    return {
        "1-nfl-buf-mia": slide(1, 6, "NFL · Domingo 3 de enero · 12:00 CDMX · Récord vs realidad",
            "Miami va 1-14 pero juega como 3-12: nuestro modelo le da 3 de cada 10",
            [Matchup("Bills", "13-2", "Dolphins", "1-14", sep="visitan a · récord"),
             Stats([("1-6", "Miami en finales por 8 o menos", NEG),
                    ("8-2", "Buffalo en esos: pasa 1 en 18", AMBER),
                    ("29.5%", "Dolphins (80%: 25–35)", ACC)])],
            takeaway="Los dos récords son extremos y los dos exageran: Buffalo tiene puntos de 10 victorias, Miami de 3. ¿El peor equipo puede con el mejor récord?",
            style="cover", method=LEGAL_NFL + "Bills 70.5%; con Buffalo sin Moore, Knox y Kincaid (supuesto −1.5) Dolphins 33.5%. Pitagórica: PF^2.37/(PF^2.37 + PC^2.37). "
                                              "Binomial: 8+ de 10 cerrados con 50% (P = 0.055); Miami 1 o menos de 15 con su nivel (P = 0.13). Bajas: SI, Dolphins Wire (31 dic).", title_size=42),
        "2-nfl-sea-car": slide(1, 6, "NFL · Domingo 3 de enero · 12:00 CDMX · ¿Racha o casualidad?",
            "Seattle ganó sus últimos 4 por 17. En Carolina, aun así, es un volado: 51 a 49",
            [Matchup("Seahawks", "10-5", "Panthers", "9-6", sep="visitan a · récord"),
             Stats([("30", "robos de balón de Carolina: 1.º", ACC),
                    ("p = 0.12", "racha de Seattle: cabe en el azar", GHOST),
                    ("51%", "Panthers (80%: 42–61)", ACC)])],
            takeaway="Carolina ya está en playoffs; Seattle todavía no y llega sin Jobe, Lawrence ni Nelson en la práctica del jueves. ¿Pesa más la necesidad o la defensa que roba balones?",
            style="cover", method=LEGAL_NFL + "Seahawks 48.9%; con bajas de Seattle (supuesto −1.5) Panthers 55.5%. Racha: rendimiento neto por partido, últimas 4 (+0.25) vs antes (+0.06), t de Welch p = 0.12. "
                                              "P(final por 8 o menos) = 45%. Reportes: seahawks.com (31 dic), panthers.com (30 dic).", title_size=42),
        "3-nfl-min-nyj": slide(1, 6, "NFL · Domingo 3 de enero · 12:00 CDMX · ¿Cómo será el partido?",
            "Minnesota va 10-5 con el 25.º ataque de la NFL. Su defensa (5.ª) carga al equipo",
            [Matchup("Vikings", "10-5", "Jets", "6-9", sep="visitan a · récord"),
             Stats([("2-6", "Jets en partidos cerrados (pasa 1 de cada 7)", AMBER),
                    ("3.5", "capturas por partido de Minnesota", ACC),
                    ("55%", "Jets (80%: 46–64)", ACC)])],
            takeaway="Si Geno Smith (rodilla) no puede, los Jets bajan a 46%. ¿La defensa de Minnesota basta para amarrar su lugar en playoffs?",
            style="cover", method=LEGAL_NFL + "Vikings 44.8%; sin Smith (supuesto −3) Jets 46.4%. Minnesota: pitagórica 8.9 victorias (tiene 10). Binomial: Jets 2 o menos de 8 cerrados con 50% (P = 0.145). "
                                              "Reporte: Daily Norseman vía Memesita (1 ene): Smith limitado mié y jue.", title_size=42),
        "4-pl-liv-cov": slide(1, 6, "Premier League · Sábado 2 de enero · 09:00 CDMX · Rompemitos",
            "Liverpool anota menos en Anfield (12) que fuera (17). ¿Ya no pesa? No tan rápido",
            [Matchup("Liverpool", "4.º · 33 pts", "Coventry", "17.º · 16 pts", sep="recibe a"),
             Stats([("p = 0.11", "12 de 29 goles en casa: azar", GHOST),
                    ("2.1", "Coventry recibe fuera, por partido", NEG),
                    ("72%", "Liverpool (80%: 61–82); empate 17%", ACC)])],
            takeaway="Liverpool viene de meter 5 en Villa, pero podría jugar sin Van Dijk, Gravenberch ni Ekitike. ¿Vuelve a pesar Anfield?",
            style="cover", method=LEGAL_PL + "Coventry 11%; con bajas de Liverpool (supuesto −10% ataque, +10% en contra) 66%. Prueba: binomial de goles en casa con localía de +0.30 (P de 12 o menos de 29 = 0.11). "
                                             "Goles casa/fuera y bajas: The False 9 (1 ene), Sports Mole (31 dic).", title_size=40),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
