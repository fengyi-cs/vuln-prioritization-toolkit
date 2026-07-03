# Vulnerability Prioritization Toolkit

A modular Python toolkit for evaluating and calibrating vulnerability prioritization strategies with temporal awareness.

## Overview

This toolkit provides reusable components for:
- **Temporal alignment** of heterogeneous vulnerability data sources (NVD, EPSS, KEV)
- **Walk-Forward calibration** for reproducible evaluation without future information leakage
- **Budget-constrained ranking** with interpretable lifecycle-aware corrections
- **Comprehensive evaluation metrics** (Hit Rate, Pareto frontier, statistical tests)

## Key Features

- 🔄 **Temporal Snapshot Engine**: Simulate vulnerability state at any historical point
- 📊 **Walk-Forward Calibration**: Operationally deployable parameter selection
- 🎯 **Budget-Aware Evaluation**: Realistic remediation capacity constraints
- 📈 **Visualization Tools**: Distribution plots, trajectories, Pareto frontiers
- 🧪 **Statistical Rigor**: Effect size, confidence intervals, bootstrap methods

## Installation

```bash
# Clone the repository
git clone https://github.com/fengyi-cs/vuln-prioritization-toolkit.git
cd vuln-prioritization-toolkit

# Install dependencies
pip install -r requirements.txt

# Install the package in editable mode
pip install -e .
```

## Quick Start

```python
from vptoolkit.data import NVDFetcher, EPSSFetcher, KEVFetcher
from vptoolkit.alignment import TemporalAligner
from vptoolkit.evaluation import WalkForwardCalibrator, HitRateEvaluator

# Fetch data
nvd = NVDFetcher().fetch(start_date="2021-01-01", end_date="2023-12-31")
epss = EPSSFetcher().fetch_monthly_snapshots()
kev = KEVFetcher().fetch()

# Align temporally
aligner = TemporalAligner()
aligned_data = aligner.align(nvd, epss, kev, snapshot_date="2023-06-01")

# Calibrate and evaluate
calibrator = WalkForwardCalibrator(window_months=12)
optimal_params = calibrator.calibrate(aligned_data)

evaluator = HitRateEvaluator(budget_pct=5.0)
results = evaluator.evaluate(aligned_data, params=optimal_params)
print(f"Early-stage Hit Rate: {results['early_stage_hr']:.2%}")
```

## Project Structure

```
vptoolkit/
├── data/              # Data fetchers for NVD, EPSS, KEV
├── alignment/         # Temporal alignment and snapshot simulation
├── ranking/           # Ranking strategies and lifecycle corrections
├── evaluation/        # Metrics, Walk-Forward, statistical tests
└── viz/               # Visualization tools

examples/              # Usage examples
notebooks/             # Interactive tutorials
tests/                 # Unit tests
config/                # Configuration files
```

## Use Cases

### Custom Analysis

```python
# Analyze your own vulnerability dataset
from vptoolkit.evaluation import ParetoFrontierAnalyzer

analyzer = ParetoFrontierAnalyzer()
frontier = analyzer.compute(
    strategies=['epss', 'cvss', 'lifecycle_corrected'],
    data=your_data
)
analyzer.plot(frontier)
```

### Walk-Forward Calibration

```python
# Calibrate parameters without future information leakage
from vptoolkit.evaluation import WalkForwardCalibrator

calibrator = WalkForwardCalibrator(
    training_window_months=12,
    evaluation_window_months=1
)
results = calibrator.run(data, param_grid={'alpha_early': [1.0, 1.5, 2.0, 3.0]})
print(f"Selected parameter: α_early = {results['optimal_alpha']}")
```

## Related Research

This toolkit implements methods described in:

> **A Lifecycle-Aware EPSS Correction for Trustworthy Vulnerability Prioritization**  
> Boyao You  
> PST Conference Series, 2026

If you use this toolkit in your research, please cite:

```bibtex
@inproceedings{you2026lifecycleepss,
  title={A Lifecycle-Aware EPSS Correction for Trustworthy Vulnerability Prioritization},
  author={You, Boyao},
  booktitle={Proceedings of the 2026 PST Conference},
  year={2026}
}
```

## Documentation

- [Quick Start Guide](notebooks/01_quick_start.ipynb)
- [Walk-Forward Calibration Tutorial](notebooks/02_walkforward_guide.ipynb)
- [Custom Analysis Examples](notebooks/03_custom_analysis.ipynb)
- [API Reference](docs/api.md) *(coming soon)*

## Data Sources

This toolkit fetches data from:
- **NVD (National Vulnerability Database)**: [nvd.nist.gov](https://nvd.nist.gov/)
- **EPSS (Exploit Prediction Scoring System)**: [first.org/epss](https://www.first.org/epss/)
- **CISA KEV Catalog**: [cisa.gov/known-exploited-vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)

Note: NVD API has rate limits. Large-scale historical data fetching may take time.

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-metric`)
3. Commit your changes (`git commit -am 'Add new metric'`)
4. Push to the branch (`git push origin feature/new-metric`)
5. Open a Pull Request

## License

MIT License - see [LICENSE](LICENSE) for details.

## Contact

For questions or collaboration:
- **Author**: Boyao You
- **Institution**: West University of Timișoara
- **Email**: you.boyao10@e-uvt.ro
- **GitHub**: [@fengyi-cs](https://github.com/fengyi-cs)

---

*Built with ❤️ for the vulnerability management research community*
