import math

# Cities grouped by country. To extend coverage, add more entries to a
# country's dict or add a new country key entirely — the city dropdown,
# distance calculation, and ferry-availability check all pick it up
# automatically, no other code needs to change.
COUNTRIES = {
    "Germany": {
        "Berlin": (52.5200, 13.4050),
        "Munich": (48.1351, 11.5820),
        "Hamburg": (53.5511, 9.9937),
        "Frankfurt": (50.1109, 8.6821),
    },
    "France": {
        "Paris": (48.8566, 2.3522),
        "Lyon": (45.7640, 4.8357),
        "Marseille": (43.2965, 5.3698),
        "Nice": (43.7102, 7.2620),
    },
    "United Kingdom": {
        "London": (51.5074, -0.1278),
        "Manchester": (53.4808, -2.2426),
        "Edinburgh": (55.9533, -3.1883),
        "Birmingham": (52.4862, -1.8904),
    },
    "Italy": {
        "Rome": (41.9028, 12.4964),
        "Milan": (45.4642, 9.1900),
        "Naples": (40.8518, 14.2681),
        "Venice": (45.4408, 12.3155),
    },
    "Spain": {
        "Madrid": (40.4168, -3.7038),
        "Barcelona": (41.3851, 2.1734),
        "Valencia": (39.4699, -0.3763),
        "Seville": (37.3891, -5.9845),
    },
}

# Countries that require a sea crossing to reach continental Europe.
# is_ferry_available() uses this so the FERRY option only shows up when
# exactly one side of the trip is on one of these landmasses.
ISLAND_COUNTRIES = {"United Kingdom"}

CO2_FACTORS = {
    "FLIGHT": {"economy": 0.150, "business": 0.450},
    "TRAIN": {"standard": 0.035, "first class": 0.045},
    "BUS": {"standard": 0.040},
    "CAR": {"standard": 0.120, "ev": 0.050},
    "FERRY": {"standard": 0.110}
}


def get_countries():
    return list(COUNTRIES.keys())


def get_cities(country):
    return list(COUNTRIES.get(country, {}).keys())


def get_city_coords(country, city):
    return COUNTRIES.get(country, {}).get(city)


def is_ferry_available(origin_country, dest_country):
    # Logical XOR: True if exactly one side of the trip is an island
    # country, meaning a sea crossing is required.
    return (origin_country in ISLAND_COUNTRIES) ^ (dest_country in ISLAND_COUNTRIES)


def calculate_distance(origin_country, origin_city, dest_country, dest_city):
    coords1 = get_city_coords(origin_country, origin_city)
    coords2 = get_city_coords(dest_country, dest_city)
    if coords1 is None or coords2 is None:
        return 1000.0

    lat1, lon1 = coords1
    lat2, lon2 = coords2

    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


def calculate_emissions(mode, travel_class, distance):
    if mode in CO2_FACTORS and travel_class in CO2_FACTORS[mode]:
        factor = CO2_FACTORS[mode][travel_class]
        return distance * factor
    return 0.0


def calculate_equivalents(co2_kg):
    trees_per_year = co2_kg / 21.0
    car_km = co2_kg / 0.120
    return trees_per_year, car_km