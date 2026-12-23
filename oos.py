"""Out-of-stock (OOS) lost-sales estimator.

Open-source version of the DigiSkala OOS Lost Sales Calculator:
https://digiskala.com/oos-lost-sales-calculator/
"""


def calculate_oos_loss(price, avg_daily_units, oos_days, margin_pct):
    """Estimate sales lost while a listing is out of stock.

    price is the selling price per unit (INR), avg_daily_units is the normal
    daily unit sales rate, oos_days is how long the listing was (or will be)
    out of stock, and margin_pct is contribution margin as a percentage of
    price. Raises ValueError on negative inputs or margin above 100.
    """
    for name, value in (("price", price),
                        ("avg_daily_units", avg_daily_units),
                        ("oos_days", oos_days), ("margin_pct", margin_pct)):
        if value is None or value < 0:
            raise ValueError(f"{name} must be zero or greater")
    if margin_pct > 100:
        raise ValueError("margin_pct must not exceed 100")

    lost_units = avg_daily_units * oos_days
    lost_gmv = lost_units * price
    lost_contribution = lost_gmv * margin_pct / 100
    return {
        "lost_units": lost_units,
        "lost_gmv": lost_gmv,
        "lost_contribution": lost_contribution,
        "daily_lost_gmv": avg_daily_units * price,
        "daily_lost_contribution": avg_daily_units * price * margin_pct / 100,
    }
