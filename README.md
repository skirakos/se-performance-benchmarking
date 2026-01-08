# SE Performance Benchmarking

A statistical analysis tool for performance benchmarking that models response times using normal distribution theory. This project analyzes API/system response times against Service Level Agreements (SLAs) and provides probabilistic insights into system performance.

## Overview

This benchmarking tool processes response time data and performs comprehensive statistical analysis including:

- **Distribution Fitting**: Fits response time data to a normal distribution
- **SLA Analysis**: Calculates the probability of exceeding SLA thresholds
- **Confidence Intervals**: Computes confidence intervals for mean response times
- **Monte Carlo Simulation**: Generates synthetic data for validation
- **Visualization**: Creates publication-ready plots for performance metrics

## Features

✓ **Statistical Analysis**: Mean, standard deviation, and distribution fitting  
✓ **SLA Violations**: Calculate tail probability (P(X > threshold))  
✓ **Confidence Intervals**: 95% CI for mean response times  
✓ **Data Simulation**: Monte Carlo sampling for validation  
✓ **Visualizations**: Histogram with fitted curve, SLA tail probability, confidence intervals  

## Project Structure

```
se-performance-benchmarking/
├── benchmark_normal.py          # Main analysis script
├── README.md                     # This file
├── data/
│   └── response_times.csv       # Input data (response times in ms)
└── plots/
    ├── histogram_fit.png        # Histogram with normal distribution fit
    ├── sla_tail.png             # SLA exceedance visualization
    └── confidence_interval.png   # Mean CI visualization
```

## Requirements

- Python 3.7+
- pandas
- numpy
- scipy
- matplotlib

Install dependencies:
```bash
pip install pandas numpy scipy matplotlib
```

## Usage

### Running the Analysis

```bash
python3 benchmark_normal.py
```

### Configuration

Edit the configuration section in `benchmark_normal.py` to customize analysis:

```python
CSV_PATH = "data/response_times.csv"      # Path to your data file
COLUMN_NAME = "response_ms"               # Column name in CSV
SLA_THRESHOLD = 200                       # SLA threshold (milliseconds)
CONFIDENCE_LEVEL = 0.95                   # Confidence level for CI (0-1)
RANDOM_SEED = 42                          # Seed for reproducibility
```

### Input Data Format

The `data/response_times.csv` file should contain response time measurements:

```csv
response_ms
150.5
200.3
175.2
...
```

Negative values are automatically filtered out.

## Output

### Console Output

```
Sample size (n): 1000
Estimated mean (μ): 185.45 ms
Estimated std deviation (σ): 42.30 ms
P(X > 200 ms) = 0.3421
95% CI for mean: [182.15, 188.75] ms
Plots saved in /plots directory.
```

### Generated Plots

1. **histogram_fit.png** - Histogram of response times overlaid with fitted normal distribution curve and SLA threshold line
2. **sla_tail.png** - Distribution with shaded area showing SLA exceedance probability
3. **confidence_interval.png** - Error bar visualization of 95% confidence interval for mean

## Methodology

### Distribution Fitting

Response times are modeled using a normal distribution:
$$X \sim \mathcal{N}(\mu, \sigma^2)$$

Where:
- $\mu$ = sample mean of response times
- $\sigma$ = sample standard deviation (MLE estimator)

### SLA Violation Probability

The probability of exceeding the SLA threshold is calculated using the cumulative distribution function (CDF):

$$P(X > T) = 1 - \Phi\left(\frac{T - \mu}{\sigma}\right)$$

Where $\Phi$ is the standard normal CDF and $T$ is the SLA threshold.

### Confidence Interval

The 95% confidence interval for the mean is:

$$CI = \left[\mu - z_{\alpha/2} \cdot \frac{\sigma}{\sqrt{n}}, \mu + z_{\alpha/2} \cdot \frac{\sigma}{\sqrt{n}}\right]$$

Where $z_{\alpha/2}$ is the critical value from the standard normal distribution.

## Example

```bash
# Run analysis on sample data
python3 benchmark_normal.py

# View generated plots
open plots/histogram_fit.png
open plots/sla_tail.png
open plots/confidence_interval.png
```

## Assumptions

- Response times follow a normal distribution
- Data is independent and identically distributed (i.i.d.)
- No autocorrelation in response times
- Sufficient sample size (n ≥ 30 recommended)

## Troubleshooting

**ImportError**: Ensure all dependencies are installed
```bash
pip install --upgrade pandas numpy scipy matplotlib
```

**FileNotFoundError**: Verify `data/response_times.csv` exists and path is correct

**Empty plots**: Check that the CSV has valid numeric data in the specified column

## License

This project is provided as-is for educational and benchmarking purposes.

## Author

Seda Kirakosyan