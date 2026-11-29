# European Call Option Pricer

This Python project prices European call options on a stock that pays no dividends using Monte Carlo simulation and the Black–Scholes formula. Black–Scholes gives the model price directly. Monte Carlo samples terminal stock prices under the same model and estimates the price by averaging the discounted call payoffs.

## Run the example

From the `option-pricer` folder, run:

```powershell
python -m pip install matplotlib
python European_Call_Payoff.py
```

The script prints the pricing comparison and saves `monte_carlo_convergence.png` in the current folder. The pricing functions use Python’s standard library. Matplotlib is used for the chart.

## Reproducible results

The example uses a spot price and strike price of $100, a continuously compounded annual risk-free rate of 5%, annual volatility of 20%, and one year to expiration. The script resets the random seed to `42` before each run, so the larger runs extend the same sequence of draws.

The Black–Scholes benchmark is **$10.45058**.

| Paths | Monte Carlo price | Standard error | Absolute gap from Black–Scholes |
| ---: | ---: | ---: | ---: |
| 100 | $9.96847 | $1.29527 | $0.48212 |
| 1,000 | $10.40533 | $0.48062 | $0.04526 |
| 10,000 | $10.30949 | $0.14643 | $0.14109 |
| 100,000 | $10.50678 | $0.04677 | $0.05620 |
| 1,000,000 | $10.42792 | $0.01470 | $0.02267 |

![Monte Carlo call prices by path count with one standard error on each side and the Black–Scholes benchmark](monte_carlo_convergence.png)

## What the comparison shows

The standard error estimates how much the Monte Carlo price varies across repeated runs with the same path count. It is the sample standard deviation of the individual discounted payoffs divided by the square root of the number of paths. Quadrupling the path count therefore roughly halves the standard error. In this example, increasing the path count from 10,000 to 1,000,000 reduced the standard error about tenfold, from $0.14643 to $0.01470. The absolute gap measures the difference in a particular run. It grew between 1,000 and 10,000 paths even as the standard error fell.
