#!/usr/bin/env python3
"""Build the files of a CAT-Templates release.

Packs the data into one archive per set and writes the manifest that pins
them:

    dist/<release>/<set>.tar.gz     the assets of the GitHub release
    dist/<release>/templates.tsv    the manifest: release, archives, files

T1Prep and CAT-Surface download only the sets they need and check every
archive against the manifest, so the three belong together: upload the
archives and the manifest of the same build.  (gzip output depends on the zlib
of the Python, so a second build may pack the same files into other bytes.)

Usage:
    tools/make_release.py 2026.12           build dist/2026.12
    tools/make_release.py --check FILE      hold the data here against a
                                            manifest (e.g. T1Prep's copy)

Python 3.9 or newer, standard library only.
"""

from __future__ import annotations

import argparse
import fnmatch
import gzip
import hashlib
import re
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

_MNI = "templates_MNI152NLin2009cAsym"

#: The sets the MNI folder is split into; every other folder is a set
MNI_SETS = (
    "shooting_templates",  # geodesic shooting, unified segmentation, blood vessels
    "atlases_volumes",  # labels with a region table (.csv) and their terms (.txt)
    "templates_volumes",  # the rest: head template, priors, 6Asym transforms
)

#: Packed into every archive, so that no file travels without its terms
TERMS = ["LICENSE", "LICENSES.md"]


def data_files() -> list:
    """Every data file, as a path relative to the repository."""
    folders = [p for p in ROOT.iterdir() if p.name.startswith(("templates_", "atlases_"))]
    return sorted(
        f.relative_to(ROOT).as_posix()
        for folder in folders
        for f in folder.rglob("*")
        if f.is_file() and not f.name.startswith(".")
    )


def set_of(path: str) -> str:
    """The set *path* belongs to."""
    folder, name = path.split("/", 1)
    if folder != _MNI:
        return folder
    if fnmatch.fnmatchcase(name, "Template_?_GS.nii.gz") or name == "cat_angiogram.nii.gz":
        return "shooting_templates"  # what every segmentation of both programs reads
    stem = re.sub(r"\.(nii\.gz|csv|txt)$", "", name)
    return "atlases_volumes" if (ROOT / folder / f"{stem}.csv").is_file() else "templates_volumes"


def sets() -> dict:
    """Set -> its data files."""
    out = {name: [] for name in MNI_SETS}
    for path in data_files():
        out.setdefault(set_of(path), []).append(path)
    return out


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def pack(archive: Path, paths: list) -> None:
    """Write *paths* to *archive* without owners or times."""
    def plain(info: tarfile.TarInfo) -> tarfile.TarInfo:
        info.uid = info.gid = info.mtime = 0
        info.uname = info.gname = ""
        info.mode = 0o644
        return info

    with open(archive, "wb") as raw, gzip.GzipFile("", "wb", 9, raw, mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w", format=tarfile.USTAR_FORMAT) as tar:
            for path in paths:
                tar.add(ROOT / path, arcname=path, filter=plain)


def build(release: str) -> None:
    for name in TERMS:
        if not (ROOT / name).is_file():
            sys.exit(f"{name} is missing: every archive carries it")
    out = ROOT / "dist" / release
    out.mkdir(parents=True, exist_ok=True)
    lines = [
        "# The files of a CAT-Templates release, written by its tools/make_release.py",
        "# archive: SHA-256, bytes, name;  file: SHA-256, bytes, archive, path",
        f"release\t{release}",
    ]
    files = []
    total = 0
    for name, paths in sets().items():
        archive = out / f"{name}.tar.gz"
        pack(archive, TERMS + paths)
        size = archive.stat().st_size
        total += size
        lines.append(f"archive\t{sha256(archive)}\t{size}\t{archive.name}")
        files += [f"file\t{sha256(ROOT / p)}\t{(ROOT / p).stat().st_size}\t{archive.name}\t{p}"
                  for p in paths]
        print(f"  {archive.name:<34}{len(paths):4d} files {size / 1e6:7.1f} MB")
    manifest = out / "templates.tsv"
    manifest.write_bytes(("\n".join(lines + files) + "\n").encode())
    print(f"{total / 1e6:.1f} MB in {out}\n{manifest.name}: SHA-256 {sha256(manifest)}")


def check(manifest: Path) -> int:
    """Compare the data here with *manifest*; the number of differences."""
    pinned = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        fields = line.split("\t")
        if fields[0] == "file":
            pinned[fields[4]] = fields[1]
    here = {path: sha256(ROOT / path) for path in data_files()}
    for path in sorted(pinned.keys() | here.keys()):
        if path not in here:
            print(f"missing here:        {path}")
        elif path not in pinned:
            print(f"not in the manifest: {path}")
        elif pinned[path] != here[path]:
            print(f"differs:             {path}")
    differences = len({*pinned.items()} ^ {*here.items()})
    print(f"{len(here)} files here, {len(pinned)} in the manifest, "
          f"{'all the same' if not differences else 'not the same'}")
    return differences


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("release", nargs="?", help="tag of the release, e.g. 2026.12")
    parser.add_argument("--check", metavar="FILE", type=Path,
                        help="compare the data here with a manifest instead")
    args = parser.parse_args()
    if (args.release is None) == (args.check is None):
        parser.print_usage(sys.stderr)
        sys.exit(1)
    if args.check:
        sys.exit(1 if check(args.check) else 0)
    if not re.fullmatch(r"\d{4}\.\d{2}(\.\d+)?", args.release):
        sys.exit(f"'{args.release}' is not a release like 2026.12 or 2026.12.1")
    build(args.release)


if __name__ == "__main__":
    main()
