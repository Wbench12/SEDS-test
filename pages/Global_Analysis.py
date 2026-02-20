"""
LA28 Olympics Dashboard - Page 2: Global Analysis (World View)

Geographical and hierarchical analysis of medal data.
Per official requirements:
- World Medal Map (Choropleth)
- Medal Hierarchy by Continent (Sunburst/Treemap)
- Continent vs Medals (Grouped Bar Chart)
- Country vs Medals - Top 20 (Grouped Bar Chart)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.shared_filters import render_global_filters, apply_filters, get_continent
from utils.style import apply_custom_style, apply_plotly_theme

st.set_page_config(
    layout="wide",
    page_title="Global Analysis | LA28 Dashboard",
    page_icon="",
    initial_sidebar_state="expanded",
)

DATA_PATH = Path(__file__).parent.parent / "data"


@st.cache_data
def load_medals_total():
    """Load medal totals by country."""
    try:
        df = pd.read_csv(DATA_PATH / "medals_total.csv")
        df = df.rename(columns={"country_code": "noc"})
        return df
    except:
        return pd.DataFrame()


@st.cache_data
def load_medals():
    """Load individual medals."""
    try:
        df = pd.read_csv(DATA_PATH / "medals.csv")
        df = df.rename(columns={"country_code": "noc", "medal_type": "medal"})
        df["medal"] = df["medal"].str.replace(" Medal", "", regex=False)
        return df
    except:
        return pd.DataFrame()


@st.cache_data
def load_nocs():
    """Load NOCs data."""
    try:
        return pd.read_csv(DATA_PATH / "nocs.csv")
    except:
        return pd.DataFrame()


ISO3_MAP = {
    "USA": "USA", "CHN": "CHN", "JPN": "JPN", "AUS": "AUS", "FRA": "FRA",
    "GBR": "GBR", "GER": "DEU", "ITA": "ITA", "CAN": "CAN", "BRA": "BRA",
    "NED": "NLD", "KOR": "KOR", "ESP": "ESP", "NZL": "NZL", "HUN": "HUN",
    "UKR": "UKR", "POL": "POL", "BEL": "BEL", "SWE": "SWE", "SUI": "CHE",
    "IRL": "IRL", "NOR": "NOR", "DEN": "DNK", "JAM": "JAM", "RSA": "ZAF",
    "KEN": "KEN", "ETH": "ETH", "CUB": "CUB", "MEX": "MEX", "ARG": "ARG",
    "COL": "COL", "CHI": "CHL", "CRO": "HRV", "SRB": "SRB", "ROU": "ROU",
    "CZE": "CZE", "AUT": "AUT", "GRE": "GRC", "POR": "PRT", "TUR": "TUR",
    "IND": "IND", "THA": "THA", "VIE": "VNM", "MAS": "MYS", "SGP": "SGP",
    "INA": "IDN", "PHI": "PHL", "TPE": "TWN", "HKG": "HKG", "KAZ": "KAZ",
    "UZB": "UZB", "IRN": "IRN", "EGY": "EGY", "MAR": "MAR", "ALG": "DZA",
    "TUN": "TUN", "NGR": "NGA", "GHA": "GHA", "CIV": "CIV", "CMR": "CMR",
    "SEN": "SEN", "UGA": "UGA", "ZIM": "ZWE", "ISR": "ISR", "GEO": "GEO",
    "AZE": "AZE", "ARM": "ARM", "SLO": "SVN", "SVK": "SVK", "BUL": "BGR",
    "FIN": "FIN", "LTU": "LTU", "LAT": "LVA", "EST": "EST",
}


def get_iso3(noc: str) -> str:
    """Convert NOC to ISO3 code."""
    return ISO3_MAP.get(noc, noc)


medals_total_df = load_medals_total()
medals_df = load_medals()
nocs_df = load_nocs()

with st.sidebar:
 
    
    all_countries = sorted(medals_total_df["noc"].dropna().unique().tolist()) if not medals_total_df.empty else []
    all_sports = sorted(medals_df["discipline"].dropna().unique().tolist()) if not medals_df.empty else []
    
    filters = render_global_filters(countries=all_countries, sports=all_sports)
    
apply_custom_style(theme=filters.get("theme", "light"))

filtered_medals = apply_filters(medals_df, filters)

if not filtered_medals.empty:
    filtered_totals = filtered_medals.groupby("noc").agg(
        Gold=("medal", lambda x: (x == "Gold").sum()),
        Silver=("medal", lambda x: (x == "Silver").sum()),
        Bronze=("medal", lambda x: (x == "Bronze").sum()),
    ).reset_index()
    filtered_totals["Total"] = filtered_totals["Gold"] + filtered_totals["Silver"] + filtered_totals["Bronze"]
    
    if not medals_total_df.empty:
        country_map = medals_total_df.set_index("noc")["country"].to_dict()
        filtered_totals["country"] = filtered_totals["noc"].map(country_map).fillna(filtered_totals["noc"])
    else:
        filtered_totals["country"] = filtered_totals["noc"]
    
    filtered_totals["Continent"] = filtered_totals["noc"].apply(get_continent)
    filtered_totals["iso3"] = filtered_totals["noc"].apply(get_iso3)
    filtered_totals = filtered_totals.sort_values(["Gold", "Silver", "Bronze"], ascending=False)
else:
    filtered_totals = pd.DataFrame()

st.title("Global Medal Analysis")
st.markdown("Explore medal distribution across countries and continents with geographical and hierarchical views.")
st.divider()

st.subheader("World Medal Map")

if not filtered_totals.empty:
    fig = px.choropleth(
        filtered_totals,
        locations="iso3",
        color="Total",
        hover_name="country",
        hover_data={
            "Gold": True,
            "Silver": True,
            "Bronze": True,
            "iso3": False,
        },
        color_continuous_scale="YlOrRd",
        projection="natural earth",
    )
    fig.update_layout(
        margin=dict(t=10, b=10, l=10, r=10),
        height=450,
        coloraxis_colorbar=dict(title="Total Medals"),
        geo=dict(
            showcoastlines=True,
            coastlinecolor="#666",
            showland=True,
            landcolor="#f0f0f0",
            showocean=True,
            oceancolor="#e6f3ff",
            showframe=False,
        ),
    )
    apply_plotly_theme(fig)
    st.plotly_chart(fig, width='stretch', key="world_map")
else:
    st.warning("No data available for selected filters.")

st.divider()

st.subheader("Medal Hierarchy by Continent")
st.markdown("*Hierarchy: Continent -> Country -> Sport -> Medal Count*")

col_sun, col_tree = st.columns(2)

if not filtered_medals.empty:
    hierarchy_df = filtered_medals.copy()
    hierarchy_df["Continent"] = hierarchy_df["noc"].apply(get_continent)
    
    if not medals_total_df.empty:
        country_map = medals_total_df.set_index("noc")["country"].to_dict()
        hierarchy_df["country"] = hierarchy_df["noc"].map(country_map).fillna(hierarchy_df["noc"])
    else:
        hierarchy_df["country"] = hierarchy_df["noc"]
    
    hierarchy_agg = hierarchy_df.groupby(["Continent", "country", "discipline"]).size().reset_index(name="Count")
    
    with col_sun:
        st.markdown("**Sunburst Chart**")
        fig_sun = px.sunburst(
            hierarchy_agg,
            path=["Continent", "country", "discipline"],
            values="Count",
            color="Continent",
            color_discrete_sequence=px.colors.qualitative.Set2,
        )
        fig_sun.update_layout(height=450, margin=dict(t=20, b=20, l=20, r=20))
        apply_plotly_theme(fig_sun)
        st.plotly_chart(fig_sun, width='stretch', key="sunburst")
    
    with col_tree:
        st.markdown("**Treemap Chart**")
        fig_tree = px.treemap(
            hierarchy_agg,
            path=["Continent", "country", "discipline"],
            values="Count",
            color="Count",
            color_continuous_scale="Blues",
        )
        fig_tree.update_layout(height=450, margin=dict(t=20, b=20, l=20, r=20))
        apply_plotly_theme(fig_tree)
        st.plotly_chart(fig_tree, width='stretch', key="treemap")
else:
    st.warning("No data available for selected filters.")

st.divider()

st.subheader("Continent vs Medals")

if not filtered_totals.empty:
    continent_medals = filtered_totals.groupby("Continent").agg({
        "Gold": "sum",
        "Silver": "sum",
        "Bronze": "sum",
        "Total": "sum"
    }).reset_index()
    continent_medals = continent_medals.sort_values("Total", ascending=False)
    
    continent_melt = continent_medals.melt(
        id_vars=["Continent"],
        value_vars=["Gold", "Silver", "Bronze"],
        var_name="Medal",
        value_name="Count"
    )
    
    fig = px.bar(
        continent_melt,
        x="Continent",
        y="Count",
        color="Medal",
        color_discrete_map={"Gold": "#FFD700", "Silver": "#C0C0C0", "Bronze": "#CD7F32"},
        barmode="group",
        text="Count",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(
        height=400,
        margin=dict(t=20, b=40, l=20, r=20),
        xaxis_title="",
        yaxis_title="Medal Count",
        legend=dict(title="Medal Type", orientation="h", yanchor="bottom", y=1.02),
    )
    apply_plotly_theme(fig)
    st.plotly_chart(fig, width='stretch', key="continent_bar")
else:
    st.warning("No data available for selected filters.")

st.divider()

st.subheader("Top 20 Countries by Medals")

if not filtered_totals.empty:
    top20 = filtered_totals.head(20).copy()
    
    top20_melt = top20.melt(
        id_vars=["country"],
        value_vars=["Gold", "Silver", "Bronze"],
        var_name="Medal",
        value_name="Count"
    )
    
    fig = px.bar(
        top20_melt,
        x="country",
        y="Count",
        color="Medal",
        color_discrete_map={"Gold": "#FFD700", "Silver": "#C0C0C0", "Bronze": "#CD7F32"},
        barmode="group",
        text="Count",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(
        height=450,
        margin=dict(t=20, b=100, l=20, r=20),
        xaxis_title="",
        yaxis_title="Medal Count",
        xaxis_tickangle=-45,
        legend=dict(title="Medal Type", orientation="h", yanchor="bottom", y=1.02),
    )
    apply_plotly_theme(fig)
    st.plotly_chart(fig, width='stretch', key="top20_bar")
else:
    st.warning("No data available for selected filters.")

st.divider()

st.subheader("Head-to-Head Country Comparison")

if not filtered_totals.empty:
    from utils.shared_filters import noc_with_flag
    
    available_countries = sorted(filtered_totals["noc"].unique().tolist())
    country_options = [noc_with_flag(c) for c in available_countries]
    
    col_sel1, col_sel2 = st.columns(2)
    
    with col_sel1:
        country1_sel = st.selectbox("Select Country 1", options=country_options, index=0, key="h2h_c1")
        country1_code = country1_sel.split()[-1].strip("()")
        
    with col_sel2:
        default_idx = 1 if len(country_options) > 1 else 0
        country2_sel = st.selectbox("Select Country 2", options=country_options, index=default_idx, key="h2h_c2")
        country2_code = country2_sel.split()[-1].strip("()")
        
    if country1_code and country2_code:
        c1_filtered = filtered_totals[filtered_totals["noc"] == country1_code]
        c2_filtered = filtered_totals[filtered_totals["noc"] == country2_code]
        
        if c1_filtered.empty:
            st.warning(f"**{country1_sel}** has no medals with the current filters. Try adjusting your sport or year selection.")
        elif c2_filtered.empty:
            st.warning(f"**{country2_sel}** has no medals with the current filters. Try adjusting your sport or year selection.")
        else:
            c1_data = c1_filtered.iloc[0]
            c2_data = c2_filtered.iloc[0]
            
            col_m1, col_m2, col_m3 = st.columns([1, 0.2, 1])
            
            with col_m1:
                st.markdown(f"### {country1_sel}")
                st.metric("Total Medals", int(c1_data["Total"]))
                st.metric("Gold", int(c1_data["Gold"]))
                st.metric("Silver", int(c1_data["Silver"]))
                st.metric("Bronze", int(c1_data["Bronze"]))
                
            with col_m2:
                st.markdown("<div style='text-align: center; padding-top: 100px;'><h1>VS</h1></div>", unsafe_allow_html=True)
                
            with col_m3:
                st.markdown(f"### {country2_sel}")
                st.metric("Total Medals", int(c2_data["Total"]), delta=int(c2_data["Total"] - c1_data["Total"]))
                st.metric("Gold", int(c2_data["Gold"]), delta=int(c2_data["Gold"] - c1_data["Gold"]))
                st.metric("Silver", int(c2_data["Silver"]), delta=int(c2_data["Silver"] - c1_data["Silver"]))
                st.metric("Bronze", int(c2_data["Bronze"]), delta=int(c2_data["Bronze"] - c1_data["Bronze"]))
                
            st.markdown("#### Medal Composition Comparison")
            
            comp_df = pd.DataFrame({
                "Medal": ["Gold", "Silver", "Bronze"],
                country1_code: [c1_data["Gold"], c1_data["Silver"], c1_data["Bronze"]],
                country2_code: [c2_data["Gold"], c2_data["Silver"], c2_data["Bronze"]]
            })
            
            fig_comp = go.Figure()
            fig_comp.add_trace(go.Bar(
                x=comp_df["Medal"],
                y=comp_df[country1_code],
                name=country1_sel,
                marker_color="#0033A0"
            ))
            fig_comp.add_trace(go.Bar(
                x=comp_df["Medal"],
                y=comp_df[country2_code],
                name=country2_sel,
                marker_color="#EE334E"
            ))
            
            fig_comp.update_layout(
                barmode="group",
                height=400,
                xaxis_title="",
                yaxis_title="Count",
                legend=dict(orientation="h", yanchor="bottom", y=1.02)
            )
            apply_plotly_theme(fig_comp)
            st.plotly_chart(fig_comp, width='stretch', key="h2h_chart")

st.divider()

if not filtered_totals.empty:
    csv_data = filtered_totals.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Data (CSV)",
        data=csv_data,
        file_name="global_analysis.csv",
        mime="text/csv",
    )

st.divider()
st.caption("LA28 Olympics Glory Dashboard | Global Analysis")
