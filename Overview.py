"""
LA28 Olympics Dashboard - Page 1: Overview (Command Center)

Provides high-level summary with KPIs and key visualizations.
Per official requirements:
- Title with description
- 5 KPI Metrics (Athletes, Countries, Sports, Medals, Events)
- Global Medal Distribution (Pie/Donut)
- Top 10 Medal Standings (Horizontal Bar)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).parent)) 

from utils.shared_filters import render_global_filters, apply_filters, get_continent
from utils.style import apply_custom_style, apply_plotly_theme

start_time = time.time()

st.set_page_config(  
    layout="wide",
    page_title="LA28 Olympics Dashboard",
    page_icon=None,
    initial_sidebar_state="auto",
    menu_items={
        "About": "LA28 Olympics Dashboard - Paris 2024 Data Explorer"
    }
)

DATA_PATH = Path(__file__).parent / "data"


@st.cache_data
def load_athletes():
    """Load athletes data."""
    try:
        df = pd.read_csv(DATA_PATH / "athletes.csv")
        df = df.rename(columns={"country_code": "noc"})
        return df
    except:
        return pd.DataFrame()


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
def load_events():
    """Load events data."""
    try:
        return pd.read_csv(DATA_PATH / "events.csv")
    except:
        return pd.DataFrame()


@st.cache_data
def load_nocs():
    """Load NOCs data."""
    try:
        return pd.read_csv(DATA_PATH / "nocs.csv")
    except:
        return pd.DataFrame()


@st.cache_data
def load_olympics_dataset():
    """Load historical Olympics dataset (1896-2024)."""
    try:
        df = pd.read_csv(DATA_PATH / "olympics_dataset.csv")
        df = df.rename(columns={"NOC": "noc"})
        df["Medal"] = df["Medal"].replace("No medal", None)
        return df
    except:
        return pd.DataFrame()


athletes_df = load_athletes()
medals_total_df = load_medals_total()
medals_df = load_medals()
events_df = load_events()
nocs_df = load_nocs()
olympics_dataset_df = load_olympics_dataset()

with st.sidebar:

    
    all_countries = sorted(medals_total_df["noc"].dropna().unique().tolist()) if not medals_total_df.empty else []
    all_sports = sorted(medals_df["discipline"].dropna().unique().tolist()) if not medals_df.empty else []
    all_athletes = sorted(athletes_df["name"].dropna().unique().tolist()) if not athletes_df.empty else []
    
    filters = render_global_filters(
        countries=all_countries,
        sports=all_sports,
        athletes=all_athletes,
    )
    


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
    
    filtered_totals = filtered_totals.sort_values(["Gold", "Silver", "Bronze"], ascending=False)
else:
    filtered_totals = pd.DataFrame()

filtered_athletes = athletes_df.copy()
if filters["countries"]:
    filtered_athletes = filtered_athletes[filtered_athletes["noc"].isin(filters["countries"])]
if filters["continents"]:
    filtered_athletes = filtered_athletes[filtered_athletes["noc"].apply(get_continent).isin(filters["continents"])]

st.title("LA28 Olympics Glory Dashboard")
st.markdown("""
**Welcome to the Paris 2024 Olympic Games Data Explorer!**  
This dashboard provides comprehensive insights into the recently concluded Paris 2024 Olympics.
Explore athlete performance, medal standings, and discover the stories behind the games.
Use the filters in the sidebar to customize your view.
""")

active_filters = []
if filters["countries"]:
    active_filters.append(f"Countries: {len(filters['countries'])}")
if filters["sports"]:
    active_filters.append(f"Sports: {len(filters['sports'])}")
if filters["continents"]:
    active_filters.append(f"Continents: {', '.join(filters['continents'])}")
if len(filters["medal_types"]) < 3:
    active_filters.append(f"Medals: {', '.join(filters['medal_types'])}")

if active_filters:
    st.info(f"Active filters: {' | '.join(active_filters)}")

st.divider()

st.subheader("Key Performance Indicators")

total_athletes = len(filtered_athletes) if not filtered_athletes.empty else 0
total_countries = filtered_totals["noc"].nunique() if not filtered_totals.empty else 0
total_sports = events_df["sport"].nunique() if not events_df.empty else 0
total_medals = int(filtered_totals["Total"].sum()) if not filtered_totals.empty else 0
total_events = len(events_df) if not events_df.empty else 0

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="Total Athletes",
        value=f"{total_athletes:,}",
        help="From athletes.csv"
    )

with col2:
    st.metric(
        label="Total Countries",
        value=total_countries,
        help="Countries with medals (changes with filters)"
    )

with col3:
    st.metric(
        label="Total Sports",
        value=total_sports,
        help="From events.csv"
    )

with col4:
    st.metric(
        label="Medals Awarded",
        value=f"{total_medals:,}",
        help="From medals_total.csv"
    )

with col5:
    st.metric(
        label="Number of Events",
        value=total_events,
        help="From events.csv"
    )

st.divider()

st.subheader("Medal Efficiency Analysis")
st.markdown("*Medals per Athlete Ratio - Shows how efficiently countries convert athletes into medals*")

if not filtered_totals.empty and not filtered_athletes.empty:
   
    athlete_counts = filtered_athletes.groupby("noc").size().reset_index(name="athlete_count")
    
   
    efficiency_df = filtered_totals.merge(athlete_counts, on="noc", how="left")
    efficiency_df["athlete_count"] = efficiency_df["athlete_count"].fillna(1)  
    efficiency_df["efficiency"] = (efficiency_df["Total"] / efficiency_df["athlete_count"]).round(3)
    
   
    avg_efficiency = efficiency_df["efficiency"].mean()
    
   
    col_eff1, col_eff2, col_eff3 = st.columns(3)
    
    with col_eff1:
        top_efficient = efficiency_df.nlargest(1, "efficiency").iloc[0]
        st.metric(
            label="Most Efficient Country",
            value=f"{top_efficient['country']}",
            delta=f"{top_efficient['efficiency']:.2f} medals/athlete",
            help=f"{top_efficient['country']} won {int(top_efficient['Total'])} medals with {int(top_efficient['athlete_count'])} athletes"
        )
    
    with col_eff2:
        st.metric(
            label="Average Efficiency",
            value=f"{avg_efficiency:.2f}",
            help="Average medals per athlete across all countries"
        )
    
    with col_eff3:
       
        above_avg = len(efficiency_df[efficiency_df["efficiency"] > avg_efficiency])
        st.metric(
            label="Above Average",
            value=f"{above_avg} countries",
            help="Countries with efficiency above the average"
        )

    st.markdown("#### Top 10 Most Efficient Countries")
    top_efficiency = efficiency_df.nlargest(10, "efficiency")[["country", "Total", "athlete_count", "efficiency"]]
    top_efficiency.columns = ["Country", "Total Medals", "Athletes", "Efficiency (Medals/Athlete)"]
    

    top_efficiency.insert(0, "Rank", range(1, len(top_efficiency) + 1))
    
    st.dataframe(
        top_efficiency,
        width='stretch',
        hide_index=True,
    )
else:
    st.info("Apply filters to see medal efficiency analysis")

st.divider()


col_left, col_right = st.columns(2) 

with col_left:
    st.subheader("Global Medal Distribution")
    
    if not filtered_totals.empty:
        gold_total = int(filtered_totals["Gold"].sum())
        silver_total = int(filtered_totals["Silver"].sum())
        bronze_total = int(filtered_totals["Bronze"].sum())
        
        medal_data = pd.DataFrame({
            "Medal": ["Gold", "Silver", "Bronze"],
            "Count": [gold_total, silver_total, bronze_total]
        })
        
        fig = px.pie(
            medal_data,
            values="Count",
            names="Medal",
            hole=0.4,
            color="Medal",
            color_discrete_map={
                "Gold": "#FFD700",
                "Silver": "#C0C0C0",
                "Bronze": "#CD7F32"
            },
        )
        fig.update_traces(
            textposition="inside",
            textinfo="percent+label+value",
            hovertemplate="<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>"
        )
        fig.update_layout(
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.2),
            height=400,
            margin=dict(t=20, b=60, l=20, r=20),
        )
        apply_plotly_theme(fig)
        st.plotly_chart(fig, width='stretch', key="medal_donut")
    else:
        st.warning("No medal data available for selected filters.")

with col_right:
    st.subheader("Top 10 Medal Standings")
    
    if not filtered_totals.empty:
        top10 = filtered_totals.head(10).copy()
        top10 = top10.sort_values("Total", ascending=True)  
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            y=top10["country"],
            x=top10["Bronze"],
            name="Bronze",
            orientation="h",
            marker_color="#CD7F32",
            text=top10["Bronze"],
            textposition="inside",
        ))
        fig.add_trace(go.Bar(
            y=top10["country"],
            x=top10["Silver"],
            name="Silver",
            orientation="h",
            marker_color="#C0C0C0",
            text=top10["Silver"],
            textposition="inside",
        ))
        fig.add_trace(go.Bar(
            y=top10["country"],
            x=top10["Gold"],
            name="Gold",
            orientation="h",
            marker_color="#FFD700",
            text=top10["Gold"],
            textposition="inside",
        ))
        
        fig.update_layout(
            barmode="stack",
            height=400,
            margin=dict(t=20, b=20, l=20, r=20),
            yaxis_title="",
            legend=dict(orientation="h", yanchor="bottom", y=-0.2),
            hovermode="y unified",
        )
        apply_plotly_theme(fig)
        st.plotly_chart(fig, width='stretch', key="top10_bar")
    else:
        st.warning("No data available for selected filters.")

st.divider()

st.subheader("Medal Race: Cumulative Medals Over Time")
st.markdown("*Track how countries accumulated medals throughout the Paris 2024 Olympics*")

if not filtered_medals.empty and "medal_date" in filtered_medals.columns:
    medals_with_dates = filtered_medals.copy()
    medals_with_dates["medal_date"] = pd.to_datetime(medals_with_dates["medal_date"], errors="coerce")
    medals_with_dates = medals_with_dates.dropna(subset=["medal_date"])
    
    if not medals_with_dates.empty:
        top_countries_noc = filtered_totals.head(10)["noc"].tolist()
        
        top_medals = medals_with_dates[medals_with_dates["noc"].isin(top_countries_noc)]
        
        daily_medals = top_medals.groupby([pd.Grouper(key="medal_date", freq="D"), "noc"]).size().reset_index(name="daily_count")
        
        daily_medals = daily_medals.sort_values("medal_date")
        daily_medals["cumulative"] = daily_medals.groupby("noc")["daily_count"].cumsum()
        
        if not medals_total_df.empty:
            country_map = medals_total_df.set_index("noc")["country"].to_dict()
            daily_medals["country"] = daily_medals["noc"].map(country_map).fillna(daily_medals["noc"])
        else:
            daily_medals["country"] = daily_medals["noc"]
        
        fig = px.line(
            daily_medals,
            x="medal_date",
            y="cumulative",
            color="country",
            markers=True,
            title="Cumulative Medal Count Throughout the Olympics",
            labels={"cumulative": "Total Medals", "medal_date": "Date", "country": "Country"},
        )
        
        fig.update_layout(
            height=500,
            hovermode="x unified",
            legend=dict(
                orientation="v",
                yanchor="top",
                y=1,
                xanchor="left",
                x=1.02
            ),
            margin=dict(t=50, b=50, l=50, r=150),
        )
        
        fig.update_traces(
            hovertemplate="<b>%{fullData.name}</b><br>Date: %{x|%b %d}<br>Total Medals: %{y}<extra></extra>"
        )
        
        apply_plotly_theme(fig)
        st.plotly_chart(fig, width='stretch', key="time_series")
        
        min_date = daily_medals["medal_date"].min().strftime("%B %d, %Y")
        max_date = daily_medals["medal_date"].max().strftime("%B %d, %Y")
        st.caption(f"Medals tracked from {min_date} to {max_date}")
    else:
        st.warning("No dated medal data available for time series analysis.")
else:
    st.info("Medal date information not available for time series analysis.")

st.divider()

st.subheader("Complete Medal Table")

if not filtered_totals.empty:
    display_df = filtered_totals[["country", "Gold", "Silver", "Bronze", "Total"]]
    display_df.columns = ["Country", "Gold", "Silver", "Bronze", "Total"]
    
    st.dataframe(
        display_df,
        width='stretch',
        hide_index=True,
    )       
else:
    st.warning("No medal data available for selected filters.")

st.divider()


st.subheader("Historical Olympic Performance")
st.markdown("*Explore how countries have performed across all Olympic Games from 1896 to 2024*")

if not olympics_dataset_df.empty:
    historical_countries = sorted(olympics_dataset_df["noc"].dropna().unique().tolist())
    
    default_country = "USA" if "USA" in historical_countries else historical_countries[0]
    
    selected_country = st.selectbox(
        "Select Country to View Historical Performance",
        options=historical_countries,
        index=historical_countries.index(default_country) if default_country in historical_countries else 0,
        key="historical_country_selector"
    )
    
    country_data = olympics_dataset_df[olympics_dataset_df["noc"] == selected_country].copy()
    
    if not country_data.empty:
        country_name = selected_country
        if not medals_total_df.empty:
            country_map = medals_total_df.set_index("noc")["country"].to_dict()
            country_name = country_map.get(selected_country, selected_country)
        
        medals_won = country_data[country_data["Medal"].notna()].copy()
        
        if not medals_won.empty:
            yearly_medals = medals_won.groupby(["Year", "Medal"]).size().reset_index(name="Count")
            
            yearly_pivot = yearly_medals.pivot(index="Year", columns="Medal", values="Count").fillna(0).reset_index()
            
            for medal_type in ["Gold", "Silver", "Bronze"]:
                if medal_type not in yearly_pivot.columns:
                    yearly_pivot[medal_type] = 0
            
            yearly_pivot["Total"] = yearly_pivot["Gold"] + yearly_pivot["Silver"] + yearly_pivot["Bronze"]
            
            col_m1, col_m2, col_m3, col_m4 = st.columns(4)
            
            with col_m1:
                total_medals = int(yearly_pivot["Total"].sum())
                st.metric(
                    label="Total Historical Medals",
                    value=f"{total_medals:,}",
                    help=f"Total medals won by {country_name} across all Olympics"
                )
            
            with col_m2:
                total_golds = int(yearly_pivot["Gold"].sum())
                st.metric(
                    label="Total Gold Medals",
                    value=f"{total_golds:,}",
                    help=f"Total gold medals won by {country_name}"
                )
            
            with col_m3:
                best_year = yearly_pivot.loc[yearly_pivot["Total"].idxmax()]
                st.metric(
                    label="Best Olympic Year",
                    value=f"{int(best_year['Year'])}",
                    delta=f"{int(best_year['Total'])} medals",
                    help=f"Year with the most medals won"
                )
            
            with col_m4:
                olympics_participated = len(yearly_pivot)
                st.metric(
                    label="Olympics Participated",
                    value=olympics_participated,
                    help=f"Number of Olympic Games where {country_name} won medals"
                )
            
            st.markdown("---")
            
            col_trend, col_decade = st.columns(2)
            
            with col_trend:
                st.markdown("#### Medal Trends Over Time")
                
                yearly_melted = yearly_pivot.melt(
                    id_vars=["Year"],
                    value_vars=["Gold", "Silver", "Bronze"],
                    var_name="Medal Type",
                    value_name="Count"
                )
                
                fig_trend = px.line(
                    yearly_melted,
                    x="Year",
                    y="Count",
                    color="Medal Type",
                    markers=True,
                    color_discrete_map={
                        "Gold": "#FFD700",
                        "Silver": "#C0C0C0",
                        "Bronze": "#CD7F32"
                    },
                )
                
                fig_trend.update_layout(
                    height=400,
                    hovermode="x unified",
                    xaxis_title="Olympic Year",
                    yaxis_title="Medal Count",
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=-0.3,
                        xanchor="center",
                        x=0.5
                    ),
                    margin=dict(t=20, b=80, l=40, r=20),
                )
                
                fig_trend.update_traces(
                    hovertemplate="<b>%{fullData.name}</b><br>Year: %{x}<br>Medals: %{y}<extra></extra>"
                )
                
                apply_plotly_theme(fig_trend)
                st.plotly_chart(fig_trend, width='stretch', key="historical_trend")
            
            with col_decade:
                st.markdown("#### Medals by Decade")
                
                yearly_pivot["Decade"] = (yearly_pivot["Year"] // 10 * 10).astype(str) + "s"
                decade_medals = yearly_pivot.groupby("Decade").agg({
                    "Gold": "sum",
                    "Silver": "sum",
                    "Bronze": "sum"
                }).reset_index()
                
                decade_medals["sort_key"] = decade_medals["Decade"].str.replace("s", "").astype(int)
                decade_medals = decade_medals.sort_values("sort_key")
                
                fig_decade = go.Figure()
                
                fig_decade.add_trace(go.Bar(
                    x=decade_medals["Decade"],
                    y=decade_medals["Gold"],
                    name="Gold",
                    marker_color="#FFD700",
                    text=decade_medals["Gold"],
                    textposition="inside",
                ))
                
                fig_decade.add_trace(go.Bar(
                    x=decade_medals["Decade"],
                    y=decade_medals["Silver"],
                    name="Silver",
                    marker_color="#C0C0C0",
                    text=decade_medals["Silver"],
                    textposition="inside",
                ))
                
                fig_decade.add_trace(go.Bar(
                    x=decade_medals["Decade"],
                    y=decade_medals["Bronze"],
                    name="Bronze",
                    marker_color="#CD7F32",
                    text=decade_medals["Bronze"],
                    textposition="inside",
                ))
                
                fig_decade.update_layout(
                    barmode="stack",
                    height=400,
                    xaxis_title="Decade",
                    yaxis_title="Total Medals",
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=-0.3,
                        xanchor="center",
                        x=0.5
                    ),
                    margin=dict(t=20, b=80, l=40, r=20),
                    hovermode="x unified",
                )
                
                apply_plotly_theme(fig_decade)
                st.plotly_chart(fig_decade, width='stretch', key="historical_decade")
            
            st.caption(f"Data shows {country_name}'s performance across {olympics_participated} Olympic Games where medals were won")
        
        else:
            st.info(f"{country_name} has not won any medals based on historical data.")
    else:
        st.warning(f"No historical data available for {selected_country}.")
else:
    st.error("Historical Olympics dataset not available.")

st.divider()
st.subheader("Export Data")

col_exp1, col_exp2, col_exp3 = st.columns([1, 1, 2])

with col_exp1:
    if not filtered_totals.empty:
        csv_data = filtered_totals.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Medal Table (CSV)",
            data=csv_data,
            file_name="medal_standings.csv",
            mime="text/csv",
            width='stretch',
        )

with col_exp2:
    if not filtered_medals.empty:
        csv_medals = filtered_medals.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="All Medals (CSV)",
            data=csv_medals,
            file_name="all_medals.csv",
            mime="text/csv",
            width='stretch',
        )

st.divider()

end_time = time.time()
load_time = end_time - start_time

col_f1, col_f2 = st.columns([3, 1])
with col_f1:
    st.caption("LA28 Olympics Glory Dashboard | Paris 2024 Data | Built for LA28 Volunteer Selection Challenge")
with col_f2:
    st.caption(f"Page loaded in {load_time:.2f}s")
