#Options Pricing File 1
import math
import random
import statistics
from pathlib import Path

def european_call_payoff(spot_at_expiry, strike_price):
    """Calculate the payoff of a European call option given the spot price and strike price."""
    return max(spot_at_expiry - strike_price, 0)

def european_put_payoff(spot_at_expiry, strike_price):
    """Calculate the payoff of a European put option given the spot price and strike price."""
    return max(strike_price - spot_at_expiry, 0)

def discount_payoff(payoff, annual_risk_free_rate, years):
    """Discounts the payoff back to present value with inputs of annual risk free rate and years."""
    return payoff * math.exp(-annual_risk_free_rate * years)

def terminal_stock_price(spot, annual_risk_free_rate, volatility, years, z):
    """Uses the Black-Scholes model to compute terminal stock price given initial stock price, risk free rate, volatility, years since initial, z (the draw from the standard normal distribution)"""
    return spot * math.exp((annual_risk_free_rate - 0.5*volatility**2)*years + volatility*math.sqrt(years)*z)

def monte_carlo_call_prices(spot, strike, annual_risk_free_rate, volatility, years, num_paths):
    """Calulates the predicted payoff of a call option using Monte Carlo"""
    total_payoff = 0
    discounted_payoffs = []
    if num_paths < 2:
        raise ValueError("num_paths must be at least 2 to estimate standard error")
    for i in range(num_paths):
        norm_draw = random.gauss(0, 1)
        Term = terminal_stock_price(spot, annual_risk_free_rate, volatility, years, norm_draw)
        payoff = european_call_payoff(Term, strike)
        discounted_payoff = discount_payoff(payoff, annual_risk_free_rate, years)
        discounted_payoffs.append(discounted_payoff)
        total_payoff += discounted_payoff

    mean = total_payoff/len(discounted_payoffs)
    error = statistics.stdev(discounted_payoffs)/math.sqrt(num_paths)

    return mean, error

def monte_carlo_put_prices(spot, strike, annual_risk_free_rate, volatility, years, num_paths):
    """Calulates the predicted payoff of a put option using Monte Carlo"""
    total_payoff = 0
    discounted_payoffs = []
    if num_paths < 2:
        raise ValueError("num_paths must be at least 2 to estimate standard error")
    for i in range(num_paths):
        norm_draw = random.gauss(0, 1)
        Term = terminal_stock_price(spot, annual_risk_free_rate, volatility, years, norm_draw)
        payoff = european_put_payoff(Term, strike)
        discounted_payoff = discount_payoff(payoff, annual_risk_free_rate, years)
        discounted_payoffs.append(discounted_payoff)
        total_payoff += discounted_payoff

    mean = total_payoff/len(discounted_payoffs)
    error = statistics.stdev(discounted_payoffs)/math.sqrt(num_paths)

    return mean, error

def black_scholes_call_price(spot, strike, annual_risk_free_rate, volatility, years):
    """Calulates a call price using Black-Scholes"""
    if years == 0:
        return european_call_payoff(spot, strike)
    elif volatility == 0:
        return european_call_payoff(spot*math.exp(annual_risk_free_rate*years), strike)*math.exp(-annual_risk_free_rate*years)
    else:
        d1 = (math.log(spot/strike) + (annual_risk_free_rate + 0.5*volatility**2)*years)/(volatility*math.sqrt(years))
        d2 = d1 - volatility*math.sqrt(years)
        return spot*statistics.NormalDist().cdf(d1) - strike*math.exp(-annual_risk_free_rate*years)*statistics.NormalDist().cdf(d2)

def black_scholes_put_price(spot, strike, annual_risk_free_rate, volatility, years):
    """Calulates a put price using Black-Scholes"""
    if years == 0:
        return european_put_payoff(spot, strike)
    elif volatility == 0:
        return european_put_payoff(spot*math.exp(annual_risk_free_rate*years), strike)*math.exp(-annual_risk_free_rate*years)
    else:
        d1 = (math.log(spot/strike) + (annual_risk_free_rate + 0.5*volatility**2)*years)/(volatility*math.sqrt(years))
        d2 = d1 - volatility*math.sqrt(years)
        return strike*math.exp(-annual_risk_free_rate*years)*statistics.NormalDist().cdf(-d2) - spot*statistics.NormalDist().cdf(-d1)



#runs with seed 42, finds estimate and error
if __name__ == "__main__":
    import matplotlib.pyplot as plt
    inputs = (100, 100, 0.05, 0.20, 1)
    call_benchmark = black_scholes_call_price(*inputs)
    put_benchmark = black_scholes_put_price(*inputs)
    assert math.isclose(call_benchmark - put_benchmark, inputs[0] - inputs[1]*math.exp(-inputs[2]*inputs[4])), "Black-Scholes put-call parity check failed"

    print(f"Black-Scholes benchmarks   Call ${call_benchmark:.5f}   Put ${put_benchmark:.5f}")
    print(f"{'':>9} | {'Monte Carlo call ($)':^38} | {'Monte Carlo put ($)':^38}")
    headings = f"{'Price':>12} {'Std. error':>12} {'Abs. gap':>12}"
    print(f"{'Paths':>9} | {headings} | {headings}")
    print(f"{'-' * 10}+{'-' * 40}+{'-' * 39}")

    call_prices = []
    call_standard_errors = []
    put_prices = []
    put_standard_errors = []
    path_counts = [100, 1000, 10000, 100000, 1000000]
    for num_paths in path_counts:
        random.seed(42)
        call_price, call_standard_error = monte_carlo_call_prices(*inputs, num_paths)
        random.seed(42)
        put_price, put_standard_error = monte_carlo_put_prices(*inputs, num_paths)
        call_gap = abs(call_price - call_benchmark)
        call_prices.append(call_price)
        call_standard_errors.append(call_standard_error)
        put_gap = abs(put_price - put_benchmark)
        put_prices.append(put_price)
        put_standard_errors.append(put_standard_error)
        print(
            f"{num_paths:>9,} | {call_price:>12.5f} {call_standard_error:>12.5f} {call_gap:>12.5f}"
            f" | {put_price:>12.5f} {put_standard_error:>12.5f} {put_gap:>12.5f}"
        )

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharex=True)
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.18, top=0.77, wspace=0.20)
    fig.suptitle("European option prices by simulation count", fontsize=17, fontweight="bold")
    fig.supxlabel("Number of simulation paths (log scale)", y=0.055, fontsize=11)
    fig.supylabel("Option price ($)", x=0.025, fontsize=11)

    series = (
        ("European call", call_prices, call_standard_errors, call_benchmark),
        ("European put", put_prices, put_standard_errors, put_benchmark),
    )
    for ax, (title, prices, standard_errors, benchmark) in zip(axes, series):
        confidence_widths = [1.96 * error for error in standard_errors]
        ax.set_title(title, loc="left", fontsize=12, fontweight="bold")
        ax.set_xscale("log")
        ax.set_xticks(path_counts, labels=[f"{count:,}" for count in path_counts])
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#e2e8f0")
        ax.spines[["top", "right"]].set_visible(False)
        ax.errorbar(
            path_counts, prices, yerr=confidence_widths, fmt="o-", capsize=4,
            color="#12646b", label="Monte Carlo (approx. 95% CI)",
        )
        ax.axhline(benchmark, linestyle="--", color="#a44530", label="Black–Scholes")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.91), ncols=2, frameon=False)
    chart_path = Path(__file__).resolve().with_name("option_price_convergence.png")
    fig.savefig(chart_path, dpi=180)
    plt.show()
