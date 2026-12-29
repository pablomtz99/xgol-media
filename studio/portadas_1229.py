"""xGol — portadas de las 4 ideas del 29 dic. Diseño v7. Sin xgol-data. Cálculos: models/ideas_1229.py.
1) NBA mar 29 19:00 CDMX, Bucks (5-28, 0-10, 1-15 fuera) en Thunder (18-14; ESPN 401910216). Diferencia MIL −10.5 → 5.1 V esperadas (tiene 5): no es mala suerte.
   Con su nivel 2025-26 (32 V), P(≤5 de 33) = 0.0014 (1 en 735). OKC 73% (80%: 64–81); sin bajas 84%. Bajas: OKC sin J. Williams, Holmgren, Wallace, Mitchell,
   Sorber, Jaylin Williams (supuesto −7); SGA fuera del reporte (NBC, CBS 28 dic). MIL sin Turner (−1.5); Kuzma, Jaquez en duda (ESPN). MIL: una derrota 26–28 dic sin marcador verificado → margen medio imputado.
2) NFL jue 31 19:15 CDMX, Ravens (5-9-1) en Bengals (10-5). Modelo NFL: CIN 64% (80%: 56–71); solo con partidos de BAL sin Jackson: 70%.
   BAL rendimiento por jugada con Jackson +0.174 (4 partidos) vs −0.101 sin él (11): Welch t = 4.43, p = 0.001, d = 2.3. CIN ganó 35-13 en Baltimore (sem 7).
   Burrow (costillas) participación completa el lunes (bengals.com 28 dic). Brissett, titular desde la semana 10 (nflverse).
3) Premier mié 30 13:30 CDMX, Man Utd (17.º, 14) vs Sunderland (15.º, 17). Europa v0: MUN 41 / E 25 / SUN 33 (80% MUN 30–54). SUN 4 sin perder con 16 GF/25 GC:
   P(4 sin perder | sus goles) = 0.065. Ambos anotan 57%. Bajas (Khelnow 28 dic, Sports Mole 26 dic): MUN sin Sesko, Ugarte, Baleba, Yoro; SUN sin Xhaka, Brobbey, Talbi; Angulo suspendido.
4) Premier mié 30 14:15 CDMX, Ipswich (20.º, 13) vs Chelsea (8.º, 26). Europa v0: IPS 27 / E 24 / CHE 49 (80% CHE 36–62); sin João Pedro (supuesto −10%) 45%.
   Partidos de Chelsea: 63 goles en 17 (3.7) vs 47.5 de media: P = 0.018; con 20 equipos 0.30 → indicio. 3+ goles 54%. Bajas (Sports Mole 28 dic, The False 9 29 dic):
   CHE sin James, Hato, Anselmino, Emegha; João Pedro duda (rodilla); IPS sin Palacios, Furlong; Aluko interino."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1229")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: TUDN, AP, theScore (tras el 27 dic; 17 partidos por equipo). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango 80% por remuestreo. ")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–16). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 137 de 206. ")
LEGAL_NBA = ("Análisis independiente, no afiliado a la NBA ni a los equipos. No es recomendación de apuesta. Récords y bajas: ESPN, NBC Sports, CBS Sports (28 dic). "
             "Nuestro modelo NBA v1: diferencia de puntos por partido + 90% del nivel de 2025-26 (peso 16 partidos), localía +2, σ 14.7; bajas como supuesto (OKC −7, MIL −1.5). ")


def covers():
    return {
        "1-nba-mil-okc": slide(1, 6, "NBA · Martes 29 · 19:00 CDMX · Regresión a la media",
            "Los Bucks van 5-28 y no es mala suerte: su diferencia de puntos dice 5 victorias",
            [Matchup("Bucks", "5-28", "Thunder", "18-14", sep="visitan a · récord"),
             Stats([("1 en 735", "un 5-28 si fueran el equipo de 2025-26", NEG),
                    ("0-10", "Milwaukee en sus últimos 10", AMBER),
                    ("73%", "Thunder (80%: 64–81)", ACC)])],
            takeaway="Vuelve Gilgeous-Alexander, pero Oklahoma City sigue sin seis. ¿Se corta la racha de 10 derrotas de Milwaukee?",
            style="cover", method=LEGAL_NBA + "Victorias esperadas por diferencia: (41 + 2.7 × diferencia)/82 × partidos = 5.1. "
                                              "Prueba binomial con el nivel de 2025-26 (41% por partido): P(≤5 de 33) = 0.0014. Sin bajas, Thunder 84%.", title_size=46),
        "2-nfl-bal-cin": slide(1, 6, "NFL · Jueves 31 · 19:15 CDMX · Prueba de hipótesis",
            "Con Lamar Jackson, cada jugada de Baltimore sumaba. Sin él, resta. Y no es azar",
            [Matchup("Ravens", "5-9-1", "Bengals", "10-5", sep="visitan a · récord"),
             Stats([("p = 0.001", "4 partidos con Jackson vs 11 sin él", AMBER),
                    ("64% → 70%", "Bengals; con solo los partidos sin Jackson", ACC),
                    ("35-13", "Cincinnati en Baltimore (sem. 7)", GHOST)])],
            takeaway="Brissett es titular desde la semana 10 y Burrow entrena completo pese a las costillas. ¿Cincinnati cierra el año con otra paliza?",
            style="cover", method=LEGAL_NFL + "Bengals 64% (80%: 56–71). Prueba: t de Welch sobre el rendimiento por jugada de Baltimore por partido "
                                              "(+0.17 con Jackson, −0.10 sin él; t = 4.43, tamaño del efecto d = 2.3). Reporte de lesiones: bengals.com (28 dic).", title_size=44),
        "3-pl-mun-sun": slide(1, 6, "Premier League · Miércoles 30 · 13:30 CDMX · ¿Racha o casualidad?",
            "Sunderland lleva 4 sin perder con goles de equipo de abajo. Eso pasa 1 de cada 15 veces",
            [Matchup("Man Utd", "17.º · 14 pts", "Sunderland", "15.º · 17 pts", sep="recibe a"),
             Stats([("p = 0.065", "4 sin perder con 16 goles a favor y 25 en contra", AMBER),
                    ("57%", "de que anoten los dos", GHOST),
                    ("41%", "Man Utd (80%: 30–54); empate 25%", ACC)])],
            takeaway="United sin Sesko, Ugarte, Baleba ni Yoro; Sunderland sin Xhaka y con Angulo suspendido. ¿Quién sale del fondo?",
            style="cover", method=LEGAL_PL + "Sunderland 33%. Prueba: Monte Carlo de 4 partidos con los goles por partido de Sunderland (P de no perder ninguno = 0.065). "
                                             "Bajas: Khelnow (28 dic), Sports Mole (26 dic).", title_size=44),
        "4-pl-ips-che": slide(1, 6, "Premier League · Miércoles 30 · 14:15 CDMX · ¿Cómo será el partido?",
            "Los partidos de Chelsea traen 3.7 goles. En Ipswich, más de la mitad pasan de 2",
            [Matchup("Ipswich", "20.º · 13 pts", "Chelsea", "8.º · 26 pts", sep="recibe al"),
             Stats([("63", "goles en los 17 partidos de Chelsea (media: 47.5)", ACC),
                    ("p = 0.30", "corregido por 20 equipos: indicio, no prueba", AMBER),
                    ("49%", "Chelsea (80%: 36–62); sin João Pedro, 45%", ACC)])],
            takeaway="João Pedro metió tres en Coventry y ahora está en duda por la rodilla. Ipswich, colista y con técnico interino. ¿Fiesta de goles?",
            style="cover", method=LEGAL_PL + "Ipswich 27%, empate 24%. 3 o más goles: 54%. Prueba: Poisson con la media de la liga (P = 0.018 sola; 0.30 con 20 equipos). "
                                             "Bajas: Sports Mole (28 dic), The False 9 (29 dic); sin João Pedro como supuesto −10% de goles de Chelsea.", title_size=44),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
