#!/usr/bin/env python3
"""Package the local course materials for upload as a GitHub Release asset."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--small", action="store_true", help="Create the lower-resolution incidence-only package (requires GDAL).")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "files/teaching/malaria-ai"
    files = [source / "README.md"]
    files += [source / "data" / name for name in (
        "pf-incidence-rate_README.md", "pf-incidence-rate_LICENSE.txt"
    )]
    files += [source / "data" / f"202608_Global_Pf_Incidence_Rate_{year}.tif"
              for year in range(2000, 2026)]
    missing = [str(path) for path in files if not path.is_file()]
    if missing:
        raise SystemExit("Missing course materials:\n" + "\n".join(missing))

    output = source / "releases"
    output.mkdir(exist_ok=True)
    archive = output / ("malaria-ai-practical-small.zip" if args.small else "malaria-ai-practical.zip")
    with tempfile.TemporaryDirectory(dir=output) as temporary:
        package = Path(temporary)
        if args.small:
            (package / "data").mkdir()
            for path in files[3:]:
                original = json.loads(subprocess.check_output(["gdalinfo", "-json", str(path)]))
                width, height = original["size"]
                if width % 3 or height % 3:
                    raise SystemExit(f"Raster dimensions must be divisible by three: {path}")
                target = package / path.relative_to(source)
                subprocess.run([
                    "gdal_translate", "-q", "-b", "1", "-ovr", "NONE",
                    "-outsize", str(width // 3), str(height // 3), "-r", "average",
                    "-co", "COMPRESS=DEFLATE", "-co", "PREDICTOR=3", "-co", "TILED=YES",
                    "-mo", "OVR_RESAMPLING_ALG=AVERAGE",
                    "-mo", "DERIVATION=Teaching copy: band 1 only; 3x3 average excluding no-data; not population-weighted",
                    str(path), str(target),
                ], check=True)
                reduced = json.loads(subprocess.check_output(["gdalinfo", "-json", str(target)]))
                assert reduced["size"] == [width // 3, height // 3]
                assert reduced["cornerCoordinates"] == original["cornerCoordinates"]
                assert reduced["coordinateSystem"] == original["coordinateSystem"]
                assert len(reduced["bands"]) == 1
                assert reduced["bands"][0]["noDataValue"] == -9999
            instructions = (source / "README.md").read_text()
            instructions = instructions.replace("# Practical: map malaria incidence with AI", "# Practical: map malaria incidence with AI (small download)", 1)
            instructions = instructions.replace("`data/` contains 26 global GeoTIFFs", "`data/` contains 26 lower-resolution global GeoTIFFs")
            instructions = instructions.replace("- Original resolution: approximately 5 × 5 km.", "- Teaching-copy resolution: 0.125° (approximately 15 × 15 km near the equator), reduced from the original 0.041667° grid (approximately 5 × 5 km).")
            instructions = instructions.replace("- Band 1 contains the incidence estimates. Inspect the actual raster metadata before using other bands.", "- Only band 1 (incidence) is included. The source's sparsely populated mask and confidence-interval bands are omitted.")
            instructions = instructions.replace("All downloaded GeoTIFFs passed the source checksum verification.", "These teaching copies were modified from the original data using GDAL: each output pixel averages the valid values in a 3 × 3 block of original band-1 pixels, excluding no-data. Blocks without valid data remain no-data. These are averages for visualisation, not population-weighted regional incidence estimates. All 26 years and the original geographic coverage are retained. The source README describes the original dataset; the changes above describe this package.")
            instructions = instructions.replace("about 1.5 GB", "about 150 MB")
            instructions = instructions.replace("focusing on Namibia or showing uncertainty", "focusing on Namibia")
            (package / "README.md").write_text(instructions)
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as bundle:
            for path in files:
                relative = path.relative_to(source)
                candidate = package / relative if args.small and (package / relative).exists() else path
                bundle.write(candidate, Path("practical") / relative)
    with zipfile.ZipFile(archive) as bundle:
        corrupt = bundle.testzip()
        if corrupt:
            raise SystemExit(f"ZIP verification failed: {corrupt}")

    digest = hashlib.sha256()
    with archive.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    archive.with_suffix(".zip.sha256").write_text(
        f"{digest.hexdigest()}  {archive.name}\n", encoding="utf-8"
    )
    print(f"Verified {len(files)} files: {archive} ({archive.stat().st_size / 2**20:.1f} MiB)")


if __name__ == "__main__":
    main()
