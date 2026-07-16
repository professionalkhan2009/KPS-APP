import random

BASE_PRICING = {
    "FLIGHT": {"economy": 0.15, "business": 0.40},
    "TRAIN": {"standard": 0.12, "first class": 0.25},
    "BUS": {"standard": 0.06},
    "CAR": {"standard": 0.10, "ev": 0.12},
    "FERRY": {"standard": 0.08}
}

SPEED_KMH = {
    "FLIGHT": 800,
    "TRAIN": 250,
    "BUS": 90,
    "CAR": 110,
    "FERRY": 40
}


def format_travel_time(time_hours):
    """Formats a duration in hours as 'Xhr YY min', e.g. '3hr 49 min'.
    Trips under an hour are shown as just 'YY min' (no leading '0hr')."""
    hours = int(time_hours)
    minutes = int(round((time_hours - hours) * 60))
    if minutes == 60:
        hours += 1
        minutes = 0

    if hours > 0:
        return f"{hours}hr {minutes:02d} min"
    return f"{minutes} min"


def estimate_cost_and_time(mode, travel_class, distance, travel_date):
    base_cost = distance * BASE_PRICING.get(mode, {}).get(travel_class, 0.10)
    speed = SPEED_KMH.get(mode, 100)

    time_hours = distance / speed if speed > 0 else 0
    time_str = format_travel_time(time_hours)

    # --- MOCK PROVIDER API LOGIC ---
    # We use a seed based on the specific route and date to ensure prices stay
    # consistent when clicking around, but change for different dates.
    random.seed(f"{mode}-{distance}-{travel_date.isoformat()}")

    # Weekend premium modifier
    is_weekend = travel_date.weekday() >= 5
    date_modifier = 1.2 if is_weekend else 1.0

    providers = {
        "Booking.com": base_cost * date_modifier * random.uniform(0.95, 1.15),
        "Aviasales.com": base_cost * date_modifier * random.uniform(0.90, 1.10),
        "Skyscanner.com": base_cost * date_modifier * random.uniform(0.88, 1.12)
    }

    # Simulate availability (e.g. sometimes Skyscanner doesn't do buses, or flights are sold out)
    if mode == "CAR":
        providers = {"Own Car": base_cost, "Rental Estimate": base_cost * 1.4}
    else:
        for p in providers.keys():
            # 10% chance a provider is sold out or unavailable for this mode/date
            if random.random() < 0.10:
                providers[p] = None

    return base_cost, time_str, time_hours, providers