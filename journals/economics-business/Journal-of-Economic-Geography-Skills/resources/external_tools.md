# External Tools for Journal of Economic Geography

Referees may come from economics or from geography. The first tends to ask about inference and spillovers, the second about scale and process, and both can ask how the map was made.

## Spatial data

| Tool or source | Use |
|----------------|-----|
| Boundary files with a stated vintage | Fix one year of NUTS-3 regions, commuting zones or districts and say which. Boundaries are redrawn, and a weight matrix built on another year gives other results |
| GDAL/PROJ, `sf`, `geopandas` or PostGIS | Project, join and measure distances. Record exact versions and the coordinate system: an upgrade of PROJ can shift distances |
| Cached geocoding results | Save the coordinates with the match rate and the rule for unmatched addresses, so that a rerun does not query a service that has since changed |
| Synthetic point data | Let others run the code when firm or household addresses are confidential |

## Estimation and inference

| Tool or source | Use |
|----------------|-----|
| Conley standard errors: `acreg` or `ols_spatial_HAC` in Stata, `conleyreg` in R, `conley` in StatsPAI | Allow nearby places to move together. Report several cutoff distances and say how the main one was chosen. The code kit does not include these commands |
| Moran's I on the residuals | Show how much spatial correlation the specification leaves |
| Alternative weight matrices | Repeat a spatial model with contiguity, nearest-neighbour and inverse-distance weights. For a spatial Durbin model report direct and indirect effects, not raw coefficients |
| A second spatial unit | Re-estimate on commuting zones, grid cells or districts, and report by how much the estimate moves |
| Distance rings | Place control areas beyond the reach of the treatment and show how the effect fades |
| `csdid`, `did_imputation`, `bacondecomp` ([`03_did_modern.do`](code/stata/03_did_modern.do)) | Estimate place-based policies and infrastructure that open at different dates |
| Rotemberg weights, or a shock-level regression | For a Bartik instrument, show which industries drive the estimate if the shares are exogenous, or treat the shocks as the sample if the shocks are |

## Cases, maps and submission

| Tool or source | Use |
|----------------|-----|
| Case-selection record | For a qualitative paper: why each place was chosen on spatial grounds, what logic of inference links the cases to the claim, and what evidence would have proved it wrong |
| Map script | Save projection, class breaks and scale in code. Bin thousands of points to a grid so that the pattern can be seen |
| ScholarOne (https://mc.manuscriptcentral.com/joeg) | Submit, with an ORCID iD for the submitting author and the choice of Economics or Geography section |
| [Exemplar library](exemplars/library.md) | Check that your reference list draws on both sides of the journal |
