# The Association of Metacarpal Head Morphology with Risk of Ulnar Collateral Ligament Rupture

I.W.F. Legerstee, L.A. Freundt, J.S. Pratap, J. Lans, N.C. Chen, A.R. Bhashyam

*The Journal of Hand Surgery*. [10.1016/j.jhsa.2025.02.017](https://doi.org/10.1016/j.jhsa.2025.02.017)

<img src="figure.png" width="100%" alt="Three drawn metacarpals, each with a circle fitted to the joint surface">

<sub>Synthetic example. Blue: width of the joint surface. Red: fitted circle.</sub>

Measures the roundness of the metacarpal head on a segmented radiograph, as the width of the joint surface divided by the radius of its best-fit circle, and compares patients with a ligament rupture to controls.

## Running

    pip install -r requirements.txt
    python make_example.py    # writes a small synthetic data set

Then run `metacarpal_roundness_comparison.ipynb`. To use your own images, replace the files in the `masked` and `unmasked` folders; a number in the file name links each radiograph to its mask.

The metacarpal head must be on the left after rotation. Check this in the output figures.

## Data

Patient scans and records are not shared.

## License

MIT. If you use this code, please cite the paper.
