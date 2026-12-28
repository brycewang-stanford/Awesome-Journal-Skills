# External Tools for Journal of Environmental Economics and Management

For every external source, note the version, the date you obtained it and the licence. Several of these products are revised after release.

## Environmental and spatial data

| Tool or source | Use |
|----------------|-----|
| EPA AQS, or the national equivalent | Pollution readings by station. Record the pollutant, the averaging window, and how missing or invalid readings were treated |
| MODIS AOD, Sentinel-5P, VIIRS | Aerosol, trace gases and night lights where there are no monitors. Record the collection version, grid and cloud mask, and compare with ground monitors where both exist |
| PRISM, ERA5, Daymet | Temperature and rain. Keep the script that turns daily values into degree-days or bins |
| TIGER/Line, cadastral files, parcel and assessor records | Place houses, wells or plants relative to a boundary, a plume or a district line. Record the year and coordinate system |
| Permit registries | Date when a rule began to bind for each plant, not only when it was passed |

## Policy evaluation

| Tool or source | Use |
|----------------|-----|
| `csdid`, `did_imputation`, `bacondecomp` ([`03_did_modern.do`](code/stata/03_did_modern.do)) | Estimate a rule adopted at different dates and plot the years before adoption |
| StatsPAI `honest_did_from_result` | Show how large a departure from parallel trends would undo the result |
| Conley standard errors: `acreg` or `ols_spatial_HAC` in Stata, `conleyreg` in R | Put them in the main table for pollution, weather, land or house prices, and vary the cutoff. The code kit does not include them |
| `boottest` | Inference when only a few states, basins or districts change policy |
| Leakage check | Estimate the response of nearby or linked sources that the rule does not cover, then subtract it from the headline saving |

## Valuation and welfare

| Tool or source | Use |
|----------------|-----|
| Boundary or shock design for house prices | Separate the amenity from the neighbourhood around it, and deal with people who move to be near it |
| Conditional, mixed and latent-class logit | Estimate a choice experiment. Compare willingness-to-pay space with preference space and report compensating variation with its uncertainty. Not in the code kit |
| Survey instrument with a scope test | Show that willingness to pay rises with the amount of the good. Keep the full wording, the payment vehicle and the rule for protest answers |
| Count models or Kuhn–Tucker demand systems | Estimate recreation demand from trips, including people who made none. Not in the code kit |
| Sensitivity table for the discount rate and the social cost of carbon | Show how the welfare number moves with each, when the result depends on them |

## Deposit and submission

| Tool or source | Use |
|----------------|-----|
| Mendeley Data or another repository | Deposit the data and link them, or state why they cannot be shared (Elsevier Option C) |
| Elsevier's declarations tool | Produce the competing-interests Word file, kept apart from the anonymized manuscript |
| [Exemplar library](exemplars/library.md) | Find the closest earlier estimates before you say what they could not do |
