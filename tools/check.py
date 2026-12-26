"""Run from the repository root with Python 3.11+."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import zipfile

root = Path("professional-web-engineering")
args = argparse.ArgumentParser()
args.add_argument("--tag")
args.add_argument("--verify", type=Path, help="Check an existing portable ZIP")
args.add_argument("--build", action="store_true", help="Build into a new dist directory")
options = args.parse_args()


def require(ok, message):
    if not ok:
        sys.exit(message)


def read(path):
    return path.read_text(encoding="utf-8")


version = re.search(r"^Version (\d+\.\d+\.\d+)\.", read(root / "SKILL.md"), re.M)[1]
tag = "v" + version
require(options.tag is None or options.tag == tag, "Tag mismatch")
require(next(line for line in read(Path("CHANGELOG.md")).splitlines()
             if line.startswith("## ")) == "## " + tag, "Update changelog")
files = sorted((p for p in root.rglob("*") if p.is_file()), key=Path.as_posix)
require(len(files) == 49 and not any(p.is_symlink() for p in root.rglob("*")),
        "Review portable inventory")
for page in [*Path(".").glob("*.md"), *Path("docs").glob("*.md"),
             *Path(".github").rglob("*.md")]:
    for link in re.findall(r"\]\(([^)]+)\)", read(page)):
        if not link.startswith("https://"):
            require((page.parent / link.split("#")[0]).is_file(), f"{page}: {link}")
for script in root.glob("scripts/*.py"):
    compile(read(script), str(script), "exec")
for script in ("validate", "test-domain", "test-assurance"):
    subprocess.run([sys.executable, "-B", f"scripts/{script}.py"], cwd=root, check=True)


def route(flags, expected, template=None):
    output = subprocess.check_output([sys.executable, "-B", "scripts/context.py",
                                      *flags.split()], cwd=root).decode()
    paths = re.findall(r"^## File (.*)$", output, re.M)
    names = ["SKILL.md"] + [next(root.glob(f"references/{i:02}-*.md"))
                            .relative_to(root).as_posix() for i in expected]
    if template:
        names.append(f"assets/{template}.md")
    require(paths == names, f"Unexpected routing for {flags}")
    print(flags or "core", len(output), "characters")
    return output


route("", [])
route("--profile identity --template assurance", [9, 10, 17, 19], "assurance")
route("--profile checkout --template payment", [8, 9, 10, 17], "payment")
seo = route("--profile search", [11, 12, 13, 24])
perf = route("--profile performance", [11, 12, 13, 24])
for heading, included, excluded in [("Large catalogs and migrations", seo, perf),
                                    ("Performance experiments", perf, seo)]:
    require(f"## {heading}" in included and f"## {heading}" not in excluded, "Topic leakage")
route("--release", list(range(9, 14)), "release-checklist")
route("--release --risk data --risk access --risk motion --risk stack",
      [9, 10, 11, 12, 13, 8, 5, 14, 15], "release-checklist")

name = f"{root}-{tag}.zip"


def verify(path):
    require(path.name == name, "Archive name mismatch")
    with zipfile.ZipFile(path) as archive:
        require(sorted(archive.namelist()) == sorted(p.as_posix() for p in files),
                "Archive inventory mismatch")
        for p in files:
            require(archive.read(p.as_posix()) == p.read_bytes(), f"Mismatch in {p}")
    return hashlib.sha256(path.read_bytes()).hexdigest() + "  " + name + "\n"


if options.verify:
    line = verify(options.verify)
    require(line.strip() in read(options.verify.with_name("SHA256SUMS.txt")).splitlines(),
            "Checksum mismatch")
    print(line.strip())
if options.build:
    folder = Path("dist")
    folder.mkdir()
    with zipfile.ZipFile(folder / name, "x") as archive:
        for p in files:
            archive.writestr(zipfile.ZipInfo(p.as_posix()), p.read_bytes())
    (folder / "SHA256SUMS.txt").write_text(verify(folder / name), encoding="ascii", newline="\n")
print("PASS", tag, len(files), "portable files")
