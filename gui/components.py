import streamlit as st

MODE_ICONS = {
    "FLIGHT": "✈️",
    "TRAIN": "🚆",
    "BUS": "🚌",
    "CAR": "🚗",
    "FERRY": "⛴️",
}


def render_result_row(mode, co2, co2_class, trees, car_km, price, currency, time,
                      is_high_emission=False, bar_width=50, is_na=False, is_recommended=False,
                      is_cheapest=False, is_fastest=False, providers=None, best_provider=None,
                      comparison_data=None):
    icon = MODE_ICONS.get(mode, "🌍")

    if is_na:
        html = (
            f'<div class="result-card is-na" style="opacity: 0.4;">'
            f'<div class="result-main">'
            f'<div class="col-mode">'
            f'<div class="mode-icon-badge">{icon}</div>'
            f'<div class="mode-text"><div class="mode-title">{mode}</div></div>'
            f'</div>'
            f'<div class="col-co2">'
            f'<div class="progress-bar-bg">'
            f'<div class="progress-bar-fill gray" style="width: 100%;">'
            f'<span class="co2-inner-text" style="color: #ffffff !important;">FERRY OPTION N/A</span>'
            f'</div>'
            f'</div>'
            f'</div>'
            f'<div class="col-price"><div class="price-val">N/A</div><div class="time-val">-</div></div>'
            f'</div>'
            f'<div class="eco-details-na">Route entirely land-based (no sea crossing)</div>'
            f'</div>'
        )
        st.markdown(html, unsafe_allow_html=True)
        return

    color_class = "red" if is_high_emission else "green"

    tags_html = ''
    if is_recommended: tags_html += f'<span class="tag tag-green">BEST BALANCE</span>'
    if is_cheapest: tags_html += f'<span class="tag tag-blue">CHEAPEST</span>'
    if is_fastest: tags_html += f'<span class="tag tag-purple">FASTEST</span>'

    providers_html = ""
    if providers:
        providers_html += '<div class="provider-list-title">LIVE AVAILABILITY:</div>'
        for name, p_price in providers.items():
            if p_price is None:
                providers_html += f'<div class="provider-item"><span class="p-name">{name}</span><span class="p-price sold-out">Unavailable</span></div>'
            else:
                is_best = (p_price == price)
                best_class = "best-price" if is_best else ""
                providers_html += f'<div class="provider-item {best_class}"><span class="p-name">{name}</span><span class="p-price">{p_price:.2f} {currency}</span></div>'

    # Cross-option CO2 comparison bar chart, replacing the old single "vs flight" tag.
    # Bars show how much *worse* (red) or *better* (green) each other option is
    # relative to this one, not absolute CO2 magnitude.
    comparison_html = ""
    if comparison_data:
        current_co2 = next((c for m, c in comparison_data if m == mode), co2) or co2
        if current_co2 <= 0:
            current_co2 = 1

        pct_diffs = []
        for comp_mode, comp_co2 in comparison_data:
            pct = 0.0 if comp_mode == mode else ((comp_co2 - current_co2) / current_co2) * 100
            pct_diffs.append((comp_mode, comp_co2, pct))

        max_abs_pct = max((abs(p) for _, _, p in pct_diffs if p != 0), default=0) or 1

        rows_html = ""
        for comp_mode, comp_co2, pct in pct_diffs:
            row_class = " current" if comp_mode == mode else ""
            if comp_mode == mode:
                bar_pct = 100
                bar_color_class = "baseline"
                label = "SELECTED"
            else:
                bar_pct = min((abs(pct) / max_abs_pct) * 100, 100)
                bar_color_class = "worse" if pct > 0 else "better"
                sign = "+" if pct > 0 else "-"
                label = f"{sign}{abs(pct):.0f}% {'MORE' if pct > 0 else 'LESS'}"
            rows_html += (
                f'<div class="compare-row{row_class}">'
                f'<span class="compare-mode">{comp_mode}</span>'
                f'<div class="compare-bar-bg"><div class="compare-bar-fill {bar_color_class}" style="width: {bar_pct}%;"></div></div>'
                f'<span class="compare-value">{label}</span>'
                f'</div>'
            )
        comparison_html = (
            f'<div class="compare-container">'
            f'<div class="compare-title">How Other Options Compare</div>'
            f'{rows_html}'
            f'</div>'
        )

    provider_subtext = f'<div class="mode-provider">via {best_provider}</div>' if best_provider else ''

    display_bar_width = max(bar_width, 30)

    html = (
        f'<div class="result-card">'
        f'<div class="result-main">'
        f'<div class="col-mode">'
        f'<div class="mode-icon-badge">{icon}</div>'
        f'<div class="mode-text"><div class="mode-title">{mode}</div>{provider_subtext}</div>'
        f'</div>'
        f'<div class="col-co2">'
        f'<div class="progress-bar-bg">'
        f'<div class="progress-bar-fill {color_class}" style="width: {display_bar_width}%;">'
        f'<span class="co2-inner-text">{co2:.1f} KG CO2 · {co2_class.upper()}</span>'
        f'</div>'
        f'</div>'
        f'<div class="tags-container" style="display:flex; gap:8px;">{tags_html}</div>'
        f'</div>'
        f'<div class="col-price"><div class="price-val">{price:.2f} {currency}</div><div class="time-val">{time}</div></div>'
        f'</div>'
        f'<details class="eco-details">'
        f'<summary>View Pricing & Impact Details</summary>'
        f'<div class="details-content">'
        f'<div style="margin-bottom: 15px;">The CO2 emissions for this journey are roughly equivalent to planting <strong>{trees:.1f} trees per year</strong>, '
        f'or driving <strong>{car_km:.1f} km</strong> in a standard gasoline car.</div>'
        f'{comparison_html}'
        f'{providers_html}'
        f'</div>'
        f'</details>'
        f'</div>'
    )
    st.markdown(html, unsafe_allow_html=True)