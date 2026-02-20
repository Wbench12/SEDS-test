"""
Shared Filters Module for LA28 Olympics Dashboard

Provides global filter functions used across all pages:
- Country (NOC) multiselect with flags
- Sport multiselect with emojis
- Medal Type checkboxes
- Continent filter
"""

import streamlit as st
import pandas as pd

# Continent mapping
CONTINENT_MAP = {
    # Europe
    "GBR": "Europe", "FRA": "Europe", "GER": "Europe", "ITA": "Europe", "ESP": "Europe",
    "NED": "Europe", "POL": "Europe", "UKR": "Europe", "BEL": "Europe", "SWE": "Europe",
    "NOR": "Europe", "DEN": "Europe", "FIN": "Europe", "SUI": "Europe", "AUT": "Europe",
    "POR": "Europe", "GRE": "Europe", "CZE": "Europe", "ROU": "Europe", "HUN": "Europe",
    "IRL": "Europe", "SRB": "Europe", "CRO": "Europe", "SVK": "Europe", "SLO": "Europe",
    "BUL": "Europe", "LTU": "Europe", "LAT": "Europe", "EST": "Europe", "BLR": "Europe",
    "MDA": "Europe", "GEO": "Europe", "ARM": "Europe", "AZE": "Europe", "KOS": "Europe",
    "MKD": "Europe", "ALB": "Europe", "BIH": "Europe", "MNE": "Europe", "CYP": "Europe",
    "MLT": "Europe", "LUX": "Europe", "ISL": "Europe", "AND": "Europe", "SMR": "Europe",
    "MON": "Europe", "LIE": "Europe",
    # Asia
    "CHN": "Asia", "JPN": "Asia", "KOR": "Asia", "IND": "Asia", "THA": "Asia",
    "VIE": "Asia", "MAS": "Asia", "SGP": "Asia", "INA": "Asia", "PHI": "Asia",
    "TPE": "Asia", "HKG": "Asia", "KAZ": "Asia", "UZB": "Asia", "IRN": "Asia",
    "IRQ": "Asia", "KSA": "Asia", "UAE": "Asia", "QAT": "Asia", "KUW": "Asia",
    "BRN": "Asia", "OMA": "Asia", "JOR": "Asia", "LBN": "Asia", "SYR": "Asia",
    "PAK": "Asia", "BAN": "Asia", "SRI": "Asia", "NEP": "Asia", "MYA": "Asia",
    "CAM": "Asia", "LAO": "Asia", "MGL": "Asia", "PRK": "Asia", "TJK": "Asia",
    "TKM": "Asia", "KGZ": "Asia", "AFG": "Asia", "MDV": "Asia", "BHU": "Asia",
    "BRU": "Asia", "TLS": "Asia", "ISR": "Asia", "PLE": "Asia", "YEM": "Asia",
    # Africa
    "RSA": "Africa", "EGY": "Africa", "NGR": "Africa", "KEN": "Africa", "ETH": "Africa",
    "MAR": "Africa", "ALG": "Africa", "TUN": "Africa", "GHA": "Africa", "CIV": "Africa",
    "CMR": "Africa", "SEN": "Africa", "UGA": "Africa", "ZIM": "Africa", "TAN": "Africa",
    "NAM": "Africa", "BOT": "Africa", "ZAM": "Africa", "MOZ": "Africa", "ANG": "Africa",
    "RWA": "Africa", "BUR": "Africa", "MLI": "Africa", "NIG": "Africa", "BEN": "Africa",
    "TOG": "Africa", "GAB": "Africa", "CGO": "Africa", "COD": "Africa", "MAD": "Africa",
    "MRI": "Africa", "SEY": "Africa", "CPV": "Africa", "GAM": "Africa", "GBS": "Africa",
    "GUI": "Africa", "LBR": "Africa", "SLE": "Africa", "SOM": "Africa", "SSD": "Africa",
    "SUD": "Africa", "ERI": "Africa", "DJI": "Africa", "COM": "Africa", "LBA": "Africa",
    "MWI": "Africa", "LES": "Africa", "SWZ": "Africa", "CAF": "Africa", "CHA": "Africa",
    "EQG": "Africa", "STP": "Africa",
    # North America
    "USA": "North America", "CAN": "North America", "MEX": "North America",
    "CUB": "North America", "JAM": "North America", "PUR": "North America",
    "DOM": "North America", "HAI": "North America", "TTO": "North America",
    "BAH": "North America", "BAR": "North America", "GRN": "North America",
    "SKN": "North America", "LCA": "North America", "VIN": "North America",
    "ANT": "North America", "DMA": "North America", "BIZ": "North America",
    "GUA": "North America", "HON": "North America", "ESA": "North America",
    "NCA": "North America", "CRC": "North America", "PAN": "North America",
    "BER": "North America", "CAY": "North America", "IVB": "North America",
    "ISV": "North America", "AHO": "North America", "ARU": "North America",
    # South America
    "BRA": "South America", "ARG": "South America", "COL": "South America",
    "CHI": "South America", "PER": "South America", "VEN": "South America",
    "ECU": "South America", "URU": "South America", "PAR": "South America",
    "BOL": "South America", "GUY": "South America", "SUR": "South America",
    # Oceania
    "AUS": "Oceania", "NZL": "Oceania", "FIJ": "Oceania", "PNG": "Oceania",
    "SAM": "Oceania", "TGA": "Oceania", "VAN": "Oceania", "SOL": "Oceania",
    "FSM": "Oceania", "PLW": "Oceania", "MHL": "Oceania", "KIR": "Oceania",
    "NRU": "Oceania", "TUV": "Oceania", "COK": "Oceania", "ASA": "Oceania",
    "GUM": "Oceania",
}

# NOC to emoji flags
NOC_FLAGS = {
    "GBR": "", "FRA": "", "GER": "", "ITA": "", "ESP": "",
    "USA": "", "CAN": "", "MEX": "", "CUB": "", "JAM": "",
    "PUR": "", "DOM": "", "HAI": "", "TTO": "", "BAH": "",
    "BAR": "", "GRN": "", "SKN": "", "LCA": "", "VIN": "",
    "ANT": "", "DMA": "", "BIZ": "", "GUA": "", "HON": "",
    "ESA": "", "NCA": "", "CRC": "", "PAN": "", "BER": "",
    "CAY": "", "IVB": "", "ISV": "", "AHO": "", "ARU": "",
    "CHN": "", "JPN": "", "KOR": "", "IND": "", "THA": "",
    "VIE": "", "MAS": "", "SGP": "", "INA": "", "PHI": "",
    "TPE": "", "HKG": "", "KAZ": "", "UZB": "", "IRN": "",
    "IRQ": "", "KSA": "", "UAE": "", "QAT": "", "KUW": "",
    "BRN": "", "OMA": "", "JOR": "", "LBN": "", "SYR": "",
    "PAK": "", "BAN": "", "SRI": "", "NEP": "", "MYA": "",
    "CAM": "", "LAO": "", "MGL": "", "PRK": "", "TJK": "",
    "TKM": "", "KGZ": "", "AFG": "", "MDV": "", "BHU": "",
    "BRU": "", "TLS": "", "ISR": "", "PLE": "", "YEM": "",
    "RSA": "", "EGY": "", "NGR": "", "KEN": "", "ETH": "",
    "MAR": "", "ALG": "", "TUN": "", "GHA": "", "CIV": "",
    "CMR": "", "SEN": "", "UGA": "", "ZIM": "", "TAN": "",
    "NAM": "", "BOT": "", "ZAM": "", "MOZ": "", "ANG": "",
    "RWA": "", "BUR": "", "MLI": "", "NIG": "", "BEN": "",
    "TOG": "", "GAB": "", "CGO": "", "COD": "", "MAD": "",
    "MRI": "", "SEY": "", "CPV": "", "GAM": "", "GBS": "",
    "GUI": "", "LBR": "", "SLE": "", "SOM": "", "SSD": "",
    "SUD": "", "ERI": "", "DJI": "", "COM": "", "LBA": "",
    "MWI": "", "LES": "", "SWZ": "", "CAF": "", "CHA": "",
    "EQG": "", "STP": "",
    "BRA": "", "ARG": "", "COL": "", "CHI": "", "PER": "",
    "VEN": "", "ECU": "", "URU": "", "PAR": "", "BOL": "",
    "GUY": "", "SUR": "",
    "AUS": "", "NZL": "", "FIJ": "", "PNG": "", "SAM": "",
    "TGA": "", "VAN": "", "SOL": "", "FSM": "", "PLW": "",
    "MHL": "", "KIR": "", "NRU": "", "TUV": "", "COK": "",
    "ASA": "", "GUM": "",
    "NED": "", "POL": "", "UKR": "", "BEL": "", "SWE": "",
    "NOR": "", "DEN": "", "FIN": "", "SUI": "", "AUT": "",
    "POR": "", "GRE": "", "CZE": "", "ROU": "", "HUN": "",
    "IRL": "", "SRB": "", "CRO": "", "SVK": "", "SLO": "",
    "BUL": "", "LTU": "", "LAT": "", "EST": "", "BLR": "",
    "MDA": "", "GEO": "", "ARM": "", "AZE": "", "KOS": "",
    "MKD": "", "ALB": "", "BIH": "", "MNE": "", "CYP": "",
    "MLT": "", "LUX": "", "ISL": "", "AND": "", "SMR": "",
    "MON": "", "LIE": "",
    "RUS": "","IRI":""# Added from user's original snippet, not in CONTINENT_MAP for now
}
COUNTRY_NAMES = {
    "USA": "United States",
    "GBR": "United Kingdom",
    "FRA": "France",
    "ALG": "Algeria",
    "MAR": "Morocco",
    "EGY": "Egypt",
    "THA": "Thailand",
        "VIE": "Vietnam",
        "MAS": "Malaysia",
        "SGP": "Singapore",
        "INA": "Indonesia",
        "PHI": "Philippines",
        "TPE": "Taiwan",
        "HKG": "Hong Kong",
        "KAZ": "Kazakhstan",
        "UZB": "Uzbekistan",
        "IRN": "Iran",
        "IRQ": "Iraq",
        "KSA": "Saudi Arabia",
        "UAE": "United Arab Emirates",
        "QAT": "Qatar",
        "KUW": "Kuwait",
        "BRN": "Bahrain",
        "OMA": "Oman",
        "JOR": "Jordan",
        "LBN": "Lebanon",
        "SYR": "Syria",
        "PAK": "Pakistan",
        "BAN": "Bangladesh",
        "SRI": "Sri Lanka",
        "NEP": "Nepal",
        "MYA": "Myanmar",
        "CAM": "Cambodia",
        "LAO": "Laos",
        "MGL": "Mongolia",
        "PRK": "North Korea",
        "TJK": "Tajikistan",
        "TKM": "Turkmenistan",
        "KGZ": "Kyrgyzstan",
        "AFG": "Afghanistan",
        "MDV": "Maldives",
        "BHU": "Bhutan",
        "BRU": "Brunei",
        "TLS": "Timor-Leste",
        "ISR": "Israel",
        "PLE": "Palestine",
        "YEM": "Yemen",
        "RSA": "South Africa",
        "EGY": "Egypt",
        "NGR": "Nigeria",
        "KEN": "Kenya",
        "ETH": "Ethiopia",
        "MAR": "Morocco",
        "ALG": "Algeria",
        "TUN": "Tunisia",
        "GHA": "Ghana",
        "CIV": "Côte d'Ivoire",
        "CMR": "Cameroon",
        "SEN": "Senegal",
        "UGA": "Uganda",
        "ZIM": "Zimbabwe",
        "TAN": "Tanzania",
        "NAM": "Namibia",
        "BOT": "Botswana",
        "ZAM": "Zambia",
        "MOZ": "Mozambique",
        "ANG": "Angola",
        "RWA": "Rwanda",
        "BUR": "Burkina Faso",
        "MLI": "Mali",
        "NIG": "Niger",
        "BEN": "Benin",
        "TOG": "Togo",
        "GAB": "Gabon",
        "CGO": "Congo",
        "COD": "DR Congo",
        "MAD": "Madagascar",
        "MRI": "Mauritius",
        "SEY": "Seychelles",
        "CPV": "Cape Verde",
        "GAM": "Gambia",
        "GBS": "Guinea-Bissau",
        "GUI": "Guinea",
        "LBR": "Liberia",
        "SLE": "Sierra Leone",
        "SOM": "Somalia",
        "SSD": "South Sudan",
        "SUD": "Sudan",
        "ERI": "Eritrea",
        "DJI": "Djibouti",
        "COM": "Comoros",
        "LBA": "Libya",
        "MWI": "Malawi",
        "LES": "Lesotho",
        "SWZ": "Eswatini",
        "CAF": "Central African Republic",
        "CHA": "Chad",
        "EQG": "Equatorial Guinea",
        "STP": "São Tomé and Príncipe",
        "BRA": "Brazil",
        "ARG": "Argentina",
        "COL": "Colombia",
        "CHI": "Chile",
        "PER": "Peru",
        "VEN": "Venezuela",
        "ECU": "Ecuador",
        "URU": "Uruguay",
        "PAR": "Paraguay",
        "BOL": "Bolivia",
        "GUY": "Guyana",
        "SUR": "Suriname",
        "AUS": "Australia",
        "NZL": "New Zealand",
        "FIJ": "Fiji",
        "PNG": "Papua New Guinea",
        "SAM": "Samoa",
        "TGA": "Tonga",
        "VAN": "Vanuatu",
        "SOL": "Solomon Islands",
        "FSM": "Micronesia",
        "PLW": "Palau",
        "MHL": "Marshall Islands",
        "KIR": "Kiribati",
        "NRU": "Nauru",
        "TUV": "Tuvalu",
        "COK": "Cook Islands",
        "ASA": "American Samoa",
        "GUM": "Guam",
        "NED": "Netherlands",
        "POL": "Poland",
        "UKR": "Ukraine",
        "BEL": "Belgium",
        "SWE": "Sweden",
        "NOR": "Norway",
        "DEN": "Denmark",
        "FIN": "Finland",
        "SUI": "Switzerland",
        "AUT": "Austria",
        "POR": "Portugal",
        "GRE": "Greece",
        "CZE": "Czech Republic",
        "ROU": "Romania",
        "HUN": "Hungary",
        "IRL": "Ireland",
        "SRB": "Serbia",
        "CRO": "Croatia",
        "SVK": "Slovakia",
        "SLO": "Slovenia",
        "BUL": "Bulgaria",
        "LTU": "Lithuania",
        "LAT": "Latvia",
        "EST": "Estonia",
        "BLR": "Belarus",
        "MDA": "Moldova",
        "GEO": "Georgia",
        "ARM": "Armenia",
        "AZE": "Azerbaijan",
        "KOS": "Kosovo",
        "MKD": "North Macedonia",
        "ALB": "Albania",
        "BIH": "Bosnia and Herzegovina",
        "MNE": "Montenegro",
        "CYP": "Cyprus",
        "MLT": "Malta",
        "LUX": "Luxembourg",
        "ISL": "Iceland",
        "AND": "Andorra",
        "SMR": "San Marino",
        "MON": "Monaco",
        "LIE": "Liechtenstein",
        "CAN": "Canada",
        "MEX": "Mexico",
        "CUB": "Cuba",
        "JAM": "Jamaica",
        "PUR": "Puerto Rico",
        "DOM": "Dominican Republic",
        "HAI": "Haiti",
        "TTO": "Trinidad and Tobago",
        "BAH": "Bahamas",
        "BAR": "Barbados",
        "GRN": "Grenada",
        "SKN": "Saint Kitts and Nevis",
        "LCA": "Saint Lucia",
        "VIN": "Saint Vincent and the Grenadines",
        "ANT": "Antigua and Barbuda",
        "DMA": "Dominica",
        "BIZ": "Belize",
        "GUA": "Guatemala",
        "HON": "Honduras",
        "ESA": "El Salvador",
        "NCA": "Nicaragua",
        "CRC": "Costa Rica",
        "PAN": "Panama",
        "BER": "Bermuda",
        "CAY": "Cayman Islands",
        "IVB": "British Virgin Islands",
        "ISV": "US Virgin Islands",
        "AHO": "Caribbean Netherlands",
        "ARU": "Aruba",
        "JPN": "Japan",
        "KOR": "South Korea",
        "IND": "India",
        "CHN": "China",
        "RUS": "Russia",
}

# Sports to emoji
SPORT_FLAGS = {
    "Athletics": "",
    "Swimming": "",
    "Cycling": "",
    "Basketball": "",
    "Football": "",
    "Gymnastics": "",
    "Skiing": "",
    "Tennis": "",
    "Boxing": "",
    "Weightlifting": "",
    "Archery": "",
    "Shooting": "",
    "Badminton": "",
    "Table Tennis": "",
    "Volleyball": "",
    "Handball": "",
    "Water Polo": "",
    "Rowing": "",
    "Canoeing": "",
    "Sailing": "",
    "Judo": "",
    "Taekwondo": "",
    "Wrestling": "",
    "Fencing": "",
    "Diving": "",
    "Equestrian": "",
    "Golf": "",
    "Hockey": "",
    "Rugby Sevens": "",
    "Skateboarding": "",
    "Surfing": "",
    "Sport Climbing": "",
    "Karate": "",
    "Baseball": "",
    "Softball": "",
    "Modern Pentathlon": "", # Using fencing as a representative
    "Triathlon": "", # Using swimming as a representative
    "Artistic Swimming": "",
    "Beach Volleyball": "",
    "BMX Racing": "",
    "BMX Freestyle": "",
    "Road Cycling": "",
    "Track Cycling": "",
    "Mountain Biking": "",
    "Trampoline Gymnastics": "",
    "Rhythmic Gymnastics": "",
    "Artistic Gymnastics": ""}

def get_continent(noc: str) -> str:
    """Get continent for a country code."""
    return CONTINENT_MAP.get(noc, "Other")
def get_country_label(code):
    """Return formatted country label with flag, full name, and code."""
    flag = NOC_FLAGS.get(code, "")
    name = COUNTRY_NAMES.get(code, code)
    if flag:
        return f"{flag} {name} ({code})"
    else:
        return f"{name} ({code})"

def noc_with_flag(noc: str) -> str:
    """Return country with flag emoji, full name, and code."""
    flag = NOC_FLAGS.get(noc, "")
    name = COUNTRY_NAMES.get(noc, noc)
    if flag:
        return f"{flag} {name} ({noc})"
    else:
        return f"{name} ({noc})"

def sport_with_emoji(sport: str) -> str:
    """Return sport name with emoji."""
    emoji = SPORT_FLAGS.get(sport, "")
    return f"{emoji} {sport}" if emoji else sport

def render_global_filters(
    countries: list,
    sports: list,
    disciplines: list = None,
    athletes: list = None,
    coaches: list = None,
) -> dict:
    """Render sidebar filters with countries and sports emojis."""
    
    # Theme Selection
    if "theme" not in st.session_state:
        st.session_state.theme = "light"
    
    _all_themes = ["light", "dark", "spotify", "airbnb", "apple", "notion", "anthropic", "maxa", "openai"]
    theme = st.sidebar.selectbox(
        "🎨 Theme",
        options=_all_themes,
        index=_all_themes.index(st.session_state.theme) if st.session_state.theme in _all_themes else 0,
        help="Choose your preferred theme"
    )
    st.session_state.theme = theme
    
    st.sidebar.divider()
    st.sidebar.header("Filters")
    
    # Continent filter
    all_continents = ["Europe", "Asia", "Africa", "North America", "South America", "Oceania"]
    selected_continents = st.sidebar.multiselect(
        "Continent",
        options=all_continents,
        default=[],
        help="Filter by continent"
    )
    
    # Filter countries by selected continents
    if selected_continents:
        filtered_countries = [c for c in countries if get_continent(c) in selected_continents]
    else:
        filtered_countries = countries
    
    # Country filter with flags and full names
    selected_countries = st.sidebar.multiselect(
        "Country (NOC)",
        options=[noc_with_flag(c) for c in filtered_countries],
        default=[],
        help="Filter by country - Search by flag, name, or code"
    )
    # Extract NOC code from format: "United States (USA)" -> "USA"
    selected_countries = [c.split('(')[-1].rstrip(')') for c in selected_countries]
    
    # Sport filter with emojis
    selected_sports = st.sidebar.multiselect(
        "Sport",
        options=[sport_with_emoji(s) for s in sports],
        default=[],
        help="Filter by sport"
    )
    selected_sports = [s.split(maxsplit=1)[-1] for s in selected_sports]  # remove emoji
    
    # Medal type checkboxes
    st.sidebar.markdown("** Medal Type**")
    col1, col2, col3 = st.sidebar.columns(3)
    gold = col1.checkbox("🥇 Gold", value=True, label_visibility="visible")
    silver = col2.checkbox("🥈 Silver", value=True, label_visibility="visible")
    bronze = col3.checkbox("🥉 Bronze", value=True, label_visibility="visible")
    
    medal_types = []
    if gold: medal_types.append("Gold")
    if silver: medal_types.append("Silver")
    if bronze: medal_types.append("Bronze")
    
    return {
        "countries": selected_countries,
        "sports": selected_sports,
        "medal_types": medal_types,
        "continents": selected_continents,
        "theme": theme,
    }

def apply_filters(df: pd.DataFrame, filters: dict, noc_col: str = "noc") -> pd.DataFrame:
    """Apply filters to a DataFrame."""
    if df.empty: return df
    result = df.copy()
    
    if filters["countries"] and noc_col in result.columns:
        result = result[result[noc_col].isin(filters["countries"])]
    
    if filters["continents"] and noc_col in result.columns:
        result = result[result[noc_col].apply(get_continent).isin(filters["continents"])]
    
    if filters["sports"]:
        if "discipline" in result.columns:
            result = result[result["discipline"].isin(filters["sports"])]
        elif "sport" in result.columns:
            result = result[result["sport"].isin(filters["sports"])]
    
    if filters["medal_types"] and "medal" in result.columns:
        result = result[result["medal"].isin(filters["medal_types"])]
    
    return result
