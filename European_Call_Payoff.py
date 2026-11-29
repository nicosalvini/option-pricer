#Options Pricing File 1
import math
import random
import statistics

def european_call_payoff(spot_at_expiry, strike_price):
    """Calculate the payoff of a European call option given the spot price and strike price."""
    return max(spot_at_expiry - strike_price, 0)

def discount_payoff(payoff, annual_risk_free_rate, years):
    """Discounts the payoff back to present value with inputs of annual risk free rate and years."""
    return payoff * math.exp(-annual_risk_free_rate * years)

def terminal_stock_price(spot, annual_risk_free_rate, volatility, years, z):
    """Uses the Black-Scholes model to compute terminal stock price given initial stock price, risk free rate, volatility, years since initial, z (the draw from the standard normal distribution)"""
    return spot * math.exp((annual_risk_free_rate - 0.5*volatility**2)*years + volatility*math.sqrt(years)*z)

def monte_carlo_call_prices(spot, strike, annual_risk_free_rate, volatility, years, num_paths):
    """Calulates the predicted payoff of an option using Monte Carlo"""
    total_payoff = 0
    discounted_payoffs = []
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

def black_scholes_call_price(spot, strike, annual_risk_free_rate, volatility, years):
    """Calulates a call price using Black-Scholes"""
    d1 = (math.log(spot/strike) + (annual_risk_free_rate + 0.5*volatility**2)*years)/(volatility*math.sqrt(years))
    d2 = d1 - volatility*math.sqrt(years)
    return spot*statistics.NormalDist().cdf(d1) - strike*math.exp(-annual_risk_free_rate*years)*statistics.NormalDist().cdf(d2)

#runs with seed 42, finds estimate and error
if __name__ == "__main__":
    import matplotlib.pyplot as plt
    inputs = (100, 100, 0.05, 0.20, 1)
    benchmark = black_scholes_call_price(*inputs)
    print(f"Black-Scholes price: ${benchmark:.5f}")
    print(f"{'Paths':>8} {'MC price':>12} {'Std. error':>12} {'Absolute gap':>14}")

    prices = []
    standard_errors = []
    path_counts = [100, 1000, 10000, 100000, 1000000]
    for num_paths in path_counts:
        random.seed(42)
        price, standard_error = monte_carlo_call_prices(*inputs, num_paths)
        gap = abs(price - benchmark)
        prices.append(price)
        standard_errors.append(standard_error)
        print(f"{num_paths:>8,} {price:>12.5f} {standard_error:>12.5f} {gap:>14.5f}")

    plt.errorbar(path_counts, prices, yerr=standard_errors, fmt="o-", capsize=4, label="Monte Carlo (±1)")
    plt.axhline(benchmark, label="Black-Scholes")
    plt.xscale("log")
    plt.xlabel("Number of simulation paths")
    plt.ylabel("European call price ($)")
    plt.legend()
    plt.savefig("monte_carlo_convergence.png")
    plt.show()
