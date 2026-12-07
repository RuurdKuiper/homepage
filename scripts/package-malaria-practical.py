#!/usr/bin/env python3
"""Package the retained low-resolution malaria practical as a GitHub Release asset."""

import argparse
import hashlib
from pathlib import Path
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--small", action="store_true", help="Compatibility option; the lower-resolution package is now the only version.")
    parser.parse_args()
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
    archive = output / "malaria-ai-practical-small.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as bundle:
        for path in files:
            bundle.write(path, Path("practical") / path.relative_to(source))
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
