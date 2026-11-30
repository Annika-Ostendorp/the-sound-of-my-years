#!/usr/bin/env python3
"""Privates Excel-Übersichtsworkbook (Spotify, music-only) aus der Extended Streaming History.

  python3 scripts/build_overview_excel.py '<Ordner oder ZIP>' [--out Personal_Data_Overview_PHASE02_AllWorlds_PRIVATE.xlsx]

PRIVAT: nicht in Git (*.xlsx steht in .gitignore), nicht in Google Sheets hochladen.
Enthält nur Aggregate. Anteile und Fenstersummen sind Formeln, damit du Annahmen ändern kannst.
"""
import argparse, os, sys, calendar
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import LineChart, BarChart, Reference
from openpyxl.utils import get_column_letter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsmy_analysis as T
import build_world_data as W

F = "Arial"
HEAD = PatternFill("solid", fgColor="2A1B4D")
NOTE = Font(name=F, size=9, italic=True, color="666666")
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def sheet(wb, name, title, headers, rows, widths=None, note="PRIVATE · aggregated values · see START_HERE"):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = Font(name=F, size=14, bold=True)
    ws["A3"] = note; ws["A3"].font = NOTE
    for j, h in enumerate(headers, 1):
        c = ws.cell(row=4, column=j, value=h)
        c.font = Font(name=F, bold=True, color="FFFFFF"); c.fill = HEAD; c.alignment = Alignment(wrap_text=True, vertical="center")
    for i, r in enumerate(rows, 5):
        for j, v in enumerate(r, 1):
            c = ws.cell(row=i, column=j, value=v); c.font = Font(name=F, size=10)
    for j in range(1, len(headers) + 1):
        ws.column_dimensions[get_column_letter(j)].width = (widths or [])[j - 1] if widths and j <= len(widths) else 18
    ws.freeze_panes = "A5"
    return ws


def chart(ws, kind, title, cats, vals, anchor, xt, yt, first=5, last=None):
    last = last or ws.max_row
    ch = LineChart() if kind == "line" else BarChart()
    ch.title = title; ch.roundedCorners = False
    ch.x_axis.title = xt; ch.y_axis.title = yt
    ch.x_axis.delete = False; ch.y_axis.delete = False
    ch.add_data(Reference(ws, min_col=vals, min_row=4, max_row=last), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=cats, min_row=first, max_row=last))
    ch.legend = None; ch.width, ch.height = 22, 9
    ws.add_chart(ch, anchor)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("source")
    ap.add_argument("--out", default="Personal_Data_Overview_PHASE02_AllWorlds_PRIVATE.xlsx")
    a = ap.parse_args()
    ev, q, h = T.load_events(a.source)
    A = T.analyse(ev, q, h)
    first, last = A["coverage"]; cur = A["cur_year"]
    wb = Workbook(); wb.remove(wb.active)

    # START_HERE
    ws = wb.create_sheet("START_HERE")
    lines = [("THE SOUND OF MY YEARS | MUSIC-ONLY DATA OVERVIEW · ALL WORLDS", ""),
             ("ANALYSIS VERSION", f"{datetime.now():%d %B %Y} | PHASE 02 | Spotify only (YouTube/Google are no longer part of the website)"),
             ("IMPORTANT", "PRIVATE. Do not upload to Google Sheets or commit to Git."),
             ("SOURCE", "Spotify Extended Streaming History, audio files; valid music metadata and ms_played > 0, after the music-only rulebook (scripts/music_only_rulebook.json)."),
             ("TIME", "ts = playback END, converted to Europe/Berlin. Sessions: pause of at most 30 min between a play's end and the next start."),
             ("LISTEN / EARLY EXIT", "Listen = 30 s or more. Early exit = under 30 s (approximation of skipping; the export's skipped flag is incomplete)."),
             ("COVERAGE", f"{first} to {last}. {cur} is incomplete; absent months are not zero."),
             ("RULEBOOK CHECK", "Rebuilt from the earlier workbook's SPOKEN_WORD_EXCLUDED list; reproduces the earlier music-only totals within about 0.05 %."),
             ("PERSONAL vs RECORDED", "Recorded playback is evidence of listening, not of emotions, events or a first-ever listen."),
             ("SHEETS", "YEARS, MONTHS, HOURS, WEEKDAY_HOUR, TOP_ARTISTS, TIME_WINDOWS, ARTIST_MONTHS, CO_LISTENING, ERAS, DEJA_VU, RETURNING, FIRST_SPARK, INVISIBLE_FAV, SESSIONS, SEASONS_SKIPS, HYPOTHESIS_CHECK, SPOKEN_WORD_EXCLUDED")]
    for i, (k, v) in enumerate(lines, 1):
        ws.cell(row=i * 2 - 1 if i > 1 else 1, column=1, value=k).font = Font(name=F, bold=True, size=14 if i == 1 else 10)
        if v:
            ws.cell(row=i * 2 - 1, column=2, value=v).font = Font(name=F, size=10)
    ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 130

    ex_ev, ex_min = q.get("_excl", {}), q.get("_excl_min", {})
    sheet(wb, "INVENTORY", "INVENTORY", ["Source", "First date", "Last date", "Usable events", "Inclusion"],
          [["Spotify Extended Streaming History", str(first), str(last), len(ev), "Music-only playback events after rulebook"]], [34, 14, 14, 16, 60])
    sheet(wb, "DATA_QUALITY", "DATA QUALITY", ["Processing step", "Playback events", "Definition"],
          [["All Spotify audio-file records", q["all"], "Rows in the audio JSON files"],
           ["Missing/invalid records", q["invalid"], "Missing metadata, non-positive duration or invalid timestamp"],
           ["Removed by music-only rulebook", q.get("excluded", 0), "Spoken-word and chosen non-music labels"],
           ["Music listening events retained", "=B5-B6-B7", "Check: equals usable events in INVENTORY"]], [40, 18, 70])

    rows = []
    for i, (y, (tot, n, rm)) in enumerate(A["years"].items(), 5):
        rows.append([y, round(tot, 1), round(rm, 1), f"=IFERROR(C{i}/B{i},0)", n])
    ws = sheet(wb, "YEARS", "YEARS", ["Year", "Music minutes", "RAYE minutes", "RAYE share", "Playback events"], rows)
    for r in range(5, 5 + len(rows)): ws.cell(row=r, column=4).number_format = "0.0%"
    chart(ws, "bar", "Music minutes per year", 1, 2, "G4", "Year", "Minutes")

    months = sorted(A["month_min"])
    rows = [[m, round(A["month_min"][m], 1), round(A["raye_month"].get(m, 0), 1), f"=IFERROR(C{i}/B{i},0)", A["month_ev"][m], A["month_days"][m]]
            for i, m in enumerate(months, 5)]
    ws = sheet(wb, "MONTHS", "MONTHS (all observed months)", ["Month", "Music minutes", "RAYE minutes", "RAYE share", "Playback events", "Days with listening"], rows)
    for r in range(5, 5 + len(rows)): ws.cell(row=r, column=4).number_format = "0.0%"
    chart(ws, "line", "Music minutes per month", 1, 2, "H4", "Month", "Minutes")

    hrows = [[f"{hh:02d}:00", round(A["hours_end_cur"].get(hh, (0, 0))[0], 1), A["hours_end_cur"].get(hh, (0, 0))[1], hh] for hh in range(24)]
    ws = sheet(wb, "HOURS", f"HOURS {cur} (hour of playback end)", ["Clock hour", "Music minutes", "Playback events", "Hour (number)"], hrows)
    chart(ws, "bar", f"Listening by hour, {cur}", 1, 2, "F4", "Hour", "Minutes")
    wh = A["weekday_hour"]
    ws = sheet(wb, "WEEKDAY_HOUR", "WEEKDAY x HOUR (all years, minutes by hour of end)", ["Hour"] + DAYS,
               [[f"{hh:02d}:00"] + [round(float(wh[d, hh]), 1) for d in range(7)] for hh in range(24)])
    top26 = A["art_year"][cur].most_common(30)
    rows = [[i + 1, n, round(m, 1)] for i, (n, m) in enumerate(top26)]
    ws = sheet(wb, "TOP_ARTISTS", f"TOP ARTISTS {cur} and ALL-TIME", [f"Rank {cur}", f"Artist {cur}", f"Minutes {cur}", "", "Rank all-time", "Artist all-time", "Minutes all-time"],
               [r + ["", i + 1, n, round(m, 1)] for i, (r, (n, m)) in enumerate(zip(rows, A["artist_total_min"].most_common(30)))], [10, 26, 14, 3, 12, 26, 16])
    sheet(wb, "TIME_WINDOWS", "TIME WINDOWS (hypothesis 2)", ["Time window", "First hour", "Last hour", "Hours included", "Music minutes", "Minutes per hour slot"],
          [["Morning & afternoon", 7, 16, "=C5-B5+1", "=SUMIFS(HOURS!B5:B28,HOURS!D5:D28,\">=\"&B5,HOURS!D5:D28,\"<=\"&C5)", "=IFERROR(E5/D5,0)"],
           ["Evening", 17, 22, "=C6-B6+1", "=SUMIFS(HOURS!B5:B28,HOURS!D5:D28,\">=\"&B6,HOURS!D5:D28,\"<=\"&C6)", "=IFERROR(E6/D6,0)"]],
          note="Windows editable (blue cells = hours). Minutes are assigned to the hour in which playback ended.")
    wb["TIME_WINDOWS"]["F5"].number_format = wb["TIME_WINDOWS"]["F6"].number_format = "0.0"
    for c in ("B5", "C5", "B6", "C6"): wb["TIME_WINDOWS"][c].font = Font(name=F, color="0000FF")

    # Artist x month ranks
    ms26 = [m for m in months if m.startswith(str(cur))]
    rows = []
    for rk in range(15):
        row = [rk + 1]
        for m in ms26:
            lst = A["art_month"][m].most_common(15)
            row.append(f"{lst[rk][0]} ({lst[rk][1]:.0f})" if rk < len(lst) else "")
        rows.append(row)
    sheet(wb, "ARTIST_MONTHS", f"ORBITAL ARTIST RACE · top 15 per month {cur} (minutes)", ["Rank"] + ms26, rows, [8] + [26] * len(ms26))
    rows = []
    for p in W.PERIODS_PUBLIC:
        for art in ("RAYE", "Dagny", "Amma", "Absolutely", "Agnes", "Astrid S"):
            v = A["neighbours"].get(p, {}).get(art)
            if v:
                for b, sh, sc, lf in v["near"][:6]:
                    rows.append([p, art, v["sessions"], b, sh, sc, lf])
    sheet(wb, "CO_LISTENING", "MUSICAL NEIGHBOURS · same-session co-listening", ["Period", "Artist", "Sessions with artist", "Neighbour", "Shared sessions", "Strength (shared/sqrt(nA*nB))", "Lift"], rows,
          [10, 16, 18, 24, 16, 24, 10], note="Not musical similarity. Lift > 1: together more often than listening frequency alone would predict.")
    sheet(wb, "ERAS", "ERAS (data-driven segments)", ["Era", "From", "To", "Months", "Minutes", "Top artists (share)", "New in this era", "Your name for this era"],
          [[e["id"], e["from"], e["to"], e["months"], e["minutes"], ", ".join(f"{n} {s:.0%}" for n, _, s in e["top"][:4]), ", ".join(e["rising"]), ""] for e in A["eras"]],
          [10, 10, 10, 9, 10, 70, 40, 30], note="Hellinger distance on artist shares, dynamic programming, min 4 months per era. Naming is yours; fill the last column.")
    sheet(wb, "DEJA_VU", "MUSICAL DEJA VU · top 40 time twins", ["Day (current year)", "Twin day", "Similarity", "Similarity without strongest shared artist", "Strongest shared artist", "Shared artists"],
          [[str(d["a"]), str(d["b"]), round(d["cos"], 3), round(d["cosWithoutTop"], 3), d["sharedTop"], d["shared"]] for d in A["deja"][:40]], [18, 14, 12, 26, 26, 14],
          note=f"{A['eligible_days']} eligible days (45+ min, 5+ artists, no artist above 50%). Twin at least 365 days earlier.")
    strong = sorted([r for r in A["returning_all"] if r["ret_days90"] >= 3 and r["ret_min"] >= 8], key=lambda r: -r["gap"])
    sheet(wb, "RETURNING", f"RETURNING SONGS ({len(strong)} strong of {len(A['returning_all'])} with a 365+ day gap)",
          ["Song", "Artist", "First played", "Last before return", "Return", "Gap (days)", "Minutes in 30 days after", "Minutes in first 30 days", "Listening days in 90 days", "Same-session other tracks", "Artist tracks within 14 days"],
          [[r["title"], r["artist"], str(r["first"]), str(r["last_before"]), str(r["ret"]), r["gap"], round(r["ret_min"], 1), round(r["spark_min"], 1), r["ret_days90"],
            A["aftermath"][r["uri"]]["sameSession"], A["aftermath"][r["uri"]]["artistTracks14d"]] for r in strong[:150]], [34, 22, 12, 14, 12, 10, 14, 14, 14, 14, 14],
          note="A recorded gap is not proof that a song was forgotten. Listen = 30 s or more.")
    types = W.classify_songs(A); tot = sum(len(v) for v in types.values())
    ws = sheet(wb, "FIRST_SPARK", "THE FIRST SPARK · how songs develop (songs with 8+ listens)", ["Type", "Songs", "Share", "Top example", "Artist"],
               [[k, len(types.get(k, [])), f"=B{5 + i}/SUM($B$5:$B$9)", (max(types[k], key=lambda r: r["minutes"])["title"] if types.get(k) else ""),
                 (max(types[k], key=lambda r: r["minutes"])["artist"] if types.get(k) else "")] for i, k in enumerate(["immediate", "slow", "lasting", "returning", "other"])], [14, 10, 10, 44, 24])
    for r in range(5, 10): ws.cell(row=r, column=3).number_format = "0.0%"
    sheet(wb, "INVISIBLE_FAV", "THE INVISIBLE FAVOURITES", ["Song", "Artist", "Months present", "Years", "Listens", "Minutes", "From", "To"],
          [[r["title"], r["artist"], r["months"], r["years"], r["listens"], r["minutes"], r["from"], r["to"]] for r in W.invisible_favourites(A)], [40, 24, 14, 8, 10, 10, 8, 8],
          note="25+ listens, 16+ months, 3+ years, never in a monthly top ten of songs.")
    S = A["sessions"]
    import numpy as np
    spans = [(s["end"] - s["start"]).total_seconds() / 60 for s in S]
    bins = [(0, 5), (5, 15), (15, 30), (30, 60), (60, 120), (120, 240), (240, 1e9)]
    rows = [[f"{lo}-{hi if hi < 1e9 else '+'} min", sum(1 for x in spans if lo <= x < hi)] for lo, hi in bins]
    ws = sheet(wb, "SESSIONS", f"LISTENING SESSIONS ({len(S)} sessions, gap 30 min)", ["Duration", "Sessions"], rows, [18, 12])
    chart(ws, "bar", "Session duration", 1, 2, "D4", "Duration", "Sessions", last=11)
    ws.cell(row=14, column=1, value="Median session (min)").font = Font(name=F, bold=True); ws.cell(row=14, column=2, value=round(float(np.median(spans)), 1))
    starts = [0] * 24
    for s in S: starts[s["start"].hour] += 1
    ws.cell(row=16, column=1, value="Hour of session start").font = Font(name=F, bold=True); ws.cell(row=16, column=2, value="Sessions").font = Font(name=F, bold=True)
    for hh in range(24):
        ws.cell(row=17 + hh, column=1, value=f"{hh:02d}:00"); ws.cell(row=17 + hh, column=2, value=starts[hh])
    ws = sheet(wb, "SEASONS_SKIPS", "SEASONS and EARLY EXITS (skips)", ["Calendar month", "Minutes per day (avg " + f"{A['full_years'][0]}-{A['full_years'][-1]})", "", "Hour", "Share of plays under 30 s"],
               [[calendar.month_abbr[m], round(v, 1), "", f"{m - 1:02d}:00" if m <= 24 else "", None] for m, v in A["season_months"].items()], [16, 22, 3, 10, 22])
    for hh in range(24):
        ws.cell(row=5 + hh, column=4, value=f"{hh:02d}:00"); c = ws.cell(row=5 + hh, column=5, value=(round(float(A["early_by_hour"][hh] / A["ev_by_hour"][hh]), 3) if A["ev_by_hour"][hh] else None)); c.number_format = "0.0%"
    chart(ws, "line", "Minutes per day by calendar month", 1, 2, "H4", "Month", "Minutes per day", last=16)
    # Hypothesis check (Formeln)
    r2026 = A["art_year"][cur]["RAYE"]; tot26 = A["years"][cur][0]
    ws = sheet(wb, "HYPOTHESIS_CHECK", "HYPOTHESIS CHECK (Spotify)", ["ID", "Expectation", "Value A", "Value B", "Result", "Note"],
               [["S1", "RAYE in top 3 by minutes in 2026", r2026, A["art_year"][cur].most_common(3)[2][1], '=IF(C5>=D5,"supported","contradicted")', "A = RAYE minutes, B = minutes of the #3 artist."],
                ["S2", "07-16 more listening time than 17-22", "=TIME_WINDOWS!F5", "=TIME_WINDOWS!F6", '=IF(C6>D6,"supported","contradicted")', "Per clock-hour slot, because windows have 10 and 6 hours."],
                ["S3", "RAYE share Jan-Nov 2026 > 2025", None, None, '=IF(C7>D7,"supported (matched period)","contradicted")', "A = share 2026, B = share 2025, Jan 1 to the day before the export ends; not a full Jan-Nov result."]],
               [8, 44, 16, 16, 28, 80])
    m25 = m26 = t25 = t26 = 0.0
    cut = (last.month, last.day - 1 if last.day > 1 else 1)
    for e in ev:
        d = e["end"]
        if (d.month, d.day) <= cut:
            if d.year == cur: t26 += e["min"]; m26 += e["min"] * (e["artist"] == "RAYE")
            elif d.year == cur - 1: t25 += e["min"]; m25 += e["min"] * (e["artist"] == "RAYE")
    ws["C7"], ws["D7"] = m26 / t26, m25 / t25
    ws["C7"].number_format = ws["D7"].number_format = "0.00%"
    for r in (5, 6): ws.cell(row=r, column=3).number_format = ws.cell(row=r, column=4).number_format = "#,##0.0"
    sheet(wb, "SPOKEN_WORD_EXCLUDED", "REMOVED BY RULEBOOK", ["Excluded artist / show", "Excluded minutes", "Excluded events"],
          [[n, round(m, 1), ex_ev.get(n, 0)] for n, m in sorted(ex_min.items(), key=lambda t: -t[1])], [40, 18, 16])
    wb.save(a.out); print("geschrieben:", a.out)


if __name__ == "__main__":
    main()
