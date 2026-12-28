# Single-photon self-imaging

**H. Hamam · v1.1.0 · MIT**

Reproduction files for *When the Image Recurs but the Optical Mode Does Not: Self-Imaging behind Wavelength-Scale Gratings*. The original study of exact photon-count recurrence is archived as [v1.0.0](https://doi.org/10.5281/zenodo.24576210). This release adds a camera readout and its dependence on lateral registration. All results are analytical or simulated.

## Reproduce the results

Install the packages in requirements.txt in a Python environment with Jupyter. Start from the repository root.

1. Run notebooks/Self_Imaging_Recurrence_Scan_and_Sensitivity.ipynb for the modal examples, grating search, convergence and fabrication tolerances. The baseline outputs are in results/. The other two notebooks in notebooks/ provide independent examples of the square spectrum and grating search.
2. Run Self_Imaging_Refocusing_and_Operating_Conditions.ipynb for the refocusing curves, photon bounds and operating conditions. Compare with Overview.pdf, Refocusing.pdf, Operating_Conditions.pdf and refocusing_and_operating_conditions_summary.json. In the summary null denotes an unbounded photon budget for the matched single slit.
3. Run `python registration.py` with NumPy. Compare with registration_results.txt. The test integrates the complex field on 2048 positions for 128 shifts and 200 seeded examples. Registration.pdf plots the TE case using the registered peak times |sin u| and the smaller of |sin u| and |cos u|, where u is the common beat phase.

The 11-click calculation uses an exact binomial tail for a registered two-bin receiver. Full-camera budgets use sufficient Chernoff bounds. The shift-minimized distance describes separation of ideal profiles under a constant unknown translation. It does not assign a finite-sample error to an uncalibrated camera.

The screens are ideal zero-thickness conductors. Lengths are in wavelengths. Open Self_Imaging_Propagation.html locally for the original interactive illustration.
