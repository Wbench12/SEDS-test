# 🏅 LA28 Olympics Glory Dashboard

A comprehensive, multi-page **Streamlit** dashboard exploring the **Paris 2024 Olympic Games** data. Features interactive Plotly visualizations, 9 switchable UI themes with custom fonts, global sidebar filters, historical analysis (1896–2024), and CSV data exports.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Table of Contents

- [Features](#-features)
- [Pages Overview](#-pages-overview)
- [Themes](#-themes)
- [Data Sources](#-data-sources)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Deployment](#-deployment)
- [Tech Stack](#-tech-stack)

---

## ✨ Features

- **4 Interactive Dashboard Pages** — Overview, Global Analysis, Athlete Performance, Sports & Events
- **15+ Plotly Chart Types** — Choropleth maps, sunbursts, treemaps, Gantt timelines, scatter mapbox, donut charts, violin/box plots, stacked/grouped bars, line charts, and more
- **9 Switchable Themes** — Light, Dark, Spotify, Airbnb, Apple, Notion, Anthropic, Maxa, OpenAI — each with custom fonts and full CSS + Plotly theming
- **Global Sidebar Filters** — Filter by continent, country (with flag emojis 🇺🇸🇫🇷🇯🇵), sport (with emoji icons 🏊🏀⚽), and medal type
- **Historical Analysis** — Explore Olympic performance trends from 1896 to 2024
- **Head-to-Head Comparison** — Compare any two countries side-by-side
- **Athlete Profile Cards** — Detailed athlete bios with medal summaries, demographics, and coach info
- **Venue Mapping** — Interactive OpenStreetMap with Olympic venue locations
- **CSV Data Export** — Download buttons on every page
- **Cached Data Loading** — All data loading uses `@st.cache_data` for performance

---

## 📄 Pages Overview

### Page 1: Overview (Command Center)

The landing page providing a high-level summary of the Paris 2024 Olympics.

| Section                   | Visualization                 | Description                                            |
| ------------------------- | ----------------------------- | ------------------------------------------------------ |
| KPI Metrics               | `st.metric` × 5               | Athletes, Countries, Sports, Medals Awarded, Events    |
| Medal Efficiency          | `st.metric` + Table           | Medals-per-athlete ratio analysis                      |
| Global Medal Distribution | `px.pie` (donut)              | Gold/Silver/Bronze breakdown                           |
| Top 10 Medal Standings    | `go.Bar` (stacked horizontal) | Country medal comparison                               |
| Cumulative Medal Race     | `px.line` (with markers)      | Running medal totals over competition days             |
| Complete Medal Table      | `st.dataframe`                | Full sortable standings                                |
| Historical Performance    | `px.line` + `go.Bar`          | Country medal trends from 1896–2024 + medals by decade |

### Page 2: Global Analysis (World View)

Geographical and hierarchical medal analysis.

| Section                 | Visualization                | Description                                    |
| ----------------------- | ---------------------------- | ---------------------------------------------- |
| World Medal Map         | `px.choropleth`              | Natural Earth projection, YlOrRd color scale   |
| Medal Hierarchy         | `px.sunburst` + `px.treemap` | Continent → Country → Discipline hierarchy     |
| Continent vs Medals     | `px.bar` (grouped)           | Medal breakdown by continent                   |
| Top 20 Countries        | `px.bar` (grouped)           | Country medal standings                        |
| Head-to-Head Comparison | `go.Bar` + `st.metric`       | Two-country side-by-side with delta indicators |

### Page 3: Athlete Performance (Human Story)

Athlete-centric analysis covering demographics and achievements.

| Section              | Visualization           | Description                                      |
| -------------------- | ----------------------- | ------------------------------------------------ |
| Athlete Profile Card | Custom layout           | Searchable profiles with bio, medals, coach info |
| Age Distribution     | `px.box` + `px.violin`  | By gender, continent, and discipline             |
| Gender Distribution  | `px.pie` + `px.bar`     | World/continent/country views                    |
| Performance Trends   | `px.bar` (color-scaled) | Avg age of medallists, medals by age bracket     |
| Top Athletes         | `go.Bar` (stacked)      | Top 10 medallists                                |

### Page 4: Sports & Events (Competition Arena)

Sports-centric analysis with schedules and venue mapping.

| Section              | Visualization         | Description                              |
| -------------------- | --------------------- | ---------------------------------------- |
| Who Won the Day?     | Date slider + tables  | Daily medal tally and event schedule     |
| Event Schedule       | `px.timeline` (Gantt) | Sport-filterable event timeline          |
| Medal Count by Sport | `px.treemap`          | Discipline → Medal type hierarchy        |
| Olympic Venues Map   | `px.scatter_mapbox`   | Interactive map with OpenStreetMap tiles |
| Events Browser       | `st.dataframe`        | Filterable event listing                 |

---

## 🎨 Themes

Switch between 9 fully-styled themes from the sidebar. Each theme overrides Streamlit CSS custom properties and applies matching Plotly chart styling.

| Theme         | Font                  | Accent Color         | Style                           |
| ------------- | --------------------- | -------------------- | ------------------------------- |
| **Light**     | Sans-serif            | `#0d0d0d`            | Clean default                   |
| **Dark**      | Poppins               | `#FFD700` Gold       | Deep blue-black background      |
| **Spotify**   | Circular Spotify Text | `#1ED760` Green      | Black background, Spotify brand |
| **Airbnb**    | Airbnb Cereal         | `#FF395D` Coral      | White, Airbnb brand             |
| **Apple**     | SF Pro Display        | `#0071e3` Blue       | Minimalist Apple style          |
| **Notion**    | System UI             | `#2483E2` Blue       | Clean, Notion-inspired          |
| **Anthropic** | Styrene B             | `#bb5a38` Terracotta | Warm cream background           |
| **Maxa**      | Inter + Poppins       | `#1476ff` Blue       | Light blue-gray                 |
| **OpenAI**    | System UI             | `#000000` Black      | Minimal, OpenAI-inspired        |

Custom fonts are loaded locally from the `static/` directory via `@font-face` declarations (enabled by `enableStaticServing = true` in Streamlit config).

---

## 📊 Data Sources

All data comes from the [Paris 2024 Olympic Summer Games dataset on Kaggle](https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games), used as raw CSVs with cleaning done in Python at load time.

| File                        | Rows    | Description                                                 |
| --------------------------- | ------- | ----------------------------------------------------------- |
| `athletes.csv`              | 11,113  | All competing athletes with bios, demographics, disciplines |
| `medals.csv`                | 1,044   | Individual medal awards with dates, disciplines, events     |
| `medals_total.csv`          | 92      | Aggregated medal counts per country                         |
| `medallists.csv`            | 2,315   | Detailed medallist records with team and nationality info   |
| `events.csv`                | 329     | All Olympic events by sport                                 |
| `schedules.csv`             | 3,887   | Full competition schedule with venues and times             |
| `schedules_preliminary.csv` | 2,298   | Preliminary schedule data                                   |
| `venues.csv`                | 35      | Competition venues with dates and sports                    |
| `nocs.csv`                  | 224     | National Olympic Committee codes and countries              |
| `teams.csv`                 | 1,698   | Team compositions with athlete/coach lists                  |
| `coaches.csv`               | 974     | Coach profiles                                              |
| `technical_officials.csv`   | 1,021   | Officials data                                              |
| `torch_route.csv`           | 73      | Olympic torch relay route                                   |
| `olympics_dataset.csv`      | 252,565 | Historical Olympics data (1896–2024)                        |

---

## 📁 Project Structure

```
SEDS-test/
├── Overview.py                  # Page 1: Command Center (entry point)
├── pages/
│   ├── Athlete_Performance.py   # Page 3: Athlete analysis
│   ├── Global_Analysis.py       # Page 2: World view
│   └── Sports_and_Events.py     # Page 4: Sports & events
├── utils/
│   ├── __init__.py
│   ├── shared_filters.py        # Global sidebar filters (503 lines)
│   └── style.py                 # Theme engine with 9 themes (790 lines)
├── data/
│   ├── athletes.csv
│   ├── medals.csv
│   ├── medals_total.csv
│   ├── medallists.csv
│   ├── events.csv
│   ├── schedules.csv
│   ├── schedules_preliminary.csv
│   ├── venues.csv
│   ├── nocs.csv
│   ├── teams.csv
│   ├── coaches.csv
│   ├── technical_officials.csv
│   ├── torch_route.csv
│   └── olympics_dataset.csv
├── static/                      # Custom theme fonts
│   ├── Poppins/
│   ├── CircularSpotifyText/
│   ├── cereal/                  # Airbnb Cereal
│   ├── sf-pro/                  # Apple SF Pro Display
│   ├── sf-mono/                 # Apple SF Mono
│   └── Styrene_B_Family/        # Anthropic Styrene B
├── .streamlit/
│   └── config.toml              # Streamlit config (static serving, base theme)
├── requirements.txt
├── Procfile                     # Deployment config
├── logo.png
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Wbench12/SEDS-test.git
   cd SEDS-test
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the dashboard:**

   ```bash
   streamlit run Overview.py
   ```

4. Open your browser at `http://localhost:8501`

---

## ☁️ Deployment

### Streamlit Community Cloud

1. Push the repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set the main file path to `Overview.py`
5. Deploy

### Heroku / Other PaaS

A `Procfile` is included:

```
web: streamlit run Overview.py --server.port=$PORT --server.address=0.0.0.0 --server.headless=true
```

---

## 🛠️ Tech Stack

| Category            | Technology                                   |
| ------------------- | -------------------------------------------- |
| **Frontend**        | Streamlit 1.28+                              |
| **Visualization**   | Plotly 5.18+ (Express + Graph Objects)       |
| **Data Processing** | Pandas 2.0+, NumPy 1.24+                     |
| **Country Utils**   | pycountry 22.3+                              |
| **Styling**         | Custom CSS injection, local @font-face fonts |
| **Deployment**      | Streamlit Cloud / Heroku-ready               |

---

## 👤 Author

**Walid Bencheikh Lehocine**

---

_Built as part of the SEDS (Software Engineering for Data Science) course project._
