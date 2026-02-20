"""
Theme system for the LA28 Olympics Dashboard.

HOW IT WORKS
────────────
The base config.toml sets a clean light theme (the "light" option).
For every other theme we inject CSS that overrides Streamlit's internal
custom-properties so that **all** widgets, sidebar, inputs, text and
containers follow the new palette.  We use the exact same fonts as the
original jrieke/advanced-theming-examples apps:
  - Spotify    → CircularSpotifyText (local .otf in static/)
  - Airbnb     → AirbnbCereal        (local .otf in static/)
  - Apple      → SF Pro Display       (local .otf in static/)
  - Notion     → system ui-sans-serif stack
  - Dark       → Poppins              (local .ttf in static/)
  - Anthropic  → Styrene B            (local .otf in static/)
  - Maxa       → Inter (Google CDN) + Poppins headings (local)
  - OpenAI     → system ui-sans-serif stack

Plotly charts live in an iframe, so CSS cannot reach them.  The helper
apply_plotly_theme(fig) sets font / background / gridlines / colorway
on every figure right before st.plotly_chart().
"""

import streamlit as st

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# THEME REGISTRY
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

THEMES = {
    # ── LIGHT (default – served by config.toml, no CSS injected) ──
    "light": {
        "plotly": {
            "font_family": "sans-serif",
            "font_color": "#0d0d0d",
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "gridcolor": "#e5e5e5",
            "zerolinecolor": "#e5e5e5",
            "colorway": [
                "#0d0d0d", "#2a65aa", "#636363", "#969696",
                "#bdbdbd", "#d9d9d9", "#4393c3", "#2166ac",
            ],
        },
    },

    # ── DARK (Olympic gold on deep-blue) ──
    "dark": {
        "plotly": {
            "font_family": "'Poppins', sans-serif",
            "font_color": "#e8e8e8",
            "paper_bgcolor": "#1e2130",
            "plot_bgcolor": "#1e2130",
            "gridcolor": "#3d4354",
            "zerolinecolor": "#3d4354",
            "colorway": [
                "#FFD700", "#C0C0C0", "#CD7F32", "#4fc3f7",
                "#81c784", "#e57373", "#ba68c8", "#ff8a65",
            ],
        },
    },

    # ── SPOTIFY (green on black, CircularSpotifyText) ──
    "spotify": {
        "plotly": {
            "font_family": "'CircularSpotifyText', sans-serif",
            "font_color": "#FFFFFF",
            "paper_bgcolor": "#121212",
            "plot_bgcolor": "#121212",
            "gridcolor": "#333333",
            "zerolinecolor": "#333333",
            "colorway": [
                "#1ED760", "#1DB954", "#509bf5", "#f573a0",
                "#e8115b", "#ff6437", "#ffc864", "#b3e0ff",
            ],
        },
    },

    # ── AIRBNB (coral pink, AirbnbCereal) ──
    "airbnb": {
        "plotly": {
            "font_family": "'AirbnbCereal', sans-serif",
            "font_color": "#222222",
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "gridcolor": "#DDDDDD",
            "zerolinecolor": "#DDDDDD",
            "colorway": [
                "#FF395D", "#00A699", "#FC642D", "#484848",
                "#767676", "#E07912", "#D93B30", "#6ECEB2",
            ],
        },
    },

    # ── APPLE (blue accent, SF Pro Display) ──
    "apple": {
        "plotly": {
            "font_family": "'SF Pro Display', -apple-system, sans-serif",
            "font_color": "#1d1d1f",
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "gridcolor": "#d2d2d7",
            "zerolinecolor": "#d2d2d7",
            "colorway": [
                "#0071e3", "#34c759", "#ff9500", "#ff3b30",
                "#5856d6", "#ff2d55", "#5ac8fa", "#af52de",
            ],
        },
    },

    # ── NOTION (muted blue, system ui-sans-serif) ──
    "notion": {
        "plotly": {
            "font_family": "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif",
            "font_color": "#37352f",
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "gridcolor": "#D9D9D9",
            "zerolinecolor": "#D9D9D9",
            "colorway": [
                "#2d99eb", "#e7b533", "#62bd8f", "#a57ad9",
                "#ea8b43", "#de66a6", "#02b5d0", "#e05f58",
            ],
        },
    },

    # ── ANTHROPIC (warm terracotta, Styrene B) ──
    "anthropic": {
        "plotly": {
            "font_family": "'Styrene B', sans-serif",
            "font_color": "#3d3a2a",
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "gridcolor": "#d3d2ca",
            "zerolinecolor": "#d3d2ca",
            "colorway": [
                "#bb5a38", "#c47d5e", "#7a6f58", "#a89f8c",
                "#d4a373", "#5e503f", "#6b705c", "#e6ccb2",
            ],
        },
    },

    # ── MAXA (bright blue, Inter + Poppins headings) ──
    "maxa": {
        "plotly": {
            "font_family": "'Inter', sans-serif",
            "font_color": "#262730",
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "gridcolor": "#E7E7E8",
            "zerolinecolor": "#E7E7E8",
            "colorway": [
                "#1476ff", "#469fb5", "#5bbe5d", "#f8c338",
                "#ef5d51", "#a855f7", "#06b6d4", "#f97316",
            ],
        },
    },

    # ── OPENAI (minimal black/white, system font) ──
    "openai": {
        "plotly": {
            "font_family": "ui-sans-serif, -apple-system, system-ui, 'Segoe UI', Helvetica, Arial, sans-serif",
            "font_color": "#0d0d0d",
            "paper_bgcolor": "rgba(0,0,0,0)",
            "plot_bgcolor": "rgba(0,0,0,0)",
            "gridcolor": "#e5e5e5",
            "zerolinecolor": "#e5e5e5",
            "colorway": [
                "#000000", "#2a65aa", "#555555", "#888888",
                "#aaaaaa", "#cccccc", "#4c8bf5", "#1a73e8",
            ],
        },
    },
}


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PLOTLY THEME HELPER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def get_current_theme():
    return st.session_state.get("theme", "light")


def apply_plotly_theme(fig):
    """Apply the active theme's Plotly layout to *fig*.

    Call right before every st.plotly_chart().
    """
    theme_name = get_current_theme()
    t = THEMES.get(theme_name, THEMES["light"])["plotly"]

    fig.update_layout(
        font=dict(family=t["font_family"], color=t["font_color"]),
        paper_bgcolor=t["paper_bgcolor"],
        plot_bgcolor=t["plot_bgcolor"],
        colorway=t["colorway"],
        legend=dict(font=dict(family=t["font_family"], color=t["font_color"])),
    )
    fig.update_xaxes(
        gridcolor=t["gridcolor"], zerolinecolor=t["zerolinecolor"],
        title_font=dict(family=t["font_family"], color=t["font_color"]),
        tickfont=dict(family=t["font_family"], color=t["font_color"]),
    )
    fig.update_yaxes(
        gridcolor=t["gridcolor"], zerolinecolor=t["zerolinecolor"],
        title_font=dict(family=t["font_family"], color=t["font_color"]),
        tickfont=dict(family=t["font_family"], color=t["font_color"]),
    )

    # Geo / choropleth backgrounds
    if hasattr(fig, "data") and any(
        getattr(tr, "type", "") in ("choropleth", "scattergeo", "scattermapbox")
        for tr in fig.data
    ):
        is_dark = theme_name in ("dark", "spotify")
        fig.update_geos(
            bgcolor=t["plot_bgcolor"] if is_dark else "rgba(0,0,0,0)",
            lakecolor="#2a2d3e" if is_dark else "#e0f0ff",
            landcolor="#2a2d3e" if is_dark else "#f0f0f0",
            oceancolor="#1e2130" if is_dark else "#e0f0ff",
        )

    return fig


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# @FONT-FACE RULES  (raw CSS – embedded inside each theme's <style>)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

_FACE_POPPINS = """
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-Regular.ttf') format('truetype'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-SemiBold.ttf') format('truetype'); font-weight: 600; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-Bold.ttf') format('truetype'); font-weight: 700; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-Black.ttf') format('truetype'); font-weight: 900; font-display: swap; }
"""

_FACE_SPOTIFY = """
@font-face { font-family: 'CircularSpotifyText'; src: url('/app/static/CircularSpotifyText/CircularSpotifyText-Light.otf') format('opentype'); font-weight: 300; font-display: swap; }
@font-face { font-family: 'CircularSpotifyText'; src: url('/app/static/CircularSpotifyText/CircularSpotifyText-Book.otf') format('opentype'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'CircularSpotifyText'; src: url('/app/static/CircularSpotifyText/CircularSpotifyText-Medium.otf') format('opentype'); font-weight: 500; font-display: swap; }
@font-face { font-family: 'CircularSpotifyText'; src: url('/app/static/CircularSpotifyText/CircularSpotifyText-Bold.otf') format('opentype'); font-weight: 700; font-display: swap; }
@font-face { font-family: 'CircularSpotifyText'; src: url('/app/static/CircularSpotifyText/CircularSpotifyText-Black.otf') format('opentype'); font-weight: 900; font-display: swap; }
"""

_FACE_AIRBNB = """
@font-face { font-family: 'AirbnbCereal'; src: url('/app/static/cereal/AirbnbCereal_W_Bk.otf') format('opentype'); font-weight: 400; font-display: swap; }
"""

_FACE_APPLE = """
@font-face { font-family: 'SF Pro Display'; src: url('/app/static/sf-pro/SF-Pro-Display-Regular.otf') format('opentype'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'SF Pro Display'; src: url('/app/static/sf-pro/SF-Pro-Display-Semibold.otf') format('opentype'); font-weight: 600; font-display: swap; }
@font-face { font-family: 'SF Mono'; src: url('/app/static/sf-mono/SFMonoRegular.otf') format('opentype'); font-weight: 400; font-display: swap; }
"""

_FACE_STYRENE = """
@font-face { font-family: 'Styrene B'; src: url('/app/static/Styrene_B_Family/StyreneB-Thin-Trial.otf') format('opentype'); font-weight: 100; font-display: swap; }
@font-face { font-family: 'Styrene B'; src: url('/app/static/Styrene_B_Family/StyreneB-Light-Trial.otf') format('opentype'); font-weight: 300; font-display: swap; }
@font-face { font-family: 'Styrene B'; src: url('/app/static/Styrene_B_Family/StyreneB-Regular-Trial.otf') format('opentype'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'Styrene B'; src: url('/app/static/Styrene_B_Family/StyreneB-Medium-Trial.otf') format('opentype'); font-weight: 500; font-display: swap; }
@font-face { font-family: 'Styrene B'; src: url('/app/static/Styrene_B_Family/StyreneB-Bold-Trial.otf') format('opentype'); font-weight: 700; font-display: swap; }
@font-face { font-family: 'Styrene B'; src: url('/app/static/Styrene_B_Family/StyreneB-Black-Trial.otf') format('opentype'); font-weight: 900; font-display: swap; }
"""

_FACE_MAXA = """
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-Regular.ttf') format('truetype'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-Medium.ttf') format('truetype'); font-weight: 500; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-SemiBold.ttf') format('truetype'); font-weight: 600; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-Bold.ttf') format('truetype'); font-weight: 700; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-ExtraBold.ttf') format('truetype'); font-weight: 800; font-display: swap; }
@font-face { font-family: 'Poppins'; src: url('/app/static/Poppins/Poppins-Black.ttf') format('truetype'); font-weight: 900; font-display: swap; }
"""


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# CSS PER THEME
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Each function returns the full <style> block.
# The strategy: override Streamlit's own CSS custom-properties on
# :root / [data-testid="stAppViewContainer"] so that every built-in
# widget (buttons, sliders, selectbox, dataframe, sidebar, etc.)
# picks up the right colours automatically.  Then we add a few
# targeted overrides for metrics, chart containers and headings.


def _dark_css() -> str:
    FF = "'Poppins', sans-serif"
    return f"""<style>
{_FACE_POPPINS}
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #FFD700;
    --background-color: #0e1117;
    --secondary-background-color: #1e2130;
    --text-color: #e8e8e8;
    --font: {FF};
    color-scheme: dark;
}}
html, body, .stApp {{
    background-color: #0e1117 !important;
    color: #e8e8e8 !important;
    font-family: {FF} !important;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}
[data-testid="stHeader"] {{ background: transparent !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #FFD700 !important; font-family: {FF} !important; }}
p, span, label, li, td, th {{ color: #e8e8e8 !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #1a1d29 !important;
}}
section[data-testid="stSidebar"] * {{ color: #e8e8e8 !important; }}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background: linear-gradient(135deg, #1e2130, #262b3d);
    border: 1px solid #FFD700; border-radius: 10px;
    padding: 15px; text-align: center;
}}
div[data-testid="stMetricValue"] {{ color: #FFD700 !important; font-weight: 700; }}
div[data-testid="stMetricDelta"] {{ color: #90EE90 !important; }}

/* ── Inputs ── */
div[data-baseweb="select"] > div {{ background-color: #262b3d !important; color: #fff !important; }}
ul[role="listbox"] {{ background-color: #262b3d !important; }}
li[role="option"]:hover {{ background-color: #3d4354 !important; color: #FFD700 !important; }}
input {{ background-color: #262b3d !important; color: #fff !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ background-color: #1e2130; border-radius: 10px; padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #FFD700 !important; color: #0e1117 !important; font-weight: 700; border: none; }}
.stButton > button:hover {{ background-color: #FFC700 !important; }}
.stDownloadButton > button {{ background-color: #FFD700 !important; color: #0e1117 !important; }}

/* ── Dividers ── */
hr {{ border-color: rgba(255,215,0,0.3) !important; }}

/* ── Tables ── */
div[data-testid="stDataFrame"] {{ background-color: #1e2130; }}
</style>"""


def _spotify_css() -> str:
    FF = "'CircularSpotifyText', sans-serif"
    return f"""<style>
{_FACE_SPOTIFY}
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #1ED760;
    --background-color: #121212;
    --secondary-background-color: #282828;
    --text-color: #FFFFFF;
    --font: {FF};
    color-scheme: dark;
}}
html, body, .stApp {{
    background-color: #121212 !important;
    color: #FFFFFF !important;
    font-family: {FF} !important;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}
[data-testid="stHeader"] {{ background: transparent !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #1ED760 !important; font-family: {FF} !important; font-weight: 900 !important; }}
p, span, label, li, td, th {{ color: #FFFFFF !important; font-family: {FF} !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #000000 !important;
}}
section[data-testid="stSidebar"] * {{ color: #FFFFFF !important; font-family: {FF} !important; }}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background: linear-gradient(135deg, #1DB954, #191414);
    border: 2px solid #1ED760; border-radius: 4px;
    padding: 15px; text-align: center;
}}
div[data-testid="stMetricValue"] {{ color: #1ED760 !important; font-weight: 900; font-size: 1.8rem; }}
div[data-testid="stMetricDelta"] {{ color: #1ED760 !important; }}

/* ── Inputs ── */
div[data-baseweb="select"] > div {{ background-color: #282828 !important; color: #fff !important; }}
ul[role="listbox"] {{ background-color: #282828 !important; }}
li[role="option"]:hover {{ background-color: #333 !important; color: #1ED760 !important; }}
input {{ background-color: #282828 !important; color: #fff !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ background-color: #181818; border-radius: 4px; padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #1ED760 !important; color: #000 !important; font-weight: 700; border: none; border-radius: 24px; font-family: {FF} !important; }}
.stButton > button:hover {{ background-color: #1ed760 !important; transform: scale(1.04); }}
.stDownloadButton > button {{ background-color: #1ED760 !important; color: #000 !important; border-radius: 24px; }}

/* ── Links ── */
a {{ color: #1ED760 !important; }}

/* ── Dividers ── */
hr {{ border-color: rgba(255,255,255,0.1) !important; }}

/* ── Tables ── */
div[data-testid="stDataFrame"] {{ background-color: #181818; }}
</style>"""


def _airbnb_css() -> str:
    FF = "'AirbnbCereal', sans-serif"
    return f"""<style>
{_FACE_AIRBNB}
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #FF395D;
    --background-color: #ffffff;
    --secondary-background-color: #f7f7f7;
    --text-color: #222222;
    --font: {FF};
}}
html, body, .stApp {{
    background-color: #ffffff !important;
    color: #222222 !important;
    font-family: {FF} !important;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #222222 !important; font-family: {FF} !important; font-weight: 700 !important; }}
p, span, label, li, td, th {{ color: #222222 !important; font-family: {FF} !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #ffffff !important;
    border-right: 1px solid #DDDDDD !important;
}}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background: linear-gradient(135deg, #fff0f3, #ffffff);
    border: 2px solid #FF395D; border-radius: 8px;
    padding: 15px; text-align: center;
}}
div[data-testid="stMetricLabel"] {{ color: #484848 !important; }}
div[data-testid="stMetricValue"] {{ color: #FF395D !important; font-weight: 700; }}
div[data-testid="stMetricDelta"] {{ color: #00A699 !important; }}

/* ── Inputs ── */
li[role="option"]:hover {{ background-color: #fff0f3 !important; color: #FF395D !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #FF395D !important; color: #fff !important; font-weight: 600; border: none; border-radius: 8px; font-family: {FF} !important; }}
.stButton > button:hover {{ background-color: #E51C41 !important; }}
.stDownloadButton > button {{ background-color: #FF395D !important; color: #fff !important; border-radius: 8px; }}

/* ── Dividers ── */
hr {{ border-color: #DDDDDD !important; }}
</style>"""


def _apple_css() -> str:
    FF = "'SF Pro Display', -apple-system, sans-serif"
    return f"""<style>
{_FACE_APPLE}
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #0071e3;
    --background-color: #ffffff;
    --secondary-background-color: #f5f5f7;
    --text-color: #1d1d1f;
    --font: {FF};
}}
html, body, .stApp {{
    background-color: #ffffff !important;
    color: #1d1d1f !important;
    font-family: {FF} !important;
    -webkit-font-smoothing: antialiased;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #1d1d1f !important; font-family: {FF} !important; font-weight: 600 !important; }}
p, span, label, li, td, th {{ color: #1d1d1f !important; font-family: {FF} !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #f5f5f7 !important;
}}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background-color: #f5f5f7; border: 1px solid #d2d2d7;
    border-radius: 12px; padding: 15px; text-align: center;
}}
div[data-testid="stMetricLabel"] {{ color: #86868b !important; }}
div[data-testid="stMetricValue"] {{ color: #0071e3 !important; font-weight: 600; }}
div[data-testid="stMetricDelta"] {{ color: #34c759 !important; }}

/* ── Inputs ── */
li[role="option"]:hover {{ background-color: #f5f5f7 !important; color: #0071e3 !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.04); padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #0071e3 !important; color: #fff !important; font-weight: 600; border: none; border-radius: 12px; font-family: {FF} !important; }}
.stButton > button:hover {{ background-color: #0066cc !important; }}
.stDownloadButton > button {{ background-color: #0071e3 !important; color: #fff !important; border-radius: 12px; }}

/* ── Links ── */
a {{ color: #0066cc !important; }}

/* ── Dividers ── */
hr {{ border-color: #d2d2d7 !important; }}
</style>"""


def _notion_css() -> str:
    FF = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    return f"""<style>
{_FACE_APPLE}
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #2483E2;
    --background-color: #ffffff;
    --secondary-background-color: #f8f8f7;
    --text-color: #37352f;
    --font: {FF};
}}
html, body, .stApp {{
    background-color: #ffffff !important;
    color: #37352f !important;
    font-family: {FF} !important;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #37352f !important; font-family: {FF} !important; font-weight: 700 !important; }}
p, span, label, li, td, th {{ color: #37352f !important; font-family: {FF} !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #f8f8f7 !important;
}}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background-color: #ffffff; border: 1px solid #D9D9D9;
    border-radius: 4px; padding: 15px; text-align: center;
}}
div[data-testid="stMetricLabel"] {{ color: #787774 !important; }}
div[data-testid="stMetricValue"] {{ color: #2483E2 !important; font-weight: 600; }}
div[data-testid="stMetricDelta"] {{ color: #55a77c !important; }}

/* ── Inputs ── */
li[role="option"]:hover {{ background-color: #e8f2fa !important; color: #2483E2 !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ border-radius: 4px; padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #2483E2 !important; color: #fff !important; font-weight: 500; border: none; border-radius: 4px; font-family: {FF} !important; }}
.stButton > button:hover {{ background-color: #1a6bc4 !important; }}
.stDownloadButton > button {{ background-color: #2483E2 !important; color: #fff !important; border-radius: 4px; }}

/* ── Links ── */
a {{ color: #2483E2 !important; }}

/* ── Dividers ── */
hr {{ border-color: #D9D9D9 !important; }}
</style>"""


def _anthropic_css() -> str:
    FF = "'Styrene B', sans-serif"
    return f"""<style>
{_FACE_STYRENE}
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #bb5a38;
    --background-color: #f4f3ed;
    --secondary-background-color: #ecebe3;
    --text-color: #3d3a2a;
    --font: {FF};
}}
html, body, .stApp {{
    background-color: #f4f3ed !important;
    color: #3d3a2a !important;
    font-family: {FF} !important;
    -webkit-font-smoothing: antialiased;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #3d3a2a !important; font-family: {FF} !important; font-weight: 500 !important; }}
p, span, label, li, td, th {{ color: #3d3a2a !important; font-family: {FF} !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #e8e7dd !important;
}}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background-color: #ecebe3; border: 1px solid #d3d2ca;
    border-radius: 0.6rem; padding: 15px; text-align: center;
}}
div[data-testid="stMetricLabel"] {{ color: #6b6955 !important; }}
div[data-testid="stMetricValue"] {{ color: #bb5a38 !important; font-weight: 500; }}
div[data-testid="stMetricDelta"] {{ color: #7a6f58 !important; }}

/* ── Inputs ── */
li[role="option"]:hover {{ background-color: #ecebe3 !important; color: #bb5a38 !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ border-radius: 0.6rem; padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #bb5a38 !important; color: #f4f3ed !important; font-weight: 500; border: none; border-radius: 0.6rem; font-family: {FF} !important; }}
.stButton > button:hover {{ background-color: #a44e30 !important; }}
.stDownloadButton > button {{ background-color: #bb5a38 !important; color: #f4f3ed !important; border-radius: 0.6rem; }}

/* ── Links ── */
a {{ color: #3d3a2a !important; }}

/* ── Dividers ── */
hr {{ border-color: #d3d2ca !important; }}
</style>"""


def _maxa_css() -> str:
    FF = "'Inter', sans-serif"
    HF = "'Poppins', sans-serif"
    return f"""<style>
{_FACE_MAXA}
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap');
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #1476ff;
    --background-color: #F7F9FC;
    --secondary-background-color: #F0F2F6;
    --text-color: #262730;
    --font: {FF};
}}
html, body, .stApp {{
    background-color: #F7F9FC !important;
    color: #262730 !important;
    font-family: {FF} !important;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #262730 !important; font-family: {HF} !important; font-weight: 700 !important; }}
p, span, label, li, td, th {{ color: #262730 !important; font-family: {FF} !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #FFFFFF !important;
    border-right: 1px solid #E7E7E8 !important;
}}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background: linear-gradient(135deg, #f0f4ff, #F7F9FC);
    border: 1px solid #E7E7E8; border-radius: 12px;
    padding: 15px; text-align: center;
}}
div[data-testid="stMetricLabel"] {{ color: #666 !important; }}
div[data-testid="stMetricValue"] {{ color: #1476ff !important; font-weight: 700; }}
div[data-testid="stMetricDelta"] {{ color: #5bbe5d !important; }}

/* ── Inputs ── */
li[role="option"]:hover {{ background-color: #e8f0ff !important; color: #1476ff !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ border-radius: 12px; box-shadow: 0 2px 4px rgba(0,0,0,0.04); padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #1476ff !important; color: #fff !important; font-weight: 600; border: none; border-radius: 24px; font-family: {FF} !important; }}
.stButton > button:hover {{ background-color: #0f5fd9 !important; }}
.stDownloadButton > button {{ background-color: #1476ff !important; color: #fff !important; border-radius: 24px; }}

/* ── Links ── */
a {{ color: #1476ff !important; }}

/* ── Dividers ── */
hr {{ border-color: #E7E7E8 !important; }}
</style>"""


def _openai_css() -> str:
    FF = "ui-sans-serif, -apple-system, system-ui, 'Segoe UI', Helvetica, Arial, sans-serif"
    return f"""<style>
/* ── Streamlit variable overrides ── */
:root, [data-testid="stAppViewContainer"] {{
    --primary-color: #000000;
    --background-color: #ffffff;
    --secondary-background-color: #ffffff;
    --text-color: #0d0d0d;
    --font: {FF};
}}
html, body, .stApp {{
    background-color: #ffffff !important;
    color: #0d0d0d !important;
    font-family: {FF} !important;
}}
*, *::before, *::after {{ font-family: {FF} !important; }}

/* ── Typography ── */
h1,h2,h3,h4,h5,h6 {{ color: #0d0d0d !important; font-family: {FF} !important; font-weight: 700 !important; }}
p, span, label, li, td, th {{ color: #0d0d0d !important; font-family: {FF} !important; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background-color: #f9f9f9 !important;
    border-right: 1px solid #e5e5e5 !important;
}}

/* ── Metrics ── */
div[data-testid="stMetric"] {{
    background-color: #ffffff; border: 1px solid #e5e5e5;
    border-radius: 0.5rem; padding: 15px; text-align: center;
}}
div[data-testid="stMetricLabel"] {{ color: #666 !important; }}
div[data-testid="stMetricValue"] {{ color: #0d0d0d !important; font-weight: 700; }}
div[data-testid="stMetricDelta"] {{ color: #2a65aa !important; }}

/* ── Inputs ── */
li[role="option"]:hover {{ background-color: #f4f4f4 !important; color: #000 !important; }}

/* ── Chart containers ── */
.stPlotlyChart {{ border-radius: 0.5rem; padding: 10px; }}

/* ── Buttons ── */
.stButton > button {{ background-color: #000000 !important; color: #fff !important; font-weight: 600; border: none; border-radius: 24px; font-family: {FF} !important; }}
.stButton > button:hover {{ background-color: #333333 !important; }}
.stDownloadButton > button {{ background-color: #000000 !important; color: #fff !important; border-radius: 24px; }}

/* ── Links ── */
a {{ color: #2a65aa !important; text-decoration: none !important; }}

/* ── Dividers ── */
hr {{ border-color: #e5e5e5 !important; }}
</style>"""


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# MAIN ENTRY POINT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

_CSS_MAP = {
    "dark": _dark_css,
    "spotify": _spotify_css,
    "airbnb": _airbnb_css,
    "apple": _apple_css,
    "notion": _notion_css,
    "anthropic": _anthropic_css,
    "maxa": _maxa_css,
    "openai": _openai_css,
}


def apply_custom_style(theme: str = "light") -> None:
    """Inject the active theme's CSS + Google Font into the page.

    Parameters
    ----------
    theme : str
        One of "light", "dark", "spotify", "airbnb", "apple", "notion".
    """
    # Store in session_state so apply_plotly_theme can read it
    st.session_state["theme"] = theme

    # Light theme → config.toml handles everything; no CSS needed
    if theme == "light":
        return

    # Inject theme CSS (includes @font-face + variable overrides + styling)
    css_fn = _CSS_MAP.get(theme)
    if css_fn:
        st.markdown(css_fn(), unsafe_allow_html=True)
