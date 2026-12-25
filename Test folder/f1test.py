import pandas as pd
import streamlit as st

st.set_page_config(page_title="2026 F1 Race Dashboard", layout="wide")
st.title("2026 Formula 1 Season Dashboard")
st.caption("Final 2026 Drivers' Standings & Race Winners — Kimi Antonelli (World Champion) & Mercedes (Constructors' Champion)")

drivers_data = [
    ("Kimi Antonelli", "ANT", "Mercedes", 442, 10),
    ("Max Verstappen", "VER", "Red Bull Racing", 341, 5),
    ("George Russell", "RUS", "Mercedes", 294, 3),
    ("Lando Norris", "NOR", "McLaren", 284, 3),
    ("Lewis Hamilton", "HAM", "Ferrari", 283, 1),
    ("Charles Leclerc", "LEC", "Ferrari", 262, 1),
    ("Oscar Piastri", "PIA", "McLaren", 200, 0),
    ("Isack Hadjar", "HAD", "Red Bull Racing", 130, 0),
    ("Liam Lawson", "LAW", "Racing Bulls", 91, 0),
    ("Pierre Gasly", "GAS", "Alpine", 54, 0),
    ("Arvid Lindblad", "LIN", "Racing Bulls", 38, 0),
    ("Franco Colapinto", "COL", "Alpine", 35, 0),
    ("Oliver Bearman", "BEA", "Haas", 24, 0),
    ("Gabriel Bortoleto", "BOR", "Audi", 15, 0),
    ("Nico Hülkenberg", "HUL", "Audi", 14, 0),
    ("Carlos Sainz Jr.", "SAI", "Williams", 11, 0),
    ("Esteban Ocon", "OCO", "Haas", 7, 0),
    ("Fernando Alonso", "ALO", "Aston Martin", 7, 0),
    ("Alex Albon", "ALB", "Williams", 5, 0),
]

df = pd.DataFrame(drivers_data, columns=["Driver", "Code", "Team", "Points", "Wins"])

selected_teams = st.sidebar.multiselect(
    "Filter by Team", sorted(df["Team"].unique()), default=sorted(df["Team"].unique())
)
filtered = df[df["Team"].isin(selected_teams)]

c1, c2, c3 = st.columns(3)
c1.metric("2026 Champion", "Kimi Antonelli", "442 pts")
c2.metric("Runner-Up", "Max Verstappen", "341 pts")
c3.metric("Total Races", "23", "10 wins for ANT")

st.subheader("Drivers' Points Comparison")
st.bar_chart(filtered.set_index("Code")["Points"])

st.subheader("Standings Table")
st.dataframe(filtered, use_container_width=True, hide_index=True)

st.subheader("Compare Two Drivers")
col_a, col_b = st.columns(2)
with col_a:
    d1 = st.selectbox("Driver A", df["Driver"], index=5)  # Default: Charles Leclerc
with col_b:
    d2 = st.selectbox("Driver B", df["Driver"], index=0)  # Default: Kimi Antonelli

r1, r2 = df[df["Driver"] == d1].iloc[0], df[df["Driver"] == d2].iloc[0]
comp = pd.DataFrame({
    "Metric": ["Team", "Points", "Wins", "Gap to Leader"],
    d1: [r1["Team"], r1["Points"], r1["Wins"], r1["Points"] - 442],
    d2: [r2["Team"], r2["Points"], r2["Wins"], r2["Points"] - 442],
})
st.table(comp)