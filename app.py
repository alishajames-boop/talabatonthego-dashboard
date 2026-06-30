import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="@talabatonthego_ae | TikTok Dashboard",
    page_icon="🏍️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Talabat brand colours ─────────────────────────────────────────────────────
ORANGE   = "#FF5900"
CREAM    = "#F4EDE3"
BURGUNDY = "#411517"
LIME     = "#CFFF00"
GRAY     = "#595959"
WHITE    = "#FFFFFF"

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800;900&display=swap');

  html, body, [class*="css"] {{
      font-family: 'Poppins', sans-serif;
      background-color: {CREAM};
      color: {BURGUNDY};
  }}

  .main .block-container {{
      padding-top: 1.5rem;
      padding-bottom: 2rem;
      background-color: {CREAM};
  }}

  /* Header bar */
  .tlb-header {{
      background-color: {ORANGE};
      border-radius: 12px;
      padding: 1.4rem 2rem;
      margin-bottom: 1.5rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
  }}
  .tlb-header h1 {{
      color: {CREAM};
      font-size: 1.8rem;
      font-weight: 800;
      margin: 0;
      letter-spacing: -0.5px;
  }}
  .tlb-header .subtitle {{
      color: {LIME};
      font-size: 0.85rem;
      font-weight: 600;
      margin-top: 4px;
  }}
  .tlb-logo {{
      font-size: 2.2rem;
      font-weight: 900;
      color: {CREAM};
      letter-spacing: -1px;
  }}

  /* KPI cards */
  .kpi-card {{
      background: {WHITE};
      border-radius: 12px;
      padding: 1.2rem 1.4rem;
      border-left: 5px solid {ORANGE};
      margin-bottom: 0.5rem;
  }}
  .kpi-label {{
      font-size: 0.72rem;
      font-weight: 600;
      color: {GRAY};
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 4px;
  }}
  .kpi-value {{
      font-size: 1.9rem;
      font-weight: 800;
      color: {ORANGE};
      line-height: 1;
  }}
  .kpi-sub {{
      font-size: 0.75rem;
      color: {GRAY};
      margin-top: 4px;
  }}

  /* Section headers */
  .section-title {{
      font-size: 1rem;
      font-weight: 700;
      color: {BURGUNDY};
      border-bottom: 3px solid {ORANGE};
      padding-bottom: 6px;
      margin-bottom: 1rem;
  }}

  /* Note pill */
  .note-pill {{
      background: #FFF3EE;
      border: 1px solid {ORANGE};
      border-radius: 8px;
      padding: 0.6rem 1rem;
      font-size: 0.78rem;
      color: {BURGUNDY};
      margin-bottom: 1rem;
  }}

  /* Hide Streamlit default elements */
  #MainMenu, footer, header {{ visibility: hidden; }}
  .stDeployButton {{ display: none; }}
</style>
""", unsafe_allow_html=True)

# ── Data ──────────────────────────────────────────────────────────────────────
posts = pd.DataFrame([
    {
        "Post": 1,
        "Caption": "Teaser / Launch",
        "Date": "Jun 19, 2026",
        "Day": "Fri",
        "Time": "10AM",
        "Pillar": "Teaser / Launch",
        "Week": 25,
        "VideoLen_s": 18,
        "Views": 413_582,
        "Reach": 172_903,
        "Engagements": 4_347,
        "TotalWatchTime_s": 488_040,
    },
    {
        "Post": 2,
        "Caption": "Behind every delivery, there's a story...",
        "Date": "Jun 22, 2026",
        "Day": "Mon",
        "Time": "12PM",
        "Pillar": "The Human Behind the Helmet",
        "Week": 26,
        "VideoLen_s": 31,
        "Views": 3_403,
        "Reach": 2_530,
        "Engagements": 603,
        "TotalWatchTime_s": 39_095,
    },
    {
        "Post": 3,
        "Caption": "Summer Together 🌞",
        "Date": "Jun 25, 2026",
        "Day": "Thu",
        "Time": "5PM",
        "Pillar": "Seasonal / Campaign",
        "Week": 26,
        "VideoLen_s": 29,
        "Views": 7_094,
        "Reach": 5_178,
        "Engagements": 425,
        "TotalWatchTime_s": 91_980,
    },
    {
        "Post": 4,
        "Caption": "Rider life — unfiltered 🏍️",
        "Date": "Jun 29, 2026",
        "Day": "Mon",
        "Time": "4PM",
        "Pillar": "The Human Behind the Helmet",
        "Week": 27,
        "VideoLen_s": 57,
        "Views": 4_005,
        "Reach": None,
        "Engagements": 397,
        "TotalWatchTime_s": 49_656,
    },
])

# Derived metrics
posts["AvgWatchTime_s"]   = posts["TotalWatchTime_s"] / posts["Views"]
posts["CompletionRate"]   = posts["AvgWatchTime_s"] / posts["VideoLen_s"]
posts["EngRateVsViews"]   = posts["Engagements"] / posts["Views"]
posts["ReachER"]          = posts.apply(
    lambda r: r["Engagements"] / r["Reach"] if pd.notna(r["Reach"]) else None, axis=1
)

# Week-on-week (exclude teaser for organic comparison)
organic = posts[posts["Week"] != 25]
wow = posts.groupby("Week").agg(
    Posts=("Post", "count"),
    Views=("Views", "sum"),
    Engagements=("Engagements", "sum"),
).reset_index()
wow["WeekLabel"] = wow["Week"].map({25: "W25 (Jun 19)", 26: "W26 (Jun 22)", 27: "W27 (Jun 29)"})

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="tlb-header">
  <div>
    <div class="tlb-logo">talabat</div>
    <h1>@talabatonthego_ae · TikTok Performance</h1>
    <div class="subtitle">🏍️ UAE Rider Channel · Weekly Tracker · Jun 2026</div>
  </div>
  <div style="text-align:right; color:{CREAM}; font-size:0.8rem; font-weight:600;">
    4 posts · 3 weeks live<br>
    <span style="color:{LIME}">Data via Emplifi</span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="note-pill">⚡ <strong>Note:</strong> W25 includes the viral Teaser post (413K views). Organic WoW comparisons exclude it for a fair read.</div>', unsafe_allow_html=True)

# ── KPI Cards ─────────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Channel Overview</div>', unsafe_allow_html=True)

k1, k2, k3, k4, k5 = st.columns(5)

with k1:
    st.markdown(f"""<div class="kpi-card">
        <div class="kpi-label">Total Video Views</div>
        <div class="kpi-value">428K</div>
        <div class="kpi-sub">incl. Teaser</div>
    </div>""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""<div class="kpi-card">
        <div class="kpi-label">Organic Views (ex-Teaser)</div>
        <div class="kpi-value">14.5K</div>
        <div class="kpi-sub">Posts 2–4</div>
    </div>""", unsafe_allow_html=True)

with k3:
    avg_completion_organic = organic["CompletionRate"].mean()
    st.markdown(f"""<div class="kpi-card">
        <div class="kpi-label">Avg Completion Rate</div>
        <div class="kpi-value">{avg_completion_organic:.0%}</div>
        <div class="kpi-sub">Organic posts only</div>
    </div>""", unsafe_allow_html=True)

with k4:
    avg_er = organic["EngRateVsViews"].mean()
    st.markdown(f"""<div class="kpi-card">
        <div class="kpi-label">Avg Engagement Rate</div>
        <div class="kpi-value">{avg_er:.1%}</div>
        <div class="kpi-sub">vs. views · organic</div>
    </div>""", unsafe_allow_html=True)

with k5:
    st.markdown(f"""<div class="kpi-card">
        <div class="kpi-label">Total Posts</div>
        <div class="kpi-value">4</div>
        <div class="kpi-sub">across 3 weeks</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Charts row 1: WoW Views | Completion Rate ─────────────────────────────────
st.markdown('<div class="section-title">Week-on-Week Performance</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    organic_wow = posts[posts["Week"] >= 26].groupby("Week").agg(
        Views=("Views", "sum"), WeekLabel=("Week", lambda x: {26: "W26 (Jun 22)", 27: "W27 (Jun 29)"}[x.iloc[0]])
    ).reset_index()

    fig_wow = px.bar(
        organic_wow,
        x="WeekLabel", y="Views",
        text="Views",
        color_discrete_sequence=[ORANGE],
        title="Organic Views by Week (ex-Teaser)",
    )
    fig_wow.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside",
        marker_line_width=0,
    )
    fig_wow.update_layout(
        plot_bgcolor=WHITE,
        paper_bgcolor=CREAM,
        font_family="Poppins",
        font_color=BURGUNDY,
        title_font_color=BURGUNDY,
        title_font_size=14,
        showlegend=False,
        xaxis_title="",
        yaxis_title="Views",
        yaxis=dict(gridcolor="#E8E0D6"),
        margin=dict(t=50, b=20, l=10, r=10),
    )
    st.plotly_chart(fig_wow, use_container_width=True)

with col2:
    fig_cr = px.bar(
        posts,
        x="Date", y="CompletionRate",
        color="Pillar",
        text=posts["CompletionRate"].apply(lambda x: f"{x:.0%}"),
        title="Completion Rate by Post",
        color_discrete_sequence=[ORANGE, BURGUNDY, "#FA6E22", "#FF944D"],
    )
    fig_cr.update_traces(textposition="outside")
    fig_cr.update_layout(
        plot_bgcolor=WHITE,
        paper_bgcolor=CREAM,
        font_family="Poppins",
        font_color=BURGUNDY,
        title_font_color=BURGUNDY,
        title_font_size=14,
        legend_title_text="Content Pillar",
        xaxis_title="",
        yaxis_title="Completion Rate",
        yaxis=dict(tickformat=".0%", gridcolor="#E8E0D6"),
        margin=dict(t=50, b=20, l=10, r=10),
    )
    st.plotly_chart(fig_cr, use_container_width=True)

# ── Charts row 2: Engagement Rate | Avg Watch Time ───────────────────────────
col3, col4 = st.columns(2)

with col3:
    fig_er = px.bar(
        posts,
        x="Date", y="EngRateVsViews",
        color="Pillar",
        text=posts["EngRateVsViews"].apply(lambda x: f"{x:.1%}"),
        title="Engagement Rate vs. Views",
        color_discrete_sequence=[ORANGE, BURGUNDY, "#FA6E22", "#FF944D"],
    )
    fig_er.update_traces(textposition="outside")
    fig_er.update_layout(
        plot_bgcolor=WHITE,
        paper_bgcolor=CREAM,
        font_family="Poppins",
        font_color=BURGUNDY,
        title_font_color=BURGUNDY,
        title_font_size=14,
        showlegend=False,
        xaxis_title="",
        yaxis_title="Eng Rate",
        yaxis=dict(tickformat=".1%", gridcolor="#E8E0D6"),
        margin=dict(t=50, b=20, l=10, r=10),
    )
    st.plotly_chart(fig_er, use_container_width=True)

with col4:
    fig_awt = px.bar(
        posts,
        x="Date", y="AvgWatchTime_s",
        color="Pillar",
        text=posts["AvgWatchTime_s"].apply(lambda x: f"{x:.1f}s"),
        title="Avg Watch Time (seconds)",
        color_discrete_sequence=[ORANGE, BURGUNDY, "#FA6E22", "#FF944D"],
    )
    fig_awt.update_traces(textposition="outside")
    fig_awt.update_layout(
        plot_bgcolor=WHITE,
        paper_bgcolor=CREAM,
        font_family="Poppins",
        font_color=BURGUNDY,
        title_font_color=BURGUNDY,
        title_font_size=14,
        showlegend=False,
        xaxis_title="",
        yaxis_title="Avg Watch Time (s)",
        yaxis=dict(gridcolor="#E8E0D6"),
        margin=dict(t=50, b=20, l=10, r=10),
    )
    st.plotly_chart(fig_awt, use_container_width=True)

# ── Post-level table ──────────────────────────────────────────────────────────
st.markdown('<div class="section-title">Post-Level Performance</div>', unsafe_allow_html=True)

display_cols = {
    "Date": "Date",
    "Day": "Day",
    "Time": "Time",
    "Pillar": "Content Pillar",
    "Views": "Views",
    "Reach": "Reach",
    "Engagements": "Engagements",
    "CompletionRate": "Completion %",
    "EngRateVsViews": "Eng Rate (vs Views)",
    "AvgWatchTime_s": "Avg Watch Time (s)",
}

table = posts[list(display_cols.keys())].rename(columns=display_cols).copy()
table["Views"]            = table["Views"].apply(lambda x: f"{x:,.0f}")
table["Reach"]            = table["Reach"].apply(lambda x: f"{x:,.0f}" if pd.notna(x) else "—")
table["Engagements"]      = table["Engagements"].apply(lambda x: f"{x:,.0f}")
table["Completion %"]     = table["Completion %"].apply(lambda x: f"{x:.1%}")
table["Eng Rate (vs Views)"] = table["Eng Rate (vs Views)"].apply(lambda x: f"{x:.1%}")
table["Avg Watch Time (s)"]  = table["Avg Watch Time (s)"].apply(lambda x: f"{x:.1f}s")

st.dataframe(table, use_container_width=True, hide_index=True)

# ── Content Pillar breakdown ──────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="section-title">Content Pillar Breakdown</div>', unsafe_allow_html=True)

pillar_df = posts.groupby("Pillar").agg(
    Posts=("Post", "count"),
    AvgViews=("Views", "mean"),
    AvgEngRate=("EngRateVsViews", "mean"),
    AvgCompletion=("CompletionRate", "mean"),
).reset_index().sort_values("AvgViews", ascending=False)

col5, col6 = st.columns([1, 1])

with col5:
    fig_pillar = px.bar(
        pillar_df,
        x="Pillar", y="AvgViews",
        text=pillar_df["AvgViews"].apply(lambda x: f"{x:,.0f}"),
        title="Avg Views by Content Pillar",
        color_discrete_sequence=[ORANGE],
    )
    fig_pillar.update_traces(textposition="outside")
    fig_pillar.update_layout(
        plot_bgcolor=WHITE,
        paper_bgcolor=CREAM,
        font_family="Poppins",
        font_color=BURGUNDY,
        title_font_color=BURGUNDY,
        title_font_size=14,
        showlegend=False,
        xaxis_title="",
        yaxis_title="Avg Views",
        yaxis=dict(gridcolor="#E8E0D6"),
        xaxis=dict(tickangle=-15),
        margin=dict(t=50, b=60, l=10, r=10),
    )
    st.plotly_chart(fig_pillar, use_container_width=True)

with col6:
    fig_pillar_cr = px.bar(
        pillar_df,
        x="Pillar", y="AvgCompletion",
        text=pillar_df["AvgCompletion"].apply(lambda x: f"{x:.0%}"),
        title="Avg Completion Rate by Content Pillar",
        color_discrete_sequence=[BURGUNDY],
    )
    fig_pillar_cr.update_traces(textposition="outside")
    fig_pillar_cr.update_layout(
        plot_bgcolor=WHITE,
        paper_bgcolor=CREAM,
        font_family="Poppins",
        font_color=BURGUNDY,
        title_font_color=BURGUNDY,
        title_font_size=14,
        showlegend=False,
        xaxis_title="",
        yaxis_title="Avg Completion Rate",
        yaxis=dict(tickformat=".0%", gridcolor="#E8E0D6"),
        xaxis=dict(tickangle=-15),
        margin=dict(t=50, b=60, l=10, r=10),
    )
    st.plotly_chart(fig_pillar_cr, use_container_width=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="margin-top:2rem; padding:1rem 1.4rem; background:{ORANGE}; border-radius:12px;
     color:{CREAM}; font-size:0.75rem; font-weight:500; text-align:center;">
  @talabatonthego_ae · talabat UAE Rider TikTok · Data sourced from Emplifi ·
  Updated weekly every Friday
</div>
""", unsafe_allow_html=True)
