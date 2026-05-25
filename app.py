import streamlit as st
import matplotlib.pyplot as plt
from data import get_active_players, get_shot_chart
from court import draw_court

st.set_page_config(page_title="NBA Shot Chart", layout="wide")
st.title("NBA Shot Chart Visualizer")

st.sidebar.header("Controls")


@st.cache_data
def load_players():
    return get_active_players()


players_df = load_players()
player_names = sorted(players_df["full_name"].tolist())

compare_mode = st.sidebar.checkbox("Compare Two Players")

default = player_names.index("LeBron James") if "LeBron James" in player_names else 0
selected_name = st.sidebar.selectbox("Player 1", player_names, index=default)

if compare_mode:
    default2 = player_names.index("Stephen Curry") if "Stephen Curry" in player_names else 1
    selected_name2 = st.sidebar.selectbox("Player 2", player_names, index=default2)

season = st.sidebar.selectbox(
    "Season",
    ["2024-25", "2023-24", "2022-23", "2021-22", "2020-21"],
)

chart_type = st.sidebar.radio("Chart Type", ["Scatter", "Hexbin"])


def fetch_shots(name):
    pid = int(players_df[players_df["full_name"] == name].iloc[0]["id"])
    with st.spinner(f"Fetching shot data for {name}..."):
        return get_shot_chart(pid, season)


def plot_shots(ax, shots, name, chart_type):
    draw_court(ax)
    if shots.empty:
        ax.text(0, 120, "No data available", ha="center", fontsize=12, color="gray")
        return

    made = shots[shots["SHOT_MADE_FLAG"] == 1]
    missed = shots[shots["SHOT_MADE_FLAG"] == 0]

    if chart_type == "Scatter":
        ax.scatter(missed["LOC_X"], missed["LOC_Y"], c="#e74c3c", alpha=0.4, s=10, label="Missed")
        ax.scatter(made["LOC_X"], made["LOC_Y"], c="#2ecc71", alpha=0.6, s=10, label="Made")
        ax.legend(loc="upper right", fontsize=9)
    else:
        hb = ax.hexbin(
            shots["LOC_X"], shots["LOC_Y"],
            gridsize=20, cmap="YlOrRd", alpha=0.8,
            extent=(-250, 250, -47.5, 280),
        )
        ax.get_figure().colorbar(hb, ax=ax, label="Shots", shrink=0.8)

    fg_pct = round(len(made) / len(shots) * 100, 1) if len(shots) > 0 else 0
    ax.set_title(f"{name}  •  {season}\n{len(shots)} FGA  |  {len(made)} FGM  |  {fg_pct}% FG",
                 fontsize=11, pad=8, fontweight="bold")


if compare_mode:
    shots1 = fetch_shots(selected_name)
    shots2 = fetch_shots(selected_name2)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6.5))
    fig.patch.set_facecolor("#f8f8f8")
    ax1.set_facecolor("#f8f8f8")
    ax2.set_facecolor("#f8f8f8")

    plot_shots(ax1, shots1, selected_name, chart_type)
    plot_shots(ax2, shots2, selected_name2, chart_type)

    fig.tight_layout(pad=1.0)
    st.pyplot(fig)
    plt.close(fig)

else:
    shots = fetch_shots(selected_name)

    if shots.empty:
        st.warning("No shot data available for this player/season.")
        st.stop()

    made = shots[shots["SHOT_MADE_FLAG"] == 1]
    fg_pct = round(len(made) / len(shots) * 100, 1)

    col1, col2, col3 = st.columns(3)
    col1.metric("FGA", len(shots))
    col2.metric("FGM", len(made))
    col3.metric("FG%", f"{fg_pct}%")

    fig, ax = plt.subplots(figsize=(10, 6.5))
    fig.patch.set_facecolor("#f8f8f8")
    ax.set_facecolor("#f8f8f8")
    plot_shots(ax, shots, selected_name, chart_type)

    fig.tight_layout(pad=0.5)
    st.pyplot(fig)
    plt.close(fig)
