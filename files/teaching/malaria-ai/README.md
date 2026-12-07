# Practical: map malaria incidence with AI (small download)

Use an AI programming assistant to construct a visual overview of the modelled incidence rate of *Plasmodium falciparum*, a parasite that causes malaria in humans. You direct the work, inspect each result, and ask the AI to make one small improvement at a time.

## Materials

`data/` contains 26 lower-resolution global GeoTIFFs, one for each year from **2000 to 2025**, from the Malaria Atlas Project's **202608 (August 2026) release**. The release date and the year represented by each map are different: the final four digits of each filename identify the data year.

- Source: https://source.coop/malariaatlas/pf-incidence-rate/202608
- Teaching-copy resolution: 0.125° (approximately 15 × 15 km near the equator), reduced from the original 0.041667° grid (approximately 5 × 5 km).
- Incidence: modelled newly diagnosed cases per **1,000 people per year**.
- Only band 1 (incidence) is included. The source's sparsely populated mask and confidence-interval bands are omitted.
- No-data is `-9999`; it must be masked, not displayed as zero.
- The source README and license are included in `data/`. Retain their attribution and citation in your output.

These teaching copies were modified from the original data using GDAL: each output pixel averages the valid values in a 3 × 3 block of original band-1 pixels, excluding no-data. Blocks without valid data remain no-data. These are averages for visualisation, not population-weighted regional incidence estimates. All 26 years and the original geographic coverage are retained. The source README describes the original dataset; the changes above describe this package. Keep the source files unchanged; write code and derived outputs in your own working folder.

## Getting started

Extract the downloaded ZIP. It contains a `practical/` folder with these instructions and the complete `data/` folder. Create a separate folder called `my-work/` next to `practical/`, then open `my-work/` in your editor. This keeps the relative data path in the prompts below correct. Allow about 150 MB of free space for the ZIP and extracted files.

## Working with the AI

Start a fresh AI conversation in your working folder. Give the AI this instruction:

> Help me build a visual overview of Plasmodium falciparum incidence using the data in ../practical/data. Work in small increments. Implement only the current step, verify it, explain how I can inspect the result, then stop and wait for my next instruction. Keep all code, environments and generated outputs in this working folder. Keep the source data unchanged. Choose a simple local solution and avoid extra features or deployment.

Use the steps below as separate prompts. Inspect the result before sending the next prompt. Each step should produce something small enough to review in a short session; ask for a smaller step if necessary.

## 1. Inspect one year

> Inspect the 2025 raster and report its coordinate reference system, bounds, dimensions, bands, units and no-data handling. Propose the minimum local setup needed to show a map. Set up only what this step needs and document how to run it. Do not build the visualization yet.

Check: can you explain what a pixel value means, and distinguish the data year from the release date?

## 2. Draw a first map

> Create a single map of 2025 incidence with a title, year and a colour legend labelled cases per 1,000 people per year. Use band 1, mask no-data, and make any display downsampling explicit. Include source attribution. Keep this first version simple.

Check: no-data areas look different from valid zero values, the legend has units, and the map opens successfully.

## 3. Compare two years

> Add a side-by-side comparison of 2000 and 2025. Use the same geographic extent and colour scale so the years can be compared fairly. Keep the map responsive by reading only the raster detail needed for display.

Check: the same colour means the same incidence rate in both maps. Identify one place where the pattern appears to have changed.

## 4. Show the difference

> Add another image below the two other images that shows the difference between 2000 and 2025.

Check: the difference is labelled as 2025 minus 2000, with a colour scale centred on zero that distinguishes increases from decreases. Compare only pixels with valid data in both years.

## 5. Choose a year

> Create a new visualization with a year selector covering all 26 years. Preserve a consistent colour scale across years. Enable smooth transitioning between the years.

Check: try 2000, 2010 and 2025, and verify that the labels and displayed data change together.

## Finished result

A reproducible local visualization with year selection, a side-by-side comparison and difference map, comparable colours, clear units, masked no-data and source attribution, plus short run instructions. Save a screenshot and your observations in your working folder. Optional extensions, such as focusing on Namibia, can be separate later increments.
