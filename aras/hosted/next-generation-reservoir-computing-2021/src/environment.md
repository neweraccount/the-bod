# Environment

- **Language/runtime**: Python 3.7.9 (paper, Methods: «We calculate the results for this paper using Python 3.7.9, NumPy 1.20.2, and SciPy 1.6.2 on an x86-64 CPU running Windows 10.»)
- **Framework**: NumPy (linear algebra, `np.linalg.pinv` for the ridge solve), SciPy (`solve_ivp` for ODE integration, `fsolve` for fixed points, `InterpolatedUnivariateSpline` for return maps), matplotlib (figures only).
- **Hardware**: x86-64 CPU, Windows 10; training timing quoted for «a single-core desktop processor» (p. 4). No GPU.
- **Data sources**: none external — all data are simulated by the scripts (see [../data/dataset.md](../data/dataset.md)). Data availability statement: «The data generated in this study can be recreated by running the publicly available code».
- **Key dependencies**: `requirements-exact.txt` pins `numpy==1.20.2`, `scipy==1.6.2`, `matplotlib>=2`; `requirements.txt` gives minimums `numpy>=1.16`, `scipy>=1.1`, `matplotlib>=2`.
- **Protocols**: Each script is standalone and run directly, e.g. `python DoubleScrollNVAR-RK23.py` (repo README). Figure scripts write PNG/SVG/EPS/PDF files to the working directory.
- **Random seeds**: The method itself uses no random numbers. Only the noise experiment draws random numbers: `np.random.default_rng(seed=1)` (`LorenzConstLinQuadraticNVAR-Noise.py:64`). Initial conditions are fixed constants on the attractor (e.g. `[17.67715816276679, 12.931379185960404, 43.91404334248268]` for Lorenz63).
- **Reproducibility note**: The paper warns that «The exact numerical results presented here, such as unstable steady states (USSs) and NRMSE, will vary slightly depending on the precise software used to calculate them.»
- **Code location**: [quantinfo/ng-rc-paper-code at commit `8516a6ba47eb627212437e3d842c76074fd68399`](https://github.com/quantinfo/ng-rc-paper-code/tree/8516a6ba47eb627212437e3d842c76074fd68399) (MIT License; archived as Zenodo 10.5281/zenodo.5218954, ref. 38). Index: [artifacts.md](artifacts.md).
