# CAT-Templates

Templates and atlases of [T1Prep](https://github.com/ChristianGaser/T1Prep) and
[CAT-Surface](https://github.com/ChristianGaser/CAT-Surface).

| Folder | Content |
|---|---|
| `templates_MNI152NLin2009cAsym` | Volumes in MNI152NLin2009cAsym space: shooting templates, tissue and vessel priors, transforms to MNI152NLin6Asym, and label atlases (`<name>.nii.gz` with its region table `<name>.csv` and its source and terms in `<name>.txt`) |
| `atlases_surfaces_32k` | Surface atlases (`?h.<name>.annot`) on the 32k mesh |
| `templates_surfaces_32k` | Average surfaces, sphere, mask and display textures on the 32k mesh |
| `templates_surfaces_4k`, `templates_surfaces_164k` | The same surfaces on the 4k and the 164k mesh |
| `templates_surfaces_fsLR` | Registration targets in fsLR space |

The folders with a `.md` file describe their files and where they come from.

## Getting the files

Both programs download what they need when they first need it:

| Program | Files go to | Ahead of time |
|---|---|---|
| T1Prep | the user cache, or `T1PREP_TEMPLATE_DIR` | `t1prep-download-models` |
| CAT-Surface | `data/` beside its `scripts/` | `scripts/CAT_DownloadTemplates` |

A [release](https://github.com/ChristianGaser/CAT-Templates/releases) has one
archive per set. Unpacked into one directory, they give the folders above.

| Archive | Size | T1Prep | CAT-Surface |
|---|---|---|---|
| `shooting_templates.tar.gz` | 43 MB | every segmentation | yes |
| `atlases_volumes.tar.gz` | 2 MB | every segmentation | yes |
| `templates_volumes.tar.gz` | 20 MB | every segmentation | no |
| `templates_surfaces_32k.tar.gz` | 13 MB | surfaces, viewer | yes |
| `atlases_surfaces_32k.tar.gz` | 1 MB | surfaces, viewer | yes |
| `templates_surfaces_fsLR.tar.gz` | 3 MB | `--fmriprep` | no |
| `templates_surfaces_164k.tar.gz` | 15 MB | viewer, 164k data | no |
| `templates_surfaces_4k.tar.gz` | 0.4 MB | viewer, 4k data | no |

A checkout of this repository works as well: T1Prep's source checkout uses one
that lies beside it, and `CAT_Preprocess` takes it with `--data-dir`.

## Changing files and making a release

The programs pin a release by its checksums, so a published release never
changes: every change is a new release.

1. Change the files. A new volume atlas needs `<name>.nii.gz`, `<name>.csv` and
   `<name>.txt`; a new surface atlas `lh.<name>.annot`, `rh.<name>.annot` and
   `lh.<name>.txt`. Add its license to [LICENSES.md](LICENSES.md).
2. `tools/make_release.py <YYYY.MM>` writes the archives and their manifest
   `templates.tsv` to `dist/<YYYY.MM>/`.
3. Commit, push, and create the GitHub release `<YYYY.MM>` with every file in
   `dist/<YYYY.MM>/` as an asset.
4. Only then move the programs to it:
   - T1Prep: copy `templates.tsv` to `src/t1prep/data/templates.tsv`;
     `make release-check` confirms the downloads.
   - CAT-Surface: set `release` and `manifest_sha256` in
     `scripts/CAT_DownloadTemplates` (`make_release.py` prints the checksum).

Keep old releases: installed versions of the programs download from them.

## License

The files come from many sources with different terms, some of them for
non-commercial use only. [LICENSES.md](LICENSES.md) lists them. The files made
by our group are licensed under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
