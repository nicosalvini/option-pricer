# European Option Pricer

This Python project prices European call and put options on a stock that pays no dividends. Black–Scholes gives the model prices directly. Monte Carlo samples terminal stock prices under the same model and estimates each price by averaging the discounted payoffs.

## Run the example

From the `option-pricer` folder, run:

```powershell
python -m pip install matplotlib
python option_pricer.py
```

The script checks Black–Scholes put–call parity, prints a pricing comparison, and saves `option_price_convergence.png` beside `option_pricer.py`. The pricing functions use Python’s standard library. Matplotlib is used for the chart.

## Reproducible results

The example uses a spot price and strike price of $100, a continuously compounded annual risk-free rate of 5%, annual volatility of 20%, and one year to expiration. The script resets the random seed to `42` before each call and put run. This gives both options the same simulated terminal stock prices at each path count, and larger runs extend the same sequence of draws.

The Black–Scholes benchmarks are **$10.45058 for the call** and **$5.57353 for the put**. Their difference is **$4.87706**, which agrees with the spot price minus the discounted strike under put–call parity.

| Paths | Call estimate | Call std. error | Call 95% CI (approx.) | Put estimate | Put std. error | Put 95% CI (approx.) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | $9.96847 | $1.29527 | $7.42973–$12.50720 | $4.39629 | $0.76274 | $2.90132–$5.89126 |
| 1,000 | $10.40533 | $0.48062 | $9.46331–$11.34735 | $5.80419 | $0.27961 | $5.25616–$6.35222 |
| 10,000 | $10.30949 | $0.14643 | $10.02249–$10.59649 | $5.66683 | $0.08701 | $5.49630–$5.83736 |
| 100,000 | $10.50678 | $0.04677 | $10.41512–$10.59844 | $5.57361 | $0.02741 | $5.51987–$5.62734 |
| 1,000,000 | $10.42792 | $0.01470 | $10.39910–$10.45673 | $5.58292 | $0.00866 | $5.56594–$5.59989 |

![Two panels show Monte Carlo call and put prices by path count, with approximate 95% confidence intervals and a dashed Black–Scholes benchmark in each panel](option_price_convergence.png)

[Open the full-size chart](option_price_convergence.png)

## What the comparison shows

The standard error estimates how much the Monte Carlo price varies across repeated runs with the same path count. It is the sample standard deviation of the individual discounted payoffs divided by the square root of the number of paths. The chart’s approximate 95% confidence intervals extend **1.96 standard errors** on each side of the estimate. If we repeated the simulation with fresh draws at the same path count, about 95% of intervals built this way would contain the model price, provided the normal approximation is accurate.

Increasing from 10,000 to 1,000,000 paths reduced the standard error by about a factor of ten for both options. The absolute gap measures how far a specific estimate lands from Black–Scholes. In this run, the call’s gap grew from $0.04526 at 1,000 paths to $0.14109 at 10,000 paths even as its standard error fell.

## Edge cases

- **At expiration**, each option is worth its payoff at the current stock price.
- **At zero volatility**, the terminal stock price is deterministic. Each pricer uses the discounted payoff at that price, and the Monte Carlo standard error is zero.
- **With fewer than two Monte Carlo paths**, the pricer raises `ValueError` because estimating the sample standard deviation requires at least two observations.

## Run the tests

From the `option-pricer` folder, run the standard-library test suite. Matplotlib is only needed for the chart.

```powershell
python -m unittest -v test_option_pricer
```

The tests cover the Black–Scholes call and put benchmarks, put–call parity, Black–Scholes prices at expiration and at zero volatility, and rejection of zero or one path by both Monte Carlo pricers.
