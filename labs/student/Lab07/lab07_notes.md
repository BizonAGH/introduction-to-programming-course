# Lab 07 notes

## In class

Our plan in plain language

- Read the data
- Change meters to minimiters
- Choose before, after and the event date
- Verify if the calculations are correct
- Wrap in for loop for all stations
- Load station metadata
- Plot map

My prediction from the POMM time series

- East change and evidence
Shift of position to the west of roughly -35 mm. On POMM_timeseries_east.png daily positions drop sharply on the 2004-09-28 dashed line.
- North change and evidence
Shift of position to the north of roughly 10 mm. On POMM_timeseries_north.png daily positions jump upward on the 2004-09-28 dashed line.

My calculation

- Dates used = before date 2004-09-27, after date 2004-09-29.
- East change in mm = (0.478120 m - 0.515826 m) * 1000 = -37.706 mm
- North change in mm = (1.094299 m - 1.083764 m) * 1000 = 10.535 mm
- How I checked the result = Verified that both signs match the jump direction across 2004-09-28 in POMM_timeseries_east.png and POMM_timeseries_north.png.

A. How many values did a single column multiplication convert?
It converts every row in data/POMM.csv

B. Record your prediction for the sign of each change in `lab07_notes.md`.
East: negative
North: positive

C. Do both signs agree with the plot? In your notes, write the date pair, both offsets, and how you checked them.
Same thing as My calculations section above

- What would happen if the 29 September position were missing or unusually noisy? Which observations would you use? Use the next clean daily solution e.g. 2004-09-30 noting that it captures an additional day of postseismic motion.
- Suppose you used the median of several days on each side. Look at POMM after the event. How might the answer change as you include more days? Because POMM curves rapidly after the earthquake becouse of the rapid morion that will stabalize in the future including more post-event days couses the shift in the position coused by the earthquake to be greater than it really was.
- Sketch one line fitted to positions before the earthquake and another fitted to positions afterward. Put the earthquake at time zero. What does the difference between the two lines at zero tell you? When might that help? What would you expect if the positions curve after the event? This might help separate the earthquake  from steady background plate velocity.

## At home · The full POMM record

- File and reference frame: data/POMM.NA.tenv3 from the Nevada Geodetic Laboratory 24 Hour Final Solutions in the North America reference frame.
- Parsed date range and observation count: 1999-08-22 to 2026-11-14, 9654 daily solutions
- One text field I checked against the DataFrame: Line 2 of POMM.NA.tenv3 (site = POMM, __MJD = 51412, _e0(m) = 1946, __east(m) = 0.647758, etc.) matches the first parsed DataFrame row (station_id = POMM, mjd = 51412, date = 1999-08-22, east_base_m = 1946, east_part_m = 0.647758, etc.).
- East and north values on 27 September 2004 after subtracting the reference position: east_mm = 0.0, north_mm = 0.0
- A feature clearer in the zoom: In POMM_zoom_east.png and POMM_zoom_north.png, the curve over the months immediately following the 2004-09-28 earthquake is clearly visible before leveling back toward the steady background plate rate, compared to the POMM_full_east.png and POMM_full_north.png
- Exported CSV header and first and last date: Header is date, east_mm, north_mm, first date is 2004-07-01, last date is 2006-12-31.

| Comparison between 27 and 29 September | East change (mm) | North change (mm) |
|---|---:|---:|
| Class CSV | -37.706 | +10.535 |
| Full NGL download | -37.706 | +10.535 |

How closely do the two estimates agree? If they differ, what do the source rows show?
They are identical.

Optional, 0 points. When does rapid motion after the earthquake become hard to distinguish from the later trend?
