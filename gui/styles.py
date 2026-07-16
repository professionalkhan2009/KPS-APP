import streamlit as st


def apply_custom_styles():
    raw_theme = st.session_state.get('theme_select', 'DARK')
    theme = raw_theme.lower() if raw_theme else 'dark'

    if theme == 'light':
        bg_color = "#f4f5f7"
        text_muted = "#6b7280"
        text_main = "#111827"
        card_title = "#111827"
        input_bg = "#ffffff"
        border_color = "#d1d5db"
        card_border = "#e5e7eb"
        details_bg = "rgba(255, 255, 255, 0.9)"
        co2_bg_empty = "#e5e7eb"
        # Monochrome Theme Colors for Light Mode
        logo_color = "#111827"
        button_bg = "#111827"
        button_text = "#ffffff"
        accent_color = "#111827"
        # Card surface + shadow tuning (light mode)
        card_bg = "#ffffff"
        shadow_color = "rgba(17, 24, 39, 0.08)"
        shadow_color_hover = "rgba(17, 24, 39, 0.16)"
    else:
        bg_color = "#1a1b1e"
        text_muted = "#a0a5b0"
        text_main = "#ffffff"
        card_title = "#ffffff"
        input_bg = "#2b2d31"
        border_color = "#444444"
        card_border = "#333333"
        details_bg = "rgba(43, 45, 49, 0.5)"
        co2_bg_empty = "#2d2f34"
        # Monochrome Theme Colors for Dark Mode
        logo_color = "#ffffff"
        button_bg = "#ffffff"
        button_text = "#111827"
        accent_color = "#ffffff"
        # Card surface + shadow tuning (dark mode)
        card_bg = "#212327"
        shadow_color = "rgba(0, 0, 0, 0.25)"
        shadow_color_hover = "rgba(0, 0, 0, 0.5)"

    st.markdown(
        f"""
        <style>
        /* Import Professional 'Inter' Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        header {{visibility: hidden;}}
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}

        .stApp {{
            background-color: {bg_color};
            background-image: none !important;
            color: {text_muted};
            font-family: 'Inter', sans-serif !important;
        }}

        label, .stSelectbox label, .stDateInput label {{
            color: {text_main} !important;
            font-weight: 600 !important;
            font-size: 13px !important;
            letter-spacing: 0.5px;
        }}

        p, label, span, .app-header, .result-card, .options-found, div[data-baseweb="input"], div[data-baseweb="select"] {{
            font-family: 'Inter', sans-serif !important;
        }}

        /* Specifically target Streamlit Select Box Wrappers to fix the Light/Dark mode bg bug.
           Color the [data-baseweb="select"] container itself (this is the actual box
           with the background/border), matching the same pattern that already works
           for .stDateInput [data-baseweb="input"] below — NOT a nested child div. */
        .stSelectbox [data-baseweb="select"],
        div[data-testid="stSelectbox"] [data-baseweb="select"] {{
            background-color: {input_bg} !important;
            border: 1px solid {border_color} !important;
            border-radius: 4px !important;
        }}

        /* Wildcard every descendant inside the select (value text, wrapper divs,
           indicator container) so nothing nested can paint over the box color above,
           regardless of how many levels BaseWeb wraps the value/icon in. */
        .stSelectbox [data-baseweb="select"] *,
        div[data-testid="stSelectbox"] [data-baseweb="select"] * {{
            background-color: transparent !important;
            color: {text_main} !important;
        }}

        /* Dropdown chevron icon */
        .stSelectbox [data-baseweb="select"] svg,
        div[data-testid="stSelectbox"] [data-baseweb="select"] svg {{
            fill: {text_main} !important;
        }}

        /* Hardcoded dark (not theme-driven) so this always matches the select
           boxes, which currently can't be un-stuck from their dark styling. */
        .stDateInput [data-baseweb="input"] {{
            background-color: #2b2d31 !important;
            border: 1px solid #444444 !important;
            border-radius: 4px !important;
        }}
        .stDateInput [data-baseweb="input"] input {{
            color: #ffffff !important;
            background-color: transparent !important;
        }}

        /* Hardcoded dark (not theme-driven) so this always matches the select
           boxes and date bar, and given the same border as the other inputs
           so it lines up visually instead of looking like a different control. */
        .stButton > button {{
            background-color: #2b2d31 !important;
            color: #ffffff !important;
            border: 1px solid #444444 !important;
            border-radius: 4px !important;
            font-weight: 700 !important;
            width: 100%;
            height: 42px;
            text-transform: uppercase;
            letter-spacing: 1px;
            transition: opacity 0.2s;
        }}
        .stButton > button:hover {{
            opacity: 0.8;
        }}

        /* --- Sort control (segmented pill bar) ---
           Streamlit renders st.radio as a div[data-testid="stRadio"]
           containing its own <label data-testid="stWidgetLabel"> (the
           widget's title, collapsed via label_visibility="collapsed")
           followed by a div[role="radiogroup"] with one <label> per
           option. Every selector below is scoped to *inside* the
           radiogroup specifically, so it only ever touches the option
           pills — never the widget's own title label. */
        div[data-testid="stRadio"] div[role="radiogroup"] {{
            display: flex;
            flex-direction: row;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 2px;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label {{
            background-color: {input_bg} !important;
            border: 1px solid {border_color} !important;
            border-radius: 20px !important;
            padding: 6px 16px !important;
            margin: 0 !important;
            cursor: pointer;
            transition: background-color 0.15s ease, border-color 0.15s ease;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label:hover {{
            border-color: {accent_color} !important;
        }}
        /* Hide the native radio indicator (first child of each option label) */
        div[data-testid="stRadio"] div[role="radiogroup"] label > *:first-child {{
            display: none;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label > *:last-child {{
            padding-left: 0 !important;
            margin-left: 0 !important;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label p {{
            font-size: 12px !important;
            font-weight: 700 !important;
            letter-spacing: 0.5px;
            text-transform: uppercase;
            color: {text_muted} !important;
            margin: 0 !important;
        }}
        /* Checked state, detected via the (visually hidden) native input */
        div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {{
            background-color: {accent_color} !important;
            border-color: {accent_color} !important;
        }}
        div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p {{
            color: {button_text} !important;
        }}

        .header-container {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: -30px;
            width: 100%;
        }}

        .app-header {{
            color: {logo_color};
            font-size: 26px;
            font-weight: 800;
            letter-spacing: 1px;
        }}

        .header-divider {{
            border-bottom: 1px solid {card_border};
            margin-top: 15px;
            margin-bottom: 30px;
            width: 100%;
        }}

        .options-found {{ color: {text_muted}; margin-top: 18px; margin-bottom: 10px; font-size: 13px; font-weight: 700; letter-spacing: 0.5px; text-transform: uppercase; }}

        /* --- Result cards ---
           Upgraded from a flat bordered row to a distinct, elevated card:
           its own surface color, rounded corners, resting shadow, and a
           lift + deeper shadow on hover. */
        .result-card {{
            background-color: {card_bg};
            border: 1px solid {card_border};
            border-radius: 14px;
            padding: 22px 26px;
            margin-bottom: 16px;
            display: flex;
            flex-direction: column;
            box-shadow: 0 1px 3px {shadow_color};
            transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
        }}
        .result-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 16px 28px {shadow_color_hover};
            border-color: {accent_color};
        }}
        /* Disabled-looking N/A cards shouldn't invite interaction */
        .result-card.is-na:hover {{
            transform: none;
            box-shadow: 0 1px 3px {shadow_color};
            border-color: {card_border};
        }}
        .result-main {{ display: flex; justify-content: space-between; align-items: center; width: 100%; }}

        .col-mode {{ width: 18%; display: flex; align-items: center; gap: 12px; }}
        .col-co2 {{ width: 57%; }}
        .col-price {{ width: 25%; text-align: right; }}

        /* Round icon badge identifying the travel mode (flight/train/bus/etc.) */
        .mode-icon-badge {{
            width: 44px;
            height: 44px;
            flex-shrink: 0;
            border-radius: 50%;
            background-color: {input_bg};
            border: 1px solid {card_border};
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            line-height: 1;
        }}
        .mode-text {{ display: flex; flex-direction: column; min-width: 0; }}

        .mode-title {{ color: {card_title}; font-weight: 700; font-size: 18px; letter-spacing: 0.5px; }}
        .mode-provider {{ color: {text_muted}; font-size: 12px; margin-top: 4px; text-transform: uppercase; font-weight: 600; }}

        .progress-bar-bg {{ 
            width: 100%; 
            height: 38px; 
            background-color: {co2_bg_empty}; 
            margin: 12px 0; 
            border-radius: 20px; 
            position: relative;
            overflow: hidden;
            display: flex;
            align-items: center;
        }}

        .progress-bar-fill {{ 
            height: 100%; 
            border-radius: 20px;
            display: flex;
            align-items: center;
            padding-left: 15px;
            transition: width 0.4s ease;
        }}

        .progress-bar-fill.green {{ background-color: #10b981 !important; }}
        .progress-bar-fill.red {{ background-color: #ef4444 !important; }}
        .progress-bar-fill.gray {{ background-color: #6b7280 !important; }}

        .co2-inner-text {{
            color: #ffffff !important;
            font-weight: 700;
            font-size: 13px;
            letter-spacing: 0.5px;
            white-space: nowrap;
            text-shadow: 0px 1px 2px rgba(0,0,0,0.2);
        }}

        .tags-container {{ display: flex; gap: 8px; flex-wrap: wrap; }}
        .tag {{ border: 1px solid {border_color}; padding: 4px 8px; font-size: 11px; font-weight: 600; border-radius: 4px; color: {text_muted}; text-transform: uppercase; }}

        /* Updated dynamic monochrome tag */
        .tag-mono {{ background-color: {logo_color}; color: {bg_color}; border-color: {logo_color}; font-weight: 700; }}

        .tag-green {{ background-color: #10b981; color: #ffffff; border-color: #10b981; font-weight: 700; }}
        .tag-blue {{ background-color: #3b82f6; color: #ffffff; border-color: #3b82f6; font-weight: 700; }}
        .tag-purple {{ background-color: #8b5cf6; color: #ffffff; border-color: #8b5cf6; font-weight: 700; }}

        .price-val {{ color: {card_title}; font-weight: 700; font-size: 22px; display: block; }}
        .time-val {{ font-size: 14px; font-weight: 600; color: {text_muted}; display: block; margin-top: 4px; }}

        .eco-details {{ margin-top: 15px; padding-top: 10px; width: 100%; }}
        .eco-details summary {{ cursor: pointer; color: {text_muted}; font-size: 13px; font-weight: 600; text-transform: uppercase; list-style: none; display: flex; align-items: center; transition: color 0.2s ease;}}
        .eco-details summary:hover {{ color: {text_main}; }}
        .eco-details summary::-webkit-details-marker {{ display: none; }}
        .eco-details summary:before {{ content: "+ "; margin-right: 6px; color: {accent_color}; font-size: 16px; font-weight: normal;}}
        .eco-details[open] summary:before {{ content: "- "; }}
        .details-content {{ margin-top: 12px; font-size: 14px; color: {text_muted}; background: {details_bg}; padding: 16px; border-left: 4px solid {accent_color}; border-radius: 0 4px 4px 0; line-height: 1.6; }}
        .details-content strong {{ color: {text_main}; font-weight: 600; }}
        .eco-details-na {{ margin-top: 12px; font-size: 13px; font-weight: 600; color: #6b7280; }}

        .compare-container {{ margin-bottom: 15px; }}
        .compare-title {{ color: {text_main}; font-weight: 700; font-size: 12px; letter-spacing: 0.5px; margin-bottom: 10px; text-transform: uppercase; }}
        .compare-row {{ display: flex; align-items: center; gap: 10px; padding: 6px 0; }}
        .compare-mode {{ width: 70px; flex-shrink: 0; font-size: 12px; font-weight: 600; color: {text_muted}; text-transform: uppercase; }}
        .compare-bar-bg {{ flex: 1; height: 10px; background-color: {co2_bg_empty}; border-radius: 6px; overflow: hidden; }}
        .compare-bar-fill {{ height: 100%; border-radius: 6px; transition: width 0.4s ease; }}
        .compare-bar-fill.baseline {{ background-color: {text_muted} !important; }}
        .compare-bar-fill.worse {{ background-color: #ef4444 !important; }}
        .compare-bar-fill.better {{ background-color: #10b981 !important; }}
        .compare-value {{ width: 90px; flex-shrink: 0; text-align: right; font-size: 11px; font-weight: 600; color: {text_muted}; white-space: nowrap; }}
        .compare-row.current .compare-mode {{ color: {text_main}; font-weight: 700; }}
        .compare-row.current .compare-value {{ color: {text_main}; font-weight: 700; }}

        .provider-list-title {{ color: {text_main}; font-weight: 700; font-size: 12px; letter-spacing: 0.5px; margin-bottom: 10px; text-transform: uppercase;}}
        .provider-item {{ display: flex; justify-content: space-between; border-bottom: 1px dashed {border_color}; padding: 8px 0; font-size: 14px; font-weight: 500; }}
        .provider-item:last-child {{ border-bottom: none; }}
        .provider-item.best-price .p-price {{ color: #10b981; font-weight: 700; }}
        .p-name {{ color: {text_muted}; }}
        .p-price {{ color: {text_main}; }}
        .sold-out {{ color: #ef4444 !important; font-style: italic; }}

        div[data-baseweb="calendar"] div[data-baseweb="select"] {{ margin: 0 4px !important; }}
        div[data-baseweb="calendar"] > div:first-child {{ justify-content: center !important; gap: 5px !important; }}
        </style>
        """,
        unsafe_allow_html=True
    )