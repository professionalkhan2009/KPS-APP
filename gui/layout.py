import streamlit as st
import datetime
from utils.data import get_countries, get_cities, calculate_distance, calculate_emissions, calculate_equivalents, is_ferry_available
from utils.pricing import estimate_cost_and_time
from gui.components import render_result_row

# Maps the human-readable sort label shown in the pill control to the
# result-dict key it should sort by.
SORT_OPTIONS = {
    "Best Balance": "score",
    "Lowest CO2": "co2",
    "Cheapest": "price",
    "Fastest": "time_hours",
}


def render_main_layout():
    if 'has_searched' not in st.session_state:
        st.session_state['has_searched'] = False

    header_col, theme_col, curr_col = st.columns([5, 1, 1])
    with header_col:
        st.markdown('<div class="app-header">ECOROUTE</div>', unsafe_allow_html=True)
    with theme_col:
        # State is automatically managed by the key parameter
        st.selectbox("THEME", options=["DARK", "LIGHT"], index=0, label_visibility="collapsed", key="theme_select")
    with curr_col:
        currency = st.selectbox("CURRENCY", options=["GBP", "EUR", "USD"], index=0, label_visibility="collapsed")

    st.markdown('<div class="header-divider"></div>', unsafe_allow_html=True)

    # --- Row 1: origin & destination, each as country then city.
    # City options are re-filtered to whichever country is currently
    # selected, so the dropdown only ever shows cities in that country. ---
    origin_country_col, origin_city_col, dest_country_col, dest_city_col = st.columns([1.3, 1.3, 1.3, 1.3])

    all_countries = get_countries()

    with origin_country_col:
        origin_country = st.selectbox("ORIGIN COUNTRY", options=all_countries, index=0, key="origin_country")
    with origin_city_col:
        origin_cities = get_cities(origin_country)
        # Keying on the country name gives each country its own remembered
        # city selection and always resets to a valid option when the
        # country changes, instead of carrying over a stale city index.
        origin_city = st.selectbox("ORIGIN CITY", options=origin_cities, index=0, key=f"origin_city_{origin_country}")

    with dest_country_col:
        default_dest_index = 1 if len(all_countries) > 1 else 0
        dest_country = st.selectbox("DESTINATION COUNTRY", options=all_countries, index=default_dest_index, key="dest_country")
    with dest_city_col:
        dest_cities = get_cities(dest_country)
        dest_city = st.selectbox("DESTINATION CITY", options=dest_cities, index=0, key=f"dest_city_{dest_country}")

    # --- Row 2: trip details ---
    col3, col4, col5, col6 = st.columns([1.5, 1, 1.2, 0.8])

    with col3:
        travel_date = st.date_input("DATE", value=datetime.date(2026, 8, 1))
    with col4:
        trip = st.selectbox("TRIP", options=["One way", "Return"], index=0)
    with col5:
        class_pref = st.selectbox("CLASS", options=["Economy / Std", "Business / 1st"], index=0)
    with col6:
        st.write("")
        st.write("")
        if st.button("SEARCH"):
            st.session_state['has_searched'] = True

    if st.session_state['has_searched']:
        multiplier = 2.0 if trip == "Return" else 1.0
        base_distance = calculate_distance(origin_country, origin_city, dest_country, dest_city)
        total_distance = base_distance * multiplier

        rates = {"EUR": 1.0, "GBP": 0.85, "USD": 1.10}
        curr_rate = rates.get(currency, 1.0)

        class_map = {
            "Economy / Std": {"FLIGHT": "economy", "TRAIN": "standard", "BUS": "standard", "CAR": "standard",
                              "FERRY": "standard"},
            "Business / 1st": {"FLIGHT": "business", "TRAIN": "first class", "BUS": "standard", "CAR": "standard",
                               "FERRY": "standard"}
        }

        modes_to_check = ["BUS", "TRAIN", "CAR", "FERRY", "FLIGHT"]

        flight_class = class_map[class_pref]["FLIGHT"]
        flight_emissions = calculate_emissions("FLIGHT", flight_class, total_distance)

        results = []

        for mode in modes_to_check:
            travel_class = class_map[class_pref][mode]

            if mode == "FERRY" and not is_ferry_available(origin_country, dest_country):
                results.append({
                    "mode": mode, "is_na": True, "score": float('inf'), "co2": 0,
                    "travel_class": travel_class, "trees": 0, "car_km": 0,
                    "price": 0, "time_hours": float('inf'), "time_str": "-",
                    "is_high": False, "bar_width": 0, "providers": {}, "best_provider": None
                })
                continue

            co2 = calculate_emissions(mode, travel_class, total_distance)
            trees, car_km = calculate_equivalents(co2)
            base_price, time_str, time_hours, providers = estimate_cost_and_time(mode, travel_class, total_distance,
                                                                                 travel_date)

            converted_providers = {k: (v * curr_rate if v is not None else None) for k, v in providers.items()}

            available_prices = [(k, v) for k, v in converted_providers.items() if v is not None]
            if available_prices:
                best_provider, final_price = min(available_prices, key=lambda x: x[1])
            else:
                best_provider = "Estimated"
                final_price = base_price * curr_rate

            is_high = co2 > 100
            bar_width = min((co2 / max(flight_emissions, 1)) * 100, 100)

            convenience_efficiency_score = co2 + (time_hours * 10)

            results.append({
                "mode": mode, "is_na": False, "score": convenience_efficiency_score,
                "co2": co2, "travel_class": travel_class, "trees": trees,
                "car_km": car_km, "price": final_price, "time_hours": time_hours, "time_str": time_str,
                "is_high": is_high, "bar_width": bar_width,
                "providers": converted_providers, "best_provider": best_provider
            })

        valid_results = [r for r in results if not r["is_na"]]
        comparison_data = []
        if valid_results:
            cheapest_price = min(r["price"] for r in valid_results)
            fastest_time = min(r["time_hours"] for r in valid_results)
            best_score = min(r["score"] for r in valid_results)

            for r in results:
                if not r["is_na"]:
                    r["is_cheapest"] = (r["price"] == cheapest_price)
                    r["is_fastest"] = (r["time_hours"] == fastest_time)
                    r["is_best_balance"] = (r["score"] == best_score)
                else:
                    r["is_cheapest"] = False
                    r["is_fastest"] = False
                    r["is_best_balance"] = False

            # Mode + CO2 for every available option, used to render the
            # cross-option comparison bar inside each result's details dropdown.
            comparison_data = [(r["mode"], r["co2"]) for r in valid_results]
            comparison_data.sort(key=lambda x: x[1])

        # --- Results header + sort control bar ---
        # Count only routes that are actually available (excludes e.g. a
        # FERRY option that's N/A because the route has no sea crossing).
        options_found_count = len(valid_results)

        st.markdown(
            f'<div class="options-found">{options_found_count} OPTION(S) FOUND &middot; '
            f'{origin_city}, {origin_country} &rarr; {dest_city}, {dest_country}</div>',
            unsafe_allow_html=True
        )
        sort_choice = st.radio(
            "SORT BY",
            options=list(SORT_OPTIONS.keys()),
            index=0,
            horizontal=True,
            label_visibility="collapsed",
            key="sort_choice"
        )

        # N/A entries (e.g. no ferry crossing on this route) always sort last,
        # regardless of which sort criterion is active.
        sort_field = SORT_OPTIONS[sort_choice]
        results.sort(key=lambda r: (r["is_na"], r[sort_field]))

        for res in results:
            render_result_row(
                mode=res["mode"],
                co2=res["co2"],
                co2_class=res["travel_class"],
                trees=res["trees"],
                car_km=res["car_km"],
                price=res["price"],
                currency=currency,
                time=res["time_str"],
                is_high_emission=res["is_high"],
                bar_width=res["bar_width"],
                is_na=res["is_na"],
                is_recommended=res.get("is_best_balance", False),
                is_cheapest=res.get("is_cheapest", False),
                is_fastest=res.get("is_fastest", False),
                providers=res.get("providers", {}),
                best_provider=res.get("best_provider"),
                comparison_data=comparison_data
            )