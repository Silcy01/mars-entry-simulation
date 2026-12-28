"""Check the names, locations and basic formats of the two InSight files."""

from pathlib import Path
from xml.etree import ElementTree

DATA = Path(__file__).resolve().parents[1] / "data"


def check_files(folder):
    """Return a list of problems. This does not verify the full dataset."""
    problems = []
    for name in ("edl_complete.tab", "edl_complete.xml"):
        path = folder / name
        if not path.is_file():
            problems.append(f"Missing {name}. Put it in {folder}")
            continue
        if path.stat().st_size == 0:
            problems.append(f"{name} is empty. Download it again.")
            continue
        if path.suffix == ".xml":
            try:
                root = ElementTree.parse(path).getroot()
            except ElementTree.ParseError:
                problems.append(f"{name} is not valid XML. Download the original label.")
                continue
            if root.tag.split("}")[-1].lower() == "html":
                problems.append(f"{name} appears to be a web page. Download the original label.")
        else:
            with path.open("rb") as stream:
                prefix = stream.read(256).lstrip()
            if not prefix or prefix.startswith(b"<"):
                problems.append(f"{name} does not look like a data table. Check the download.")
    return problems


if __name__ == "__main__":
    errors = check_files(DATA)
    if errors:
        print(*errors, sep="\n")
        print("See data/README.md for the download links.")
        raise SystemExit(1)
    print("Found both InSight files. Basic file checks passed.")
