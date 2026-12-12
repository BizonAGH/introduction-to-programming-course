# Lab 08 notes

## In class

- POMM arrow direction and the signs that support it - arrow points to the left and slightly upp. Value of delta_east_mm -37.706 and delta_north_mm 10.535.
- How I checked the station location match - map_rows = offsets.merge(locations, on="station_id", how="left", validate="one_to_one") joins each offset row to data/stations.csv on station_id and enforces a strict one-to-one match. After this missing = map_rows.loc[map_rows[["east_km", "north_km"]].isna().any(axis=1), "station_id"] checks for missing coordinates and if there are some than valueerror is raised. I also checked on the parkfield_offsets.csv file if the stations are plotted correctly
- CAND's missing comparison date and how the map shows it - estimate_offset() called in summarize_stations returned none when a station has no usable observation on 2004-09-27 or 2004-09-29 and is assigned status = "comparison unavailable". On the map it is shown as a grey circle outline.

## Homework

### D. Fault trace

- What could appear if I plotted all fault rows as one line - plotting every row in a single plt.plot() call without separating by segment_id would draw straight lines connecting the end of one line to the start of the next. Instead of showing distinct strands we would get long connecting lines.
- Two stations near the fault, their signed offsets, and how their directions compare
LAND: delta_east_mm -35.446, delta_north_mm 33.787
MIDA: delta_east_mm 22.872, delta_north_mm -45.379
Their values of offsets are opposite showing  that on two sides of the fault the stations will have oposite directions. 

### E. Date arguments

- One error I got from a date test and what caused it
map_offsets.py: error: --before must be earlier than --after.
The if args.before >= args.after: check was triggered in parse_args(), which caught that --before was not earlier than --after

### F. Compare the runs

| Run | Usable offsets | POMM East (mm) | POMM North (mm) | CAND status |
|---|---:|---:|---:|---|
| Standard | 13 | -37.706 | 10.535 | comparison unavailable |
| Later | 14 | -50.581 | 23.194 | ok |

- Change in POMM's signed offsets and what happened to the arrow length - offset became more negative towards east and more positive towards north making the arrow noticably longer.
- Which CAND observations explain its status in each run - both runs use 2004-09-27 as the --before date so there must be an valid observation then. In the standard verion on the 2004-09-29 there is no valid input so its status is comparison unavailable. On the other hand on the 2004-10-04 there is a valid input so the CAND satus is ok.
- Extra period of motion included in the later comparison - extending --after to 2004-10-04 adds five extra days of postseismic deformation cousing the values to change further.
