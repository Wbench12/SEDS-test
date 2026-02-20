"""
LA28 Olympics Dashboard - Page 3: Athlete Performance (Human Story)

Analysis from athlete perspective.
Per official requirements:
- Athlete Profile Card with search
- Age Distribution (Box/Violin Plot)
- Gender Distribution by Continent/Country
- Top Athletes by Medals (Bar Chart)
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
    page_title="Athlete Performance | LA28 Dashboard",
    page_icon="",
    initial_sidebar_state="expanded",
)

DATA_PATH = Path(__file__).parent.parent / "data"


@st.cache_data
def load_athletes():
    """Load athletes data."""
    try:
        df = pd.read_csv(DATA_PATH / "athletes.csv")
        df = df.rename(columns={"country_code": "noc"})
        df["birth_date"] = pd.to_datetime(df["birth_date"], errors="coerce")
        df["age"] = ((pd.Timestamp("2024-07-26") - df["birth_date"]).dt.days / 365.25).astype(float)
        return df
    except Exception as e:
        st.error(f"Error loading athletes: {e}")
        return pd.DataFrame()


@st.cache_data
def load_medallists():
    """Load medallists data."""
    try:
        df = pd.read_csv(DATA_PATH / "medallists.csv")
        df = df.rename(columns={"country_code": "noc", "medal_type": "medal"})
        df["medal"] = df["medal"].str.replace(" Medal", "", regex=False)
        return df
    except:
        return pd.DataFrame()


@st.cache_data
def load_medals():
    """Load medals data."""
    try:
        df = pd.read_csv(DATA_PATH / "medals.csv")
        df = df.rename(columns={"country_code": "noc", "medal_type": "medal"})
        df["medal"] = df["medal"].str.replace(" Medal", "", regex=False)
        return df
    except:
        return pd.DataFrame()


@st.cache_data
def load_coaches():
    """Load coaches data."""
    try:
        return pd.read_csv(DATA_PATH / "coaches.csv")
    except:
        return pd.DataFrame()


athletes_df = load_athletes()
medallists_df = load_medallists()
medals_df = load_medals()
coaches_df = load_coaches()

with st.sidebar:

    
    all_countries = sorted(athletes_df["noc"].dropna().unique().tolist()) if not athletes_df.empty else []
    all_sports = sorted(athletes_df["disciplines"].dropna().astype(str).str.replace(r"[\[\]']", "", regex=True).unique().tolist()) if not athletes_df.empty else []
    
    filters = render_global_filters(countries=all_countries, sports=[])

apply_custom_style(theme=filters.get("theme", "light"))
    

filtered_athletes = athletes_df.copy()
if filters["countries"]:
    filtered_athletes = filtered_athletes[filtered_athletes["noc"].isin(filters["countries"])]
if filters["continents"]:
    filtered_athletes = filtered_athletes[filtered_athletes["noc"].apply(get_continent).isin(filters["continents"])]

filtered_medallists = apply_filters(medallists_df, filters)

st.title("Athlete Performance Analysis")
st.markdown("Explore individual athlete statistics, demographics, and achievements.")
st.divider()

st.subheader("Athlete Profile Card")

if not filtered_athletes.empty:
    athlete_names = sorted(filtered_athletes["name"].dropna().unique().tolist())
    
    selected_athlete = st.selectbox(
        "Search for an athlete by name:",
        options=[""] + athlete_names,
        format_func=lambda x: "Type to search..." if x == "" else x,
    )
    
    if selected_athlete:
        athlete_row = filtered_athletes[filtered_athletes["name"] == selected_athlete].iloc[0]
        
        st.markdown("---")
        
        col_img, col_info, col_medals = st.columns([1, 3, 1])
        
        with col_img:
            from utils.shared_filters import noc_with_flag
            st.markdown("""
                <div style='text-align: center; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                            border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);'>
                    <div style='font-size: 80px; margin-bottom: 10px;'></div>
                    <div style='color: white; font-weight: bold; font-size: 14px;'>ATHLETE</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col_info:
            st.markdown(f"### {selected_athlete}")
            
            from utils.shared_filters import noc_with_flag
            country = athlete_row.get("country", "N/A")
            noc = athlete_row.get("noc", "")
            flag_noc = noc_with_flag(noc) if noc else noc
            st.markdown(f"**Country/NOC:** {flag_noc} - {country}")
            
            gender = athlete_row.get("gender", "N/A")
            age = athlete_row.get("age", None)
            if age and age > 0:
                st.markdown(f"**Gender:** {gender} | **Age:** {int(age)} years")
            else:
                st.markdown(f"**Gender:** {gender}")
            
            col_h, col_w = st.columns(2)
            with col_h:
                height = athlete_row.get("height", 0)
                if height and height > 0:
                    st.markdown(f"**Height:** {height:.0f} cm")
                else:
                    st.markdown("**Height:** N/A")
            
            with col_w:
                weight = athlete_row.get("weight", 0)
                if weight and weight > 0:
                    st.markdown(f"**Weight:** {weight:.0f} kg")
                else:
                    st.markdown("**Weight:** N/A")
        
        with col_medals:
            athlete_medals = medallists_df[medallists_df["name"] == selected_athlete] if not medallists_df.empty else pd.DataFrame()
            
            if not athlete_medals.empty:
                gold = len(athlete_medals[athlete_medals["medal"] == "Gold"])
                silver = len(athlete_medals[athlete_medals["medal"] == "Silver"])
                bronze = len(athlete_medals[athlete_medals["medal"] == "Bronze"])
                total = gold + silver + bronze
                
                st.markdown("### Medals")
                st.metric("Total", total)
                if gold > 0:
                    st.markdown(f"**{gold}** Gold")
                if silver > 0:
                    st.markdown(f"**{silver}** Silver")
                if bronze > 0:
                    st.markdown(f"**{bronze}** Bronze")
            else:
                st.markdown("### Medals")
                st.info("No medals")
        
        st.markdown("---")
        st.markdown("#### Sports & Disciplines")
        
        col_sport1, col_sport2 = st.columns(2)
        with col_sport1:
            disciplines = athlete_row.get("disciplines", "N/A")
            st.markdown(f"**Discipline(s):** {disciplines}")
        
        with col_sport2:
            events = athlete_row.get("events", "N/A")
            st.markdown(f"**Event(s):** {events}")
        
        st.markdown("---")
        st.markdown("#### Coach Information")
        
        if not coaches_df.empty:
            athlete_noc = athlete_row.get("noc", "")
            athlete_disciplines_str = str(athlete_row.get("disciplines", ""))
            
            athlete_coaches = coaches_df[coaches_df["country_code"] == athlete_noc]
            
            if not athlete_coaches.empty and "disciplines" in athlete_coaches.columns:
                matching_coaches = athlete_coaches[
                    athlete_coaches["disciplines"].astype(str).str.contains(
                        athlete_disciplines_str.replace("[", "").replace("]", "").replace("'", ""),
                        case=False, na=False, regex=False
                    )
                ]
                
                if matching_coaches.empty:
                    matching_coaches = athlete_coaches.head(3)
            else:
                matching_coaches = athlete_coaches.head(3)
            
            if not matching_coaches.empty:
                for idx, coach in matching_coaches.iterrows():
                    coach_name = coach.get("name", "Unknown")
                    coach_role = coach.get("function", "Coach")
                    coach_discipline = coach.get("disciplines", "")
                    st.markdown(f"- **{coach_name}** ({coach_role})")
                    if coach_discipline:
                        st.caption(f"Discipline: {coach_discipline}")
            else:
                st.info(f"No coach information available for {athlete_noc}")
        else:
            st.info("Coach data not available")
        
        if not athlete_medals.empty:
            st.markdown("---")
            st.markdown("#### Medal Details")
            
            medal_display = athlete_medals[["medal_date", "medal", "discipline", "event"]].copy()
            medal_display.columns = ["Date", "Medal", "Discipline", "Event"]
            medal_display = medal_display.sort_values("Date", ascending=False)
            
            st.dataframe(medal_display, width='stretch', hide_index=True)
        
        st.markdown("---")
else:
    st.warning("No athletes data available.")

st.divider()

st.subheader("Athlete Age Distribution")

if not filtered_athletes.empty and "age" in filtered_athletes.columns:
    plot_athletes = filtered_athletes.copy()
    plot_athletes["Continent"] = plot_athletes["noc"].apply(get_continent)
    plot_athletes = plot_athletes.dropna(subset=["age"])
    plot_athletes = plot_athletes[plot_athletes["age"] > 0]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**By Gender**")
        if "gender" in plot_athletes.columns:
            fig = px.box(
                plot_athletes,
                x="gender",
                y="age",
                color="gender",
                color_discrete_map={"Male": "#3498db", "Female": "#e74c3c"},
            )
            fig.update_layout(height=400, showlegend=False, xaxis_title="", yaxis_title="Age")
            apply_plotly_theme(fig)
            st.plotly_chart(fig, width='stretch', key="age_gender_box")
    
    with col2:
        st.markdown("**By Continent**")
        fig = px.violin(
            plot_athletes,
            x="Continent",
            y="age",
            color="Continent",
            box=True,
        )
        fig.update_layout(height=400, showlegend=False, xaxis_title="", yaxis_title="Age")
        apply_plotly_theme(fig)
        st.plotly_chart(fig, width='stretch', key="age_continent_violin")
    
    st.markdown("---")
    st.markdown("**By Discipline**")
    
    athletes_for_discipline = plot_athletes.copy()
    
    age_plot_type = st.radio(
        "Select Plot Type:",
        ["Box Plot", "Violin Plot"],
        horizontal=True,
        key="age_discipline_plot_type"
    )
    
    import numpy as np
    athletes_for_discipline["disciplines"] = athletes_for_discipline["disciplines"].astype(str).str.split(", ")
    athletes_for_discipline = athletes_for_discipline.explode("disciplines")
    
    athletes_for_discipline["disciplines"] = athletes_for_discipline["disciplines"].str.replace(r"[\[\]']", "", regex=True)
    athletes_for_discipline = athletes_for_discipline[athletes_for_discipline["disciplines"].notna()]
    athletes_for_discipline = athletes_for_discipline[athletes_for_discipline["disciplines"] != ""]
    
    if not athletes_for_discipline.empty:
        unique_disciplines = athletes_for_discipline["disciplines"].unique()
        n_groups = (len(unique_disciplines) // 10) + 1
        
        groups = np.array_split(unique_disciplines, n_groups)
        
        st.info(f"Showing age distribution across {len(unique_disciplines)} disciplines, split into {n_groups} groups for clarity")
        
        for i, group in enumerate(groups, 1):
            df_group = athletes_for_discipline[athletes_for_discipline["disciplines"].isin(group)]
            
            if not df_group.empty:
                if age_plot_type == "Box Plot":
                    fig = px.box(
                        df_group,
                        x="disciplines",
                        y="age",
                        color="disciplines",
                        title=f"Age Distribution by Discipline (Part {i}/{n_groups})"
                    )
                else:
                    fig = px.violin(
                        df_group,
                        x="disciplines",
                        y="age",
                        color="disciplines",
                        box=True,
                        title=f"Age Distribution by Discipline (Part {i}/{n_groups})"
                    )
                
                fig.update_layout(
                    height=500,
                    showlegend=False,
                    xaxis_title="",
                    yaxis_title="Age",
                    xaxis_tickangle=-45
                )
                apply_plotly_theme(fig)
                st.plotly_chart(fig, width='stretch', key=f"age_discipline_{i}")
    else:
        st.warning("No discipline data available for age analysis")
    
else:
    st.warning("Age data not available.")



st.divider()


st.subheader("Gender Distribution")

if not filtered_athletes.empty and "gender" in filtered_athletes.columns:
    gender_df = filtered_athletes.copy()
    gender_df["Continent"] = gender_df["noc"].apply(get_continent)
    
    view_option = st.radio(
        "View by:",
        options=["World", "Continent", "Country"],
        horizontal=True,
    )
    
    if view_option == "World":
        gender_counts = gender_df["gender"].value_counts().reset_index()
        gender_counts.columns = ["Gender", "Count"]
        
        fig = px.pie(
            gender_counts,
            values="Count",
            names="Gender",
            color="Gender",
            color_discrete_map={"Male": "#3498db", "Female": "#e74c3c"},
            hole=0.4,
        )
        fig.update_traces(textposition="inside", textinfo="percent+label+value")
        fig.update_layout(height=400)
        apply_plotly_theme(fig)
        st.plotly_chart(fig, width='stretch', key="gender_world")
    
    elif view_option == "Continent":
        continent_gender = gender_df.groupby(["Continent", "gender"]).size().reset_index(name="Count")
        
        fig = px.bar(
            continent_gender,
            x="Continent",
            y="Count",
            color="gender",
            color_discrete_map={"Male": "#3498db", "Female": "#e74c3c"},
            barmode="group",
            text="Count",
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(height=400, xaxis_title="", legend_title="Gender")
        apply_plotly_theme(fig)
        st.plotly_chart(fig, width='stretch', key="gender_continent")
    
    else:  
       
        top_countries = gender_df["noc"].value_counts().head(20).index.tolist()
        country_gender = gender_df[gender_df["noc"].isin(top_countries)].groupby(["noc", "gender"]).size().reset_index(name="Count")
        
        fig = px.bar(
            country_gender,
            x="noc",
            y="Count",
            color="gender",
            color_discrete_map={"Male": "#3498db", "Female": "#e74c3c"},
            barmode="stack",
            text="Count",
        )
        fig.update_layout(height=400, xaxis_title="Country", xaxis_tickangle=-45, legend_title="Gender")
        apply_plotly_theme(fig)
        st.plotly_chart(fig, width='stretch', key="gender_country")
else:
    st.warning("Gender data not available.")

st.divider()


st.subheader("Performance Trends by Demographics")
st.markdown("*Analyze how age and gender correlate with medal success*")

if not filtered_medallists.empty:
    medallists_with_age = filtered_medallists.merge(
        filtered_athletes[["name", "age", "gender", "noc"]],
        on=["name", "noc"],
        how="left"
    )
    medallists_with_age = medallists_with_age.dropna(subset=["age"])
    medallists_with_age = medallists_with_age[medallists_with_age["age"] > 0]
    
    if not medallists_with_age.empty:
        col_demo1, col_demo2 = st.columns(2)
        
        with col_demo1:
            st.markdown("####  Average Age of Medallists by Sport")
            avg_age_sport = medallists_with_age.groupby("discipline")["age"].mean().reset_index()
            avg_age_sport = avg_age_sport.sort_values("age", ascending=False).head(15)
            avg_age_sport.columns = ["Sport", "Average Age"]
            
            fig = px.bar(
                avg_age_sport,
                x="Average Age",
                y="Sport",
                orientation="h",
                title="Top 15 Sports by Medallist Age",
                color="Average Age",
                color_continuous_scale="Viridis"
            )
            fig.update_layout(height=400, showlegend=False)
            apply_plotly_theme(fig)
            st.plotly_chart(fig, width='stretch', key="age_by_sport")
        
        with col_demo2:
            st.markdown("####  Medal Distribution by Age Bracket")
            medallists_with_age["age_bracket"] = pd.cut(
                medallists_with_age["age"],
                bins=[0, 20, 25, 30, 35, 100],
                labels=["Under 20", "20-24", "25-29", "30-34", "35+"]
            )
            
            age_bracket_counts = medallists_with_age["age_bracket"].value_counts().reset_index()
            age_bracket_counts.columns = ["Age Bracket", "Medal Count"]
            
            fig = px.bar(
                age_bracket_counts,
                x="Age Bracket",
                y="Medal Count",
                title="Medals by Age Group",
                color="Medal Count",
                color_continuous_scale="Blues"
            )
            fig.update_layout(height=400, showlegend=False)
            apply_plotly_theme(fig)
            st.plotly_chart(fig, width='stretch', key="age_brackets")
        



st.subheader("Top Athletes by Medals")

if not filtered_medallists.empty:
    athlete_medals = filtered_medallists.groupby(["name", "noc"]).agg(
        Total=("medal", "count"),
        Gold=("medal", lambda x: (x == "Gold").sum()),
        Silver=("medal", lambda x: (x == "Silver").sum()),
        Bronze=("medal", lambda x: (x == "Bronze").sum()),
    ).reset_index()
    
    athlete_medals = athlete_medals.sort_values(["Gold", "Total"], ascending=False).head(10)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        y=athlete_medals["name"],
        x=athlete_medals["Bronze"],
        name="Bronze",
        orientation="h",
        marker_color="#CD7F32",
        text=athlete_medals["Bronze"],
        textposition="inside",
    ))
    fig.add_trace(go.Bar(
        y=athlete_medals["name"],
        x=athlete_medals["Silver"],
        name="Silver",
        orientation="h",
        marker_color="#C0C0C0",
        text=athlete_medals["Silver"],
        textposition="inside",
    ))
    fig.add_trace(go.Bar(
        y=athlete_medals["name"],
        x=athlete_medals["Gold"],
        name="Gold",
        orientation="h",
        marker_color="#FFD700",
        text=athlete_medals["Gold"],
        textposition="inside",
    ))
    
    fig.update_layout(
        barmode="stack",
        height=450,
        xaxis_title="Total Medals",
        yaxis_title="",
        yaxis=dict(categoryorder="total ascending"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
    )
    apply_plotly_theme(fig)
    st.plotly_chart(fig, width='stretch', key="top_athletes_bar")
    
    st.markdown("**Medal Details**")
    display_df = athlete_medals[["name", "noc", "Gold", "Silver", "Bronze", "Total"]]
    display_df.columns = ["Athlete", "Country", "Gold", "Silver", "Bronze", "Total"]
    st.dataframe(display_df, width='stretch', hide_index=True)
else:
    st.warning("No medallist data available.")

st.divider()

if not filtered_athletes.empty:
    csv_data = filtered_athletes[["name", "noc", "gender", "age", "disciplines", "events"]].to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Athletes (CSV)",
        data=csv_data,
        file_name="athletes.csv",
        mime="text/csv",
    )

st.divider()
st.caption("LA28 Olympics Glory Dashboard | Athlete Performance")
