# SPDX-License-Identifier: GPL-3.0-only
"""Exercise family/model and coverage CLIs with invented data and local Git catalogs."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

from family_model import file_digest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/family"


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8", newline="\n")


def catalog(path, files):
    path.mkdir(parents=True)
    subprocess.run(["git", "init", "--quiet", str(path)], check=True)
    for target, source in files.items():
        destination = path / target
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(EXAMPLE / source, destination)
    subprocess.run(["git", "-C", str(path), "add", "."], check=True)
    subprocess.run(["git", "-C", str(path), "-c", "user.name=Synthetic Fixture", "-c", "user.email=synthetic@example.invalid", "-c", "commit.gpgsign=false", "commit", "--quiet", "-m", "Synthetic catalog fixture"], check=True)
    commit = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    hashes = {name: hashlib.sha256(subprocess.check_output(["git", "-C", str(path), "show", commit + ":" + name])).hexdigest() for name in files}
    return dict(repository="synthetic/" + path.name, commit=commit, files=hashes)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    output = args.output.resolve()
    if output.exists() and any(output.iterdir()):
        raise ValueError("Use an empty output directory for the synthetic demonstration")
    output.mkdir(parents=True, exist_ok=True)
    project = output / "consumer"
    for name, target in {"capability.md": "docs/SRS/shared/capability.md", "model.json": "docs/SRS/models/demo/board.json", "pinout.json": "docs/SRS/models/demo/pinout.json", "evidence.json": "docs/SRS/models/demo/evidence.json", "inventory.json": "docs/SRS/inventory.json"}.items():
        destination = project / target
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(EXAMPLE / name, destination)
    model_path = project / "docs/SRS/models/demo/board.json"
    model = json.loads(model_path.read_text())
    model["capabilities"][0]["specification_sha256"] = file_digest(project / "docs/SRS/shared/capability.md")
    write_json(model_path, model)
    board_path, equipment_path = output / "board-catalog", output / "equipment-catalog"
    plan = json.loads((EXAMPLE / "coverage-plan.json").read_text())
    plan["catalogs"] = dict(boards=catalog(board_path, {"data/boards.json": "board-catalog.json", "data/capabilities.json": "registry.json"}), equipment=catalog(equipment_path, {"data/equipment.json": "equipment-catalog.json"}))
    write_json(project / "docs/coverage/plan.json", plan)
    for command in ["generate", "check"]:
        subprocess.run([sys.executable, str(ROOT / "scripts/family_srs.py"), command, "--root", str(project)], check=True)
        subprocess.run([sys.executable, str(ROOT / "scripts/coverage_report.py"), command, "--root", str(project), "--board-index", str(board_path), "--equipment-index", str(equipment_path)], check=True)
    print(f"Synthetic consumer and reports are available in {project}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
