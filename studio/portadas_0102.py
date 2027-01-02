"""xGol — portadas de las 4 ideas del 2 ene 2027. Diseño v7. Sin xgol-data (sin NBA). Cálculos: models/ideas_0102.py.
Sin resumen hoy: no hubo probabilidades fijadas para el viernes 1 de enero.
1) NFL dom 3 ene 15:25 CDMX, Eagles (4-11, eliminados, sin Hurts) en 49ers (13-2). SF 82.8% (80%: 78–87). SF 1.º neto, 5-0 en cerrados (P = 0.031).
   Si SF descansa titulares (supuesto −6): 69%. Última semana 2010–25, equipo ≥75% vs rival ≤35%: 79% (n 19) vs 76% resto (n 183), p = 0.77.
   PHI con/sin Hurts: −0.053 vs −0.097 por jugada, Welch p = 0.53. Bajas (philadelphiaeagles.com 1 ene; PhillyVoice): PHI sin Mailata, Mitchell, Moore, Shipley, Smith; Carter dudoso.
   SF sin McCaffrey, Evans, Samuel, Puni, M. Williams.
2) NFL dom 3 ene 12:00 CDMX, Giants (8-6-1) en Cowboys (5-10). DAL 54.1% (80%: 46–63). Pitagórica NYG 6.9, DAL 7.2; neto 20.º y 21.º. Cerrados NYG 7-3, DAL 2-8.
   MC con su margen: NYG 8+ V P = 0.37; DAL 5 o menos P = 0.21. NYG entra con victoria + derrota/empate de WAS; Winston titular (McCarthy pulgar); DAL eliminado (SI, 30 dic).
3) NFL dom 3 ene 12:00 CDMX, Rams (8-7) en Buccaneers (6-9, eliminados). TB 47.9% (80%: 38–58). LA neto 6.º, pitagórica 9.0, cerrados 3-5.
   LA pase por jugada con Nacua y Adams +0.026 (4) vs sin ambos +0.084 (6): Welch p = 0.72. Bajas (buccaneers.com 1 ene): LA sin Adams, Garrett, Speights; TB sin Irving, Barton, Parrish.
4) NFL dom 3 ene 12:00 CDMX, Steelers (8-6-1) en Titans (3-12). TEN 44.0% (80%: 37–51) → PIT 56% (49–63). Allar, 4.º titular del año (Fox, 31 dic); Rudolph fuera.
   PIT ataque sem 12–16 −0.166 por jugada vs −0.010 antes: Welch p = 0.071, d = −1.1 (indicio, n = 5). Con el ataque reciente TEN 53%. PIT anotó 13, 9, 13 y 6 en sus últimos 4. Defensa 4.ª.
   PIT entra con victoria + derrota de CLE o NE (Fox). Bajas (steelers.com 1 ene): PIT sin Rudolph; TEN sin Tate, Flott."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout_v7 import *
OUT = os.environ.get("XGOL_OUT", "/tmp/xgol-out/ideas0102")
LEGAL_NFL = ("Análisis independiente, no afiliado a la NFL ni a los equipos. No es recomendación de apuesta. Datos: nflverse (CC-BY 4.0; 2026, semanas 1–17). "
             "Nuestro modelo NFL: margen = ½ × (rendimiento neto por jugada local − visitante) × 61.6 jugadas + 1.5 de localía; P = Φ(margen/13.5); rango por bootstrap. "
             "Fuera de muestra 2026: 138 de 207. ")


def covers():
    return {
        "1-nfl-phi-sf": slide(1, 6, "NFL · Domingo 3 de enero · 15:25 CDMX · ¿Pesa el descanso?",
            "San Francisco gana 83 de cada 100. ¿Y si descansa a sus titulares? Aún 7 de 10",
            [Matchup("Eagles", "4-11", "49ers", "13-2", sep="visitan a · récord"),
             Stats([("1.º", "49ers por rendimiento neto", ACC),
                    ("5-0", "cerrados: pasa 1 de 32", AMBER),
                    ("83%", "49ers (80%: 78–87)", ACC)])],
            takeaway="Los Eagles ya están eliminados y juegan sin Hurts; a los 49ers les faltan McCaffrey, Evans y Samuel. En la última semana, los grandes favoritos ganan igual que siempre (79% vs 76%). ¿Cambia algo esta vez?",
            style="cover", method=LEGAL_NFL + "Eagles 17.2%; si San Francisco descansa titulares (supuesto −6 puntos) 49ers 69%. Última semana 2010–25, equipo con 75%+ de victorias vs rival con 35% o menos: "
                                              "79% (n = 19) vs 76% en semanas 6 a penúltima (n = 183); dos proporciones p = 0.77. Eagles con/sin Hurts: t de Welch p = 0.53. "
                                              "Bajas: philadelphiaeagles.com (1 ene), PhillyVoice.", title_size=42),
        "2-nfl-nyg-dal": slide(1, 6, "NFL · Domingo 3 de enero · 12:00 CDMX · Récord vs realidad",
            "8-6-1 contra 5-10… y juegan igual. Dallas gana 54 de cada 100",
            [Matchup("Giants", "8-6-1", "Cowboys", "5-10", sep="visitan a · récord"),
             Stats([("6.9 · 7.2", "victorias por sus puntos", AMBER),
                    ("7-3 · 2-8", "en cerrados: NYG · DAL", NEG),
                    ("54%", "Dallas (80%: 46–63)", ACC)])],
            takeaway="Casi la misma calidad: 20.º y 21.º por rendimiento neto. La diferencia de 3.5 victorias salió de los finales cerrados. Nueva York va a playoffs si gana y pierde Washington. ¿Se acaba la suerte justo ahora?",
            style="cover", method=LEGAL_NFL + "Giants 45.9%. Pitagórica: PF^2.37/(PF^2.37 + PC^2.37) × 15. Monte Carlo con su margen medio (200,000 temporadas): Giants 8+ victorias P = 0.37; "
                                              "Cowboys 5 o menos P = 0.21. Giants con Winston de titular (McCarthy, pulgar); Dallas eliminado (SI, 30 dic).", title_size=44),
        "3-nfl-la-tb": slide(1, 6, "NFL · Domingo 3 de enero · 12:00 CDMX · Rompemitos",
            "Sin Nacua ni Adams, el pase de los Rams no empeoró. En Tampa es un volado: 52 a 48",
            [Matchup("Rams", "8-7", "Buccaneers", "6-9", sep="visitan a · récord"),
             Stats([("6.º", "Rams por rendimiento neto", ACC),
                    ("p = 0.72", "sin sus 2 receptores: azar", GHOST),
                    ("52%", "Rams (80%: 42–62)", ACC)])],
            takeaway="Los Rams tienen puntos de 9 victorias y van 3-5 en cerrados. Necesitan ganar para seguir vivos; Tampa ya está eliminado y juega sin Irving. ¿Aparece por fin el equipo del 6.º lugar?",
            style="cover", method=LEGAL_NFL + "Buccaneers 47.9%. Pase por jugada con Nacua y Adams +0.03 (4 partidos) vs sin ambos +0.08 (6): t de Welch p = 0.72 (muestras chicas). "
                                              "Pitagórica Rams 9.0. Bajas: buccaneers.com (1 ene): Rams sin Adams, Garrett, Speights; Tampa sin Irving, Barton, Parrish. Escenarios: therams.com.", title_size=42),
        "4-nfl-pit-ten": slide(1, 6, "NFL · Domingo 3 de enero · 12:00 CDMX · Tendencia a prueba",
            "4.º quarterback y 6 puntos la semana pasada: Pittsburgh cae de 56% a 47%",
            [Matchup("Steelers", "8-6-1", "Titans", "3-12", sep="visitan a · récord"),
             Stats([("13·9·13·6", "últimos 4 partidos", NEG),
                    ("p = 0.07", "caída del ataque: indicio, no prueba", AMBER),
                    ("56%", "PIT (80%: 49–63)", ACC)])],
            takeaway="Con todo el año, Pittsburgh es favorito; con su ataque de las últimas 5 semanas, el favorito es Tennessee (53%). El novato Drew Allar debuta como titular con el pase a playoffs en juego. ¿Qué número le creemos?",
            style="cover", method=LEGAL_NFL + "Titans 44.0% (80%: 37–51). Ataque de Pittsburgh por jugada, semanas 12–16 −0.17 vs −0.01 antes: t de Welch p = 0.071, d = −1.1 (n = 5). "
                                              "Con el ataque reciente: Titans 52.9%. Defensa de Pittsburgh 4.ª. Titular y escenarios: Fox Sports (31 dic); bajas: steelers.com (1 ene): Rudolph fuera; Titans sin Tate y Flott.", title_size=42),
    }


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, im in covers().items():
        im.save(f"{OUT}/{k}.png"); im.convert("RGB").save(f"{OUT}/{k}.jpg", quality=92)
    print("ok")
