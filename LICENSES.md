# Licenses

This repository collects files from many sources. There is no single license
for all of them.

- **Files made by the Structural Brain Mapping Group, Jena**, listed first
  below, are licensed under
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (text in
  [LICENSE](LICENSE)).
- **Everything else keeps the license of its source.** Transforming an atlas to
  another space does not change its terms.

The files are data that programs read. T1Prep (Apache-2.0), CAT-Surface and
CAT12 (both GPL-2.0-or-later) download or read them as separate files, and
their own licenses neither cover these files nor are changed by them. Terms
marked **NC** exclude commercial use, whatever the license of the program.

`?h` stands for `lh` and `rh`. The terms were looked up in December 2026; the
linked source decides.

## Files of this group: CC BY-SA 4.0

© Christian Gaser, Structural Brain Mapping Group, Jena University Hospital

| Files | Made from |
|---|---|
| `Template_[0-4]_GS.nii.gz` | 555 subjects of the [IXI dataset](https://brain-development.org/ixi-dataset/) (CC BY-SA 3.0, whose adaptations have to stay under BY-SA 3.0 or later) |
| `Template_05mm_bet.nii.gz` | the same template at 0.5 mm, as in [deepmriprep](https://github.com/wwu-mmll/deepmriprep) (MIT) |
| `cat_angiogram.nii.gz` | how often there is a blood vessel at a place, from the angiograms of arteries and veins of the ten people of the [Midnight Scan Club](https://openneuro.org/datasets/ds000224) (CC0), warped to the template with their T1 and smoothed (FWHM 3.5 mm) |
| `cat_bloodvessels.nii.gz` | CAT12's vessel prior, from angiographies of the IXI (CC BY-SA 3.0) and ICBM databases with tissue probability maps |
| `?h.central.Template_T1.gii`, `?h.thickness.Template_T1`, `mesh.central.Template_T1.gii` | surfaces of the MNI152NLin2009cAsym average (© McConnell Brain Imaging Centre; use, copying and modification permitted with this notice) |
| `?h.std_curv`, `fsavg.index2D_256x128.txt` | own measurements on the meshes below |

Please cite the software you use them with.

## Surface templates

| Files | Source | License |
|---|---|---|
| `templates_surfaces_164k`, `templates_surfaces_4k`, `?h.mask`, `mesh.*.freesurfer.gii` | FreeSurfer `fsaverage`, modified (averaged, resampled) | [FreeSurfer Software License](https://github.com/freesurfer/freesurfer/blob/dev/LICENSE.txt) |
| `templates_surfaces_32k/?h.*.freesurfer.gii` | [HCP Pipelines](https://github.com/Washington-University/HCPpipelines) `standard_mesh_atlases`, with the geometry of `fsaverage` | [HCP Pipelines license](https://github.com/Washington-University/HCPpipelines/blob/master/LICENSE.md) (BSD style), FreeSurfer Software License |
| `templates_surfaces_fsLR` | [TemplateFlow](https://www.templateflow.org) `tpl-fsLR`, HCP Pipelines | HCP Pipelines license |

## Atlases and other volumes that may be redistributed

| Files | License |
|---|---|
| `Schaefer2018_*` (volumes and surfaces) | [MIT](https://github.com/ThomasYeoLab/CBIG/blob/master/LICENSE.md) |
| `?h.aparc_DK40.*`, `?h.aparc_a2009s.*` | FreeSurfer Software License |
| `?h.aparc_HCP_MMP1.annot` | [WU-Minn HCP Open Access Data Use Terms](https://www.humanconnectome.org/study/hcp-young-adult/document/wu-minn-hcp-consortium-open-access-data-use-terms); redistribution under the same terms |
| `Melbourne-Subcortex-Atlas-7T` | [own terms](https://github.com/yetianmed/subcortex/blob/master/license.txt): free, publications have to cite Tian et al. 2020 |
| `Hypothalamus` | [CC BY 4.0](https://zenodo.org/records/3942115) |
| `Thalamus` | [CC BY-SA 4.0](https://zenodo.org/records/1405484) |
| `AAL3` | [GNU GPL](https://www.gin.cnrs.fr/en/tools/aal/), version not stated |
| `Neuromorphometrics` | [CC BY-NC](http://www.neuromorphometrics.com/2012_MICCAI_Challenge_Data.html) (**NC**); credit OASIS and Neuromorphometrics, Inc. |
| `CoBra` | [CC BY-NC-SA 4.0](https://github.com/CoBrALab/atlases) (**NC**) |
| `JulichBrain` (v2.6) | [CC BY-NC-SA 4.0](https://doi.org/10.25493/KJQN-AM0) (**NC**) |
| `SUIT` | [CC BY-NC 3.0](https://www.diedrichsenlab.org/imaging/suit_download.htm) (**NC**) |
| `cat_wmh_miccai2017.nii.gz` | [CC BY-NC 4.0](https://doi.org/10.34894/AECRSD) (**NC**), the WMH challenge data |

## Not cleared for redistribution

These have to be cleared with their owners, or removed, before this repository
is published. Where a permission exists, record it here.

| Files | What the source says |
|---|---|
| `Hammers` | [© Imperial College and UCL](https://brain-development.org/brain-atlases/adult-brain-atlases/individual-adult-brain-atlases-new/): "You shall not (i) sub-licence or distribute the Materials to third parties" |
| `LPBA40` | [LONI Research License](https://loni.usc.edu/loni/licenseagreement): no distribution of atlases, "or copies of atlases derived from LONI atlases", to others outside your organization "without specific prior written permission" |
| `Anatomy3` | [Forschungszentrum Jülich](https://github.com/inm7/jubrain-anatomy-toolbox): own educational, scientific or private use only; no changes or extracts, "e.g. the brain maps", without permission; no sublicenses |
| `IBSR` | © Massachusetts General Hospital: permission required for anatomical or morphological studies and "before publishing any image or segmentation data" (`IBSR.txt`) |
| `Mori` | no license found |
| `Thalamic-Nuclei` | CC BY 4.0 according to `Thalamic-Nuclei.txt`, but the [Zenodo record](https://zenodo.org/records/5499504) has restricted access and names no license |
| `tpl-MNI152NLin*_desc-disp_xfm.nii.gz` | source not recorded: TemplateFlow's `tpl-MNI152NLin2009cAsym` (permissive), its `tpl-MNI152NLin6Asym` (FSL license, **NC**), or another |
| `cat_wmh.nii.gz`, `csf_TPM.nii.gz` | source not recorded; CC BY-SA 4.0 as above if they are this group's own |
