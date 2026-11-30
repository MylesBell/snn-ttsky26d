"""Run the two supplemental TTSKY26d width checks on one exact GDS."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from xml.etree import ElementTree


RULES = ("hvi.width", "cfom.width")
DEFAULT_TOP = "tt_um_mylesbell_snn"
DECK = Path(__file__).with_suffix(".drc")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def counts(report, top_cell):
    root = ElementTree.parse(report).getroot()
    categories = [category.findtext("name") for category in root.findall("./categories/category")]
    if root.tag != "report-database" or root.findtext("top-cell") != top_cell or sorted(categories) != sorted(RULES):
        raise ValueError(f"Incomplete width report or unexpected top cell in {report}")

    markers = Counter()
    for item in root.findall("./items/item"):
        category = (item.findtext("category") or "").strip("'")
        multiplicity = int(item.findtext("multiplicity", "1"))
        if category not in RULES or multiplicity < 1:
            raise ValueError(f"Malformed width marker in {report}")
        markers[category] += multiplicity
    return {rule: markers[rule] for rule in RULES}


def check(gds, output, top_cell=DEFAULT_TOP):
    gds = gds.resolve(strict=True)
    mask_sha = digest(gds)
    deck = DECK.resolve(strict=True)
    output = output.resolve()
    output.mkdir()
    report = output / "widths.xml"
    with (output / "klayout.log").open("x") as log:
        subprocess.run(["klayout", "-b", "-r", str(deck), "-rd", f"input={gds}",
                        "-rd", f"top_cell={top_cell}", "-rd", f"report={report}"],
                       stdout=log, stderr=subprocess.STDOUT, check=True, timeout=300)
    rules = counts(report, top_cell)
    if digest(gds) != mask_sha:
        raise ValueError("GDS changed during the foundry width check")
    receipt = {"gds_sha256": mask_sha, "deck_sha256": digest(deck), "top_cell": top_cell,
               "report_sha256": digest(report), "markers": rules}
    with (output / "review.json").open("x") as stream:
        json.dump(receipt, stream, indent=2)
        stream.write("\n")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gds", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--top", default=DEFAULT_TOP)
    args = parser.parse_args()
    receipt = check(args.gds, args.output, args.top)
    print(json.dumps(receipt, indent=2))
    return int(any(receipt["markers"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
