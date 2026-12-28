"""xGol — portadas de las 4 ideas del 28 dic (Premier J18, 29–30 dic). Diseño v7. Sin xgol-data. Cálculos: models/ideas_1228.py.
Tabla tras el 27 dic: TUDN (tras el 26) + Man Utd 2-0 Forest, Coventry 1-3 Chelsea (AP), Palace 1-1 Arsenal (theScore/ESPN/NBC). Horarios: legz + footballdream (19:30/20:15 GMT).
1) Hull–Leeds mar 29 13:30 CDMX: HUL 42 / E 25 / LEE 33 (80% HUL 33–53). Leeds 14 GC (2.ª defensa) vs 23.8: P = 0.022 (con 20 equipos 0.36 → no). Hull 17 GC (4.ª). <3 goles 47%.
2) Villa–Liverpool mié 30 14:15 CDMX: AVL 45 / E 25 / LIV 30 (80% AVL 34–57); con bajas de LIV (supuesto −10% ataque, +5% recibidos) 50%. Villa 7 empates: P(≥7 | goles) = 0.07.
   LIV sin Ekitiké, Gravenberch, Bradley, Endo; Kerkez suspendido; Van Dijk 25% (footballdream/FPL 28 dic).
3) Fulham–Arsenal mié 30 13:30 CDMX: FUL 22 / E 23 / ARS 55 (80% ARS 44–66). ARS 38 pts vs 33 por goles (P = 0.20). Fulham 15 GF (el menor de la liga). Saka, regreso esperado 30 dic.
4) Carrera J18 (Monte Carlo de 4 partidos): ventaja de Arsenal media 3.8; P(≥4) 63%; P(≤1) 11%. Brighton: mejor DG (+25), 33 pts vs 39.6 por goles; P(≤33) = 0.094 (indicio débil)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas1228")
LEGAL_PL = ("Análisis independiente, no afiliado a la Premier League ni a los clubes. No es recomendación de apuesta. Tabla: TUDN, AP, theScore (tras el 27 dic; 17 partidos por equipo). "
            "Modelo xGol Europa v0: fuerza = diferencia de goles/(PJ + 8); goles Poisson; localía +0.30; rango 80% por remuestreo. Bajas: footballdream/FPL (28 dic). ")


def covers():
    return {
        "1-pl-hul-lee": slide(1, 6, "Premier League · Martes 29 · 13:30 CDMX · ¿Cómo será el partido?",
            "La 2.ª y la 4.ª mejor defensa de la liga. Casi 1 de cada 2 veces, menos de 3 goles",
            [Matchup("Hull", "9.º · 25 pts", "Leeds", "6.º · 27 pts", sep="recibe a"),
             Stats([("14", "goles recibidos por Leeds en 17 (media: 24)", ACC),
                    ("p = 0.36", "corregido por 20 equipos: puede ser azar", AMBER),
                    ("42%", "Hull (80%: 33–53); empate 25%", ACC)])],
            takeaway="Leeds recibe poco, pero con 20 equipos alguno tenía que salir así. ¿Muro real o racha?",
            style="cover", method=LEGAL_PL + "Leeds 33%. Prueba: Poisson con la media de la liga (P = 0.022 sola; 0.36 con 20 equipos). Menos de 3 goles: 47%.", title_size=46),
        "2-pl-avl-liv": slide(1, 6, "Premier League · Miércoles 30 · 14:15 CDMX · Previa en números",
            "Liverpool llega sin cinco y con Van Dijk en duda. Con esas bajas, Villa gana 1 de cada 2",
            [Matchup("Aston Villa", "5.º · 28 pts", "Liverpool", "4.º · 30 pts", sep="recibe al"),
             Stats([("45% → 50%", "Villa sin y con las bajas de Liverpool", ACC),
                    ("31", "goles de Villa: 4.º ataque de la liga", GHOST),
                    ("p = 0.07", "7 empates de Villa: casi raro, no tanto", AMBER)])],
            takeaway="Sin Ekitiké, Gravenberch, Bradley ni Endo; Kerkez suspendido. ¿Le alcanza a Liverpool para no soltar el 4.º lugar?",
            style="cover", method=LEGAL_PL + "Villa 45% (80%: 34–57), empate 25%, Liverpool 30%. Bajas como supuesto: −10% goles de Liverpool, +5% recibidos. "
                                             "Prueba: Monte Carlo de 17 partidos con los goles de Villa (P de 7+ empates).", title_size=44),
        "3-pl-ful-ars": slide(1, 6, "Premier League · Miércoles 30 · 13:30 CDMX · Regresión a la media",
            "Arsenal suma 38 puntos con goles de 33. Contra el peor ataque de la liga, gana 55 de cada 100",
            [Matchup("Fulham", "18.º · 13 pts", "Arsenal", "1.º · 38 pts", sep="recibe al"),
             Stats([("+5", "puntos de Arsenal sobre lo que dicen sus goles", AMBER),
                    ("15", "goles de Fulham: el menor de la liga", NEG),
                    ("55%", "Arsenal (80%: 44–66)", ACC)])],
            takeaway="Arsenal empató en Selhurst Park y Saka podría volver. ¿Responde el líder o Fulham saca su tercer triunfo?",
            style="cover", method=LEGAL_PL + "Fulham 22%, empate 23%. Puntos esperados por goles: Monte Carlo de 17 partidos (Arsenal 33.0; P de 38 o más = 0.20).", title_size=44),
        "4-pl-titulo": slide(1, 6, "Premier League · Jornada 18 · 29 y 30 de diciembre · Monte Carlo",
            "Arsenal le saca 4 a City. Tras esta jornada, 1 de cada 9 veces queda a 1 punto o menos",
            [HBars([("Arsenal gana", 55, ACC), ("City gana", 48, GHOST), ("Brighton gana", 53, GHOST)], 100, "{}%", 300),
             Stats([("63%", "ventaja de 4 o más tras la jornada", ACC),
                    ("+25", "Brighton: mejor diferencia, 3.º en la tabla", AMBER),
                    ("40 vs 33", "puntos de Brighton por goles vs reales (p = 0.09)", AMBER)])],
            takeaway="Por goles, Brighton sería líder. Por puntos, Arsenal va 5 arriba. ¿Quién cierra el año en la cima?",
            style="cover", method=LEGAL_PL + "Monte Carlo de Fulham–Arsenal, Everton–City y Tottenham–Brighton (400,000 corridas, independientes). "
                                             "Brighton 33 puntos vs 39.6 esperados por goles: P = 0.094; indicio débil, no prueba.", title_size=44),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
