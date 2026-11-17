# Plasmodium falciparum Clinical Incidence Rate

*Plasmodium falciparum* clinical incidence rate: newly diagnosed cases per 1000 people in a given year.

This layer map provides estimates of the *Plasmodium falciparum* clinical incidence rate, the number of newly diagnosed cases per 1000 people in a given year. To produce these estimates, we apply geostatistical models to response datasets consisting of case data and routine surveillance reports, and a rich set of geospatial covariates that characterise habitat for *Anopheles* mosquitos that spread the disease. The maps cover all malaria-endemic countries and are produced annually from year 2000 at a 5×5 km resolution.

## Data characteristics

| Property | Value |
| --- | --- |
| Temporal resolution | Annual |
| Temporal extent | From 2000 to the final year of the release (see Versions) |
| Spatial resolution | 5 km |
| Spatial extent | Global |
| Format | Cloud-Optimized GeoTIFF, one file per year (see Bands) |
| No-data value | -9999 (all bands) |

Values are a rate expressed as cases per 1000 people, not a proportion per person.

## Bands

| Band | Name | Description |
| --- | --- | --- |
| 1 | Data | Modelled estimates as cases per 1000 people. |
| 2 | Mask: Sparsely Populated | Mask band with values `NoData` and `1`; `1` values are pixels masked out because they are sparsely populated. |
| 3 | LCI | Lower confidence interval. |
| 4 | UCI | Upper confidence interval. |

Band composition is a property of the release rather than of the dataset. Band 1
is the data band in every release, but the mask and confidence-interval bands are
not guaranteed to be present in all of them. The table above describes the
current releases; for any given version, the `item_assets` entry in that
version's STAC collection lists exactly the bands it contains, in order, and is
authoritative.

Where the mask band is present, the masking is only applied to South America,
where "sparsely populated" is defined as areas that have a modelled estimate of
>0 and a population of <5 people per pixel.

## Versions

Each release is published in its own `<version>` directory (`YYYYMM`), with its own STAC catalog and SLD style. The catalog states the version's exact year range.

## Layout

```
pf-incidence-rate/
  <version>/                                       # YYYYMM release directory
    <version>_Global_Pf_Incidence_Rate_<year>.tif  # one file per year in the release
    <version>_Global_Pf_Incidence_Rate.sld         # GeoServer style for this version
    stac/                                          # STAC catalog for this version
  README.md                                        # this file (applies to all versions)
  LICENSE.txt
```

## Citation

When using these maps, please provide the correct citation:

> <https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(25)00038-8/fulltext>

## License

These maps are made available under the [Creative Commons Attribution 3.0 Unported (CC BY 3.0)](https://creativecommons.org/licenses/by/3.0/) licence, in line with the [Malaria Atlas Project open access policy](https://malariaatlas.org/open-access-policy/). See `LICENSE.txt`. When reusing the maps, give appropriate credit, retain the supplied attribution details, link to the licence, and indicate if changes were made.
