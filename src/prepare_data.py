"""Prepare the included OULAD dataset without requiring system unzip."""
from pathlib import Path
from zipfile import ZipFile
from shutil import copyfileobj

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DESTINATION = RAW / "oulad"
EXPECTED = {
    "assessments.csv", "courses.csv", "studentAssessment.csv",
    "studentInfo.csv", "studentRegistration.csv", "studentVle.csv",
    "vle.csv", "OULAD.names",
}


def main():
    source_zip = RAW / "oulad_uci.zip"
    if not source_zip.is_file():
        raise FileNotFoundError(
            "Download the full OULAD archive into data/raw/oulad_uci.zip. "
            "Source: https://archive.ics.uci.edu/static/public/349/open+university+learning+analytics+dataset.zip"
        )
    with ZipFile(source_zip) as archive:
        entries = {Path(info.filename).name: info for info in archive.infolist() if not info.is_dir()}
        missing = EXPECTED - entries.keys()
        if missing:
            raise ValueError(f"OULAD archive does not contain {sorted(missing)}")
        DESTINATION.mkdir(parents=True, exist_ok=True)
        for name in sorted(EXPECTED):
            entry = entries[name]
            target = DESTINATION / name
            if target.is_file() and target.stat().st_size == entry.file_size:
                continue
            temporary = target.with_suffix(target.suffix + ".part")
            with archive.open(entry) as source, temporary.open("wb") as output:
                copyfileobj(source, output, length=1024 * 1024)
            temporary.replace(target)
    print(f"OULAD data ready in {DESTINATION.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
