# Flam Curve Parameter Estimation

## Objective

The task is to estimate the three unknown parameters `theta`, `M`, and `X` in the given parametric curve using the supplied `xy_data.csv`.

The curve is:

x = t*cos(theta) - exp(M*|t|)*sin(0.3t)*sin(theta) + X

y = 42 + t*sin(theta) + exp(M*|t|)*sin(0.3t)*cos(theta)

with:

- 0 < theta < 50 degrees
- -0.05 < M < 0.05
- 0 < X < 100
- 6 < t < 60

## Approach

Let:

u = (x-X)cos(theta) + (y-42)sin(theta)

and

v = -(x-X)sin(theta) + (y-42)cos(theta)

Substituting the original equations gives:

t = u

and

v = exp(M|t|)sin(0.3t)

Therefore, for any candidate `(theta, M, X)`, the residual for each supplied point is:

r = v - exp(M|t|)sin(0.3t)

The parameters are estimated by minimizing these residuals using bounded nonlinear least squares (`scipy.optimize.least_squares`).

## Result

The numerical optimizer recovered:

- theta = 29.999972932 degrees
- M = 0.029999996873
- X = 54.999998213

These are effectively the clean values:

**theta = 30 degrees**

**M = 0.03**

**X = 55**

## Validation

Number of supplied points: 1500

Recovered t range:

- minimum t = 6.049405
- maximum t = 59.995171

Residual metrics:

- Mean absolute residual = 2.559805e-06
- RMSE = 3.486161e-06
- Maximum absolute residual = 1.761505e-05

The fitted curve closely reproduces the supplied data.

## Final Equation

x = t*cos(30 degrees) - exp(0.03*|t|)*sin(0.3t)*sin(30 degrees) + 55

y = 42 + t*sin(30 degrees) + exp(0.03*|t|)*sin(0.3t)*cos(30 degrees)

for 6 < t < 60.

## Files

- `xy_data.csv` - supplied input data
- `curve_fitting.py` - parameter estimation and plotting code
- `fitted_curve.png` - fitted curve visualization
- `results.txt` - numerical optimization results
- `requirements.txt` - Python dependencies

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Then run:

```bash
python curve_fitting.py
```

The script prints the estimated parameters and error metrics and generates `fitted_curve.png`.
