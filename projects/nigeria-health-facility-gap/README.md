# Nigeria health facility gap

Compares 20,807 geolocated public health facilities with 2019 population and land area for the 36 states and the FCT.

## Main findings

- Nigeria had one listed public facility for every 9,667 people. Lagos had one for every 50,486, although its large private sector is not in the list.
- Borno's facilities were the most spread out, with an average catchment radius of 7.6 km.
- Lifting the 18 lowest states to the middle state's level would take 2,458 more primary facilities and, counted separately, 328 more hospitals across the states below the middle for hospitals.
- Seven states are both crowded and far: Borno, FCT, Kebbi, Edo, Oyo, Bayelsa and Gombe.

## Data

| File | Source | Licence or terms |
|---|---|---|
| Facilities | KEMRI Wellcome Trust and WHO, Maina et al. 2019, *Scientific Data*, doi 10.1038/s41597-019-0142-2, through the afrihealthsites R package | Check the original terms before reuse |
| Population | NBS Demographic Statistics Bulletin 2020, Annex 1 (National Population Commission projection for 2019) | Public statistics |
| Boundaries | geoBoundaries NGA ADM1, simplified | Open, credit required |

## Cleaning decisions

| Problem | Decision |
|---|---|
| State names differ ("River", "Federal Capital Territory") | Mapped to one name. The script stops if the three sources do not match. |
| 1,114 facilities have no coordinates | Kept in state counts, flagged in `location_check` |
| 27 facilities plot in a different state from the one listed | Counted under the listed state and flagged. Borders are simplified, so points within about 5.5 km are accepted. |
| 440 repeats of the same name and type within a state | Kept. None shares coordinates with its twin, and common names are normal. |
| Population transcription | The 37 figures must add up to the published 201,135,262 or the script stops |

## Method

- **Crowding:** people for each facility.
- **Distance:** the radius of a circle whose area equals state area divided by number of facilities. This assumes an even spread.
- **Gap type:** each state is compared with the middle state on both measures.

## Limits

Public facilities only. The list does not say whether a facility is open, staffed or stocked. The data is from 2019. State averages hide large differences between local government areas. A next step would be LGA level analysis with WorldPop grids and current facility status.

Power BI files are in `powerbi`.
