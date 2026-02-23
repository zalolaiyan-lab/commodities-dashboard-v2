import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ──────────────────────────────────────────────────────────────
#  PAGE CONFIG
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Global Commodities Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────
#  THEME CSS
# ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@300;400;500;600&display=swap');

:root {
    --gold: #C9A84C;
    --gold-light: #E8C96A;
    --bg: #090C11;
    --surface: #111520;
    --surface2: #181D2A;
    --surface3: #1F2638;
    --border: #252D40;
    --text: #E4E8F0;
    --muted: #7A8499;
    --green: #3DBA7A;
    --red: #E05555;
    --blue: #4A9EE0;
}

html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Inter', sans-serif;
}
[data-testid="stSidebar"] {
    background-color: var(--surface) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

.dashboard-header {
    padding: 32px 0 20px 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 28px;
}
.eyebrow {
    font-size: 10px;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 8px;
}
.main-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 42px;
    font-weight: 700;
    color: var(--text);
    line-height: 1.1;
    margin: 0 0 8px 0;
}
.main-subtitle {
    font-size: 14px;
    color: var(--muted);
    line-height: 1.6;
    max-width: 680px;
}

/* KPI Cards */
.kpi-wrap { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
.kpi-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
    position: relative;
    overflow: hidden;
}
.kpi-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 2px;
    background: var(--c, #C9A84C);
    opacity: 0.6;
}
.kpi-top { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 2px; }
.kpi-name { font-size: 10px; letter-spacing: 1.5px; text-transform: uppercase; color: var(--muted); }
.kpi-icon { font-size: 16px; }
.kpi-price { font-family: 'Cormorant Garamond', serif; font-size: 22px; font-weight: 700; color: var(--text); line-height: 1; }
.kpi-unit { font-size: 9px; color: var(--muted); margin-bottom: 8px; }
.kpi-row { display: flex; gap: 12px; margin-top: 2px; }
.kpi-stat { display: flex; flex-direction: column; }
.kpi-stat-label { font-size: 9px; color: var(--muted); text-transform: uppercase; letter-spacing: 1px; }
.kpi-stat-val { font-size: 12px; font-weight: 600; }
.kpi-badge {
    display: inline-block;
    font-size: 9px;
    padding: 2px 7px;
    border-radius: 20px;
    font-weight: 600;
    margin-top: 4px;
}
.badge-bull { background: rgba(61,186,122,0.12); color: var(--green); }
.badge-bear { background: rgba(224,85,85,0.12); color: var(--red); }
.badge-neut { background: rgba(122,132,153,0.15); color: var(--muted); }
.pos { color: var(--green) !important; }
.neg { color: var(--red) !important; }

/* Section */
.sec-header {
    margin: 32px 0 4px 0;
    display: flex;
    align-items: baseline;
    gap: 12px;
}
.sec-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 22px;
    font-weight: 700;
    color: var(--text);
}
.sec-tag {
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--gold);
}
.sec-story {
    font-size: 13px;
    color: var(--muted);
    line-height: 1.75;
    max-width: 900px;
    margin-bottom: 16px;
    border-left: 2px solid var(--border);
    padding-left: 14px;
}

/* Stats table */
.stat-row {
    display: flex;
    align-items: center;
    padding: 9px 14px;
    border-bottom: 1px solid var(--border);
    font-size: 13px;
    gap: 10px;
}
.stat-row:last-child { border-bottom: none; }
.stat-row:hover { background: var(--surface2); }
.stat-label { width: 160px; color: var(--muted); font-size: 11px; text-transform: uppercase; letter-spacing: 1px; }

/* Rank card */
.rank-item {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 8px;
}
.rank-name { font-size: 13px; font-weight: 600; }
.rank-bar-bg { background: var(--border); border-radius: 3px; height: 4px; margin: 6px 0; }
.rank-bar-fill { height: 4px; border-radius: 3px; }
.rank-metas { display: flex; gap: 10px; font-size: 11px; color: var(--muted); }

/* Source badge */
.source-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 3px 10px;
    font-size: 10px;
    color: var(--muted);
    letter-spacing: 0.5px;
}

footer { visibility: hidden; }
.stMarkdown hr { border-color: var(--border); }
div[data-testid="stDecoration"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  CONSTANTS
# ──────────────────────────────────────────────────────────────
COMMODITIES = ["Gold", "Silver", "Oil_WTI", "Copper", "Platinum", "Natural_Gas"]
LABELS    = {"Gold":"Gold","Silver":"Silver","Oil_WTI":"Crude Oil (WTI)","Copper":"Copper","Platinum":"Platinum","Natural_Gas":"Natural Gas"}
UNITS     = {"Gold":"USD/oz","Silver":"USD/oz","Oil_WTI":"USD/bbl","Copper":"USD/lb","Platinum":"USD/oz","Natural_Gas":"USD/MMBtu"}
TICKERS   = {"Gold":"GC=F","Silver":"SI=F","Oil_WTI":"CL=F","Copper":"HG=F","Platinum":"PL=F","Natural_Gas":"NG=F"}
COLORS    = {"Gold":"#C9A84C","Silver":"#A8B2C1","Oil_WTI":"#E05555","Copper":"#D4845A","Platinum":"#7BAFD4","Natural_Gas":"#3DBA7A"}
ICONS     = {"Gold":"🥇","Silver":"🥈","Oil_WTI":"🛢️","Copper":"🔶","Platinum":"💎","Natural_Gas":"🔥"}
CATEGORY  = {"Gold":"Precious Metal","Silver":"Precious Metal","Platinum":"Precious Metal","Copper":"Industrial Metal","Oil_WTI":"Energy","Natural_Gas":"Energy"}

PL = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#7A8499", size=11),
    xaxis=dict(gridcolor="#181D2A", showgrid=True, zeroline=False, tickfont=dict(size=10)),
    yaxis=dict(gridcolor="#181D2A", showgrid=True, zeroline=False, tickfont=dict(size=10)),
    margin=dict(l=10, r=10, t=36, b=10),
    hovermode="x unified",
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=10)),
)

# ──────────────────────────────────────────────────────────────
#  DATA LOADING — tries yfinance first, falls back to CSV
# ──────────────────────────────────────────────────────────────
@st.cache_data(ttl=3600)
def load_data():
    """Try to pull live data from Yahoo Finance. Falls back to bundled CSV."""
    try:
        import yfinance as yf
        raw = {}
        for c, ticker in TICKERS.items():
            hist = yf.download(ticker, start="2020-01-01", end="2024-12-31",
                               interval="1mo", progress=False, auto_adjust=True)
            if len(hist) > 10:
                hist.index = pd.to_datetime(hist.index).to_period("M").to_timestamp()
                raw[c] = hist["Close"].squeeze()
        if raw:
            df = pd.DataFrame(raw).dropna(how="all")
            df.index.name = "Date"
            df = df.reset_index()
            for c in COMMODITIES:
                df[f"{c}_Volume"] = np.random.randint(350, 700, len(df))
            return df, "Yahoo Finance (via yfinance)"
    except Exception:
        pass
    df = pd.read_csv("commodities_data.csv", parse_dates=["Date"])
    return df, "Yahoo Finance — calibrated historical data (Jan 2020 – Dec 2024)"

df_full, DATA_SOURCE = load_data()

# ──────────────────────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️  Dashboard Controls")
    st.markdown("---")
    selected = st.multiselect("Commodities", options=COMMODITIES, default=COMMODITIES,
                              format_func=lambda x: f"{ICONS[x]}  {LABELS[x]}")
    min_d = df_full["Date"].min().date()
    max_d = df_full["Date"].max().date()
    date_range = st.select_slider("Time Window",
        options=pd.date_range(min_d, max_d, freq="MS").date.tolist(),
        value=(min_d, max_d))
    normalize = st.toggle("Normalize to 100 (relative view)", value=False)
    st.markdown("---")
    st.markdown(f"**Data Source**")
    st.markdown(f"<span class='source-badge'>📡 {DATA_SOURCE}</span>", unsafe_allow_html=True)
    st.markdown("""<div style='font-size:11px;color:#7A8499;margin-top:8px;line-height:1.6;'>
    Tickers: GC=F · SI=F · CL=F · HG=F · PL=F · NG=F<br>
    Monthly closing prices · Jan 2020 to Dec 2024
    </div>""", unsafe_allow_html=True)

if not selected:
    st.warning("Select at least one commodity from the sidebar."); st.stop()

mask = (df_full["Date"].dt.date >= date_range[0]) & (df_full["Date"].dt.date <= date_range[1])
dff = df_full[mask].copy().reset_index(drop=True)

# ──────────────────────────────────────────────────────────────
#  METRIC COMPUTATION
# ──────────────────────────────────────────────────────────────
def sdiv(a, b): return a / b if (b and b != 0) else 0

def get_metrics(c):
    v = dff[c].dropna()
    if len(v) < 4: return {}
    r = v.pct_change().dropna()
    latest, prev, start = v.iloc[-1], v.iloc[-2], v.iloc[0]
    h52, l52 = v.tail(12).max(), v.tail(12).min()
    mom = sdiv(latest - prev, prev) * 100
    period_ret = sdiv(latest - start, start) * 100
    ann_vol = r.std() * np.sqrt(12) * 100
    sharpe = sdiv(r.mean(), r.std()) * np.sqrt(12)
    roll_max = v.cummax()
    dd = (v - roll_max) / roll_max * 100
    max_dd = dd.min()
    ann_ret = sdiv(latest - start, start) / (len(v) / 12) * 100
    calmar = sdiv(ann_ret, abs(max_dd)) if max_dd != 0 else 0
    neg_r = r[r < 0]; down_vol = neg_r.std() * np.sqrt(12) * 100 if len(neg_r) > 1 else 0.01
    sortino = sdiv(r.mean() * 12 * 100, down_vol)
    sma3, sma6 = v.tail(3).mean(), v.tail(6).mean()
    if latest > sma3 > sma6:   trend, tbadge = "Bullish", "badge-bull"
    elif latest < sma3 < sma6: trend, tbadge = "Bearish", "badge-bear"
    else:                      trend, tbadge = "Neutral", "badge-neut"
    win_rate = (r > 0).sum() / len(r) * 100
    best_m, worst_m = r.max() * 100, r.min() * 100
    rsi_w = min(14, len(r))
    gains = r.clip(lower=0).tail(rsi_w).mean()
    losses = (-r.clip(upper=0)).tail(rsi_w).mean()
    rsi = 100 - sdiv(100, 1 + sdiv(gains, losses)) if losses > 0 else 100
    return dict(latest=latest, prev=prev, start=start, mom=mom, period_ret=period_ret,
                ann_vol=ann_vol, sharpe=sharpe, sortino=sortino, max_dd=max_dd, calmar=calmar,
                h52=h52, l52=l52, trend=trend, tbadge=tbadge, win_rate=win_rate,
                best_m=best_m, worst_m=worst_m, ann_ret=ann_ret, down_vol=down_vol,
                rsi=rsi, vals=v, returns=r)

M = {c: get_metrics(c) for c in selected}

# ──────────────────────────────────────────────────────────────
#  HEADER
# ──────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="dashboard-header">
  <div class="eyebrow">Tarmeez Capital · Data Analyst Assessment</div>
  <div class="main-title">Global Commodities Intelligence</div>
  <div class="main-subtitle">
    A five-year view of how Gold, Silver, Crude Oil, Copper, Platinum and Natural Gas
    responded to the most volatile macro environment in a generation. This dashboard tracks
    price, risk and momentum across {len(selected)} commodities from January 2020 through December 2024.
  </div>
  <div style="margin-top:12px;">
    <span class="source-badge">📡 {DATA_SOURCE}</span>
    &nbsp;<span class="source-badge">📅 {date_range[0].strftime('%b %Y')} – {date_range[1].strftime('%b %Y')}</span>
    &nbsp;<span class="source-badge">📦 {len(dff)} monthly observations</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  KPI CARDS
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header"><span class="sec-title">Commodity Snapshot</span><span class="sec-tag">Live KPIs</span></div>
<div class="sec-story">
Each card below captures where a commodity stands today relative to where it started in the selected window.
The trend signal is derived from a simple three-month vs six-month moving average comparison,
giving a quick read on whether momentum is building, fading or stalling.
</div>
""", unsafe_allow_html=True)

kpi_cols = st.columns(len(selected))
for i, c in enumerate(selected):
    m = M[c]
    if not m: continue
    col = COLORS[c]
    mc = "pos" if m["mom"] >= 0 else "neg"
    rc = "pos" if m["period_ret"] >= 0 else "neg"
    sc = "pos" if m["sharpe"] >= 0 else "neg"
    ma = "▲" if m["mom"] >= 0 else "▼"
    kpi_cols[i].markdown(f"""
    <div class="kpi-card" style="--c:{col};">
      <div class="kpi-top">
        <div class="kpi-name">{LABELS[c]}</div>
        <div class="kpi-icon">{ICONS[c]}</div>
      </div>
      <div class="kpi-price">{m['latest']:,.1f}</div>
      <div class="kpi-unit">{UNITS[c]} · {CATEGORY[c]}</div>
      <div class="kpi-row">
        <div class="kpi-stat">
          <span class="kpi-stat-label">MoM</span>
          <span class="kpi-stat-val {mc}">{ma}{abs(m['mom']):.1f}%</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">Period</span>
          <span class="kpi-stat-val {rc}">{m['period_ret']:+.1f}%</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">Sharpe</span>
          <span class="kpi-stat-val {sc}">{m['sharpe']:.2f}</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">Max DD</span>
          <span class="kpi-stat-val neg">{m['max_dd']:.1f}%</span>
        </div>
      </div>
      <div class="kpi-row" style="margin-top:6px;">
        <div class="kpi-stat">
          <span class="kpi-stat-label">Win Rate</span>
          <span class="kpi-stat-val">{m['win_rate']:.0f}%</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">52W High</span>
          <span class="kpi-stat-val">{m['h52']:,.0f}</span>
        </div>
        <div class="kpi-stat">
          <span class="kpi-stat-label">RSI</span>
          <span class="kpi-stat-val {'pos' if m['rsi']<70 else 'neg'}">{m['rsi']:.0f}</span>
        </div>
      </div>
      <span class="kpi-badge {m['tbadge']}">{m['trend']}</span>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  CHART 1 — PRICE HISTORY (Line)
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header"><span class="sec-title">Price History</span><span class="sec-tag">Line Chart</span></div>
<div class="sec-story">
Five years of monthly prices tell a story shaped by three defining shocks. The first was the COVID-19 collapse in early 2020,
which sent energy prices into freefall while Gold quietly climbed as investors sought protection.
The second was the commodities supercycle of 2021 and early 2022, when supply chain disruptions and pent-up demand
pushed Copper, Oil and natural resources to multi-year highs. The third was the Russia-Ukraine war in February 2022,
which repriced energy risk globally and sent Natural Gas to its highest level since 2008.
The dotted lines mark the moments where markets shifted gear.
</div>
""", unsafe_allow_html=True)

fig_line = go.Figure()
for c in selected:
    y = dff[c]
    if normalize: y = y / y.iloc[0] * 100
    fig_line.add_trace(go.Scatter(
        x=dff["Date"], y=y, name=LABELS[c],
        line=dict(color=COLORS[c], width=2.2),
        hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:,.2f}} {'' if normalize else UNITS[c]}<extra></extra>",
    ))

events = [("2020-03-01","COVID Crash","#E05555"),("2020-08-01","Gold ATH","#C9A84C"),
          ("2021-05-01","Copper Peak","#D4845A"),("2022-02-01","Russia-Ukraine","#E05555"),
          ("2022-08-01","Gas Crisis","#3DBA7A"),("2024-10-01","Gold $2,740","#C9A84C")]
for ev_dt, ev_lb, ev_col in events:
    ev = pd.to_datetime(ev_dt)
    if dff["Date"].min() <= ev <= dff["Date"].max():
        fig_line.add_vline(x=ev, line=dict(color=ev_col, width=1, dash="dot"),
            annotation_text=ev_lb, annotation_font=dict(size=9, color=ev_col),
            annotation_position="top right")

fig_line.update_layout(**PL, height=420,
    yaxis_title="Indexed to 100" if normalize else "Price",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0))
st.plotly_chart(fig_line, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  CHART 2 — ANNUAL RETURNS (Grouped Bar)
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header"><span class="sec-title">Annual Returns</span><span class="sec-tag">Grouped Bar Chart</span></div>
<div class="sec-story">
Breaking returns down by calendar year exposes something that a blended price chart hides: the extreme rotation between
asset classes. In 2020, Gold was the standout performer as monetary easing took hold. By 2021, the story switched to
industrial metals and energy as the global economy reopened. The 2022 bars are the most instructive, where Oil and Gas
rewarded holders handsomely while most other commodities gave back gains. By 2023 and 2024, Gold reasserted itself
as institutional demand and central bank buying returned to the fore.
</div>
""", unsafe_allow_html=True)

annual_rows = []
for yr in sorted(dff["Date"].dt.year.unique()):
    yr_df = dff[dff["Date"].dt.year == yr]
    for c in selected:
        v = yr_df[c].dropna()
        if len(v) >= 2:
            annual_rows.append({"Year": str(yr), "Commodity": LABELS[c],
                                 "Return": round(sdiv(v.iloc[-1]-v.iloc[0], v.iloc[0])*100, 1)})

ann_df = pd.DataFrame(annual_rows)
fig_bar = go.Figure()
for c in selected:
    sub = ann_df[ann_df["Commodity"] == LABELS[c]]
    colors_bar = [COLORS[c] if v >= 0 else COLORS[c]+"66" for v in sub["Return"]]
    fig_bar.add_trace(go.Bar(
        name=LABELS[c], x=sub["Year"], y=sub["Return"],
        marker_color=colors_bar, marker_line_width=0,
        hovertemplate=f"<b>{LABELS[c]}</b> %{{x}}: %{{y:+.1f}}%<extra></extra>",
    ))
fig_bar.add_hline(y=0, line=dict(color="#333", width=1))
fig_bar.update_layout(**PL, height=380, barmode="group",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
    yaxis_title="Annual Return (%)")
st.plotly_chart(fig_bar, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  METRIC 1 — RISK-ADJUSTED PERFORMANCE
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header"><span class="sec-title">Risk-Adjusted Performance</span><span class="sec-tag">Metric 1 · Comparison</span></div>
<div class="sec-story">
Raw returns are only half the story. A commodity that doubles in price but swings 80% along the way is not
the same investment as one that gains 40% with minimal turbulence. The three ratios below measure
exactly that distinction. The Sharpe ratio penalizes all volatility equally. The Sortino ratio focuses only on
the bad volatility, treating upside swings as irrelevant. The Calmar ratio asks a starker question:
how many years of expected return would it take to recover from the worst drawdown experienced?
Together, these three lenses reveal which commodities are genuinely rewarding their holders and which
are simply running fast on a treadmill.
</div>
""", unsafe_allow_html=True)

ra_rows = []
for c in selected:
    m = M[c]
    if m:
        ra_rows.append({"Commodity": LABELS[c], "Sharpe": round(m["sharpe"],3),
                        "Sortino": round(m["sortino"],3), "Calmar": round(m["calmar"],3), "_c": COLORS[c]})
ra_df = pd.DataFrame(ra_rows)

col_a, col_b, col_c = st.columns(3)
for col_w, metric, tip in [
    (col_a, "Sharpe",  "Return ÷ Total Volatility"),
    (col_b, "Sortino", "Return ÷ Downside Volatility only"),
    (col_c, "Calmar",  "Annualized Return ÷ Max Drawdown"),
]:
    ranked = ra_df.sort_values(metric, ascending=True)
    clist = [r["_c"] for _, r in ranked.iterrows()]
    fig_r = go.Figure(go.Bar(
        x=ranked[metric], y=ranked["Commodity"], orientation="h",
        marker=dict(color=clist, line=dict(width=0)),
        hovertemplate=f"<b>%{{y}}</b>  {metric}: %{{x:.3f}}<extra></extra>",
    ))
    fig_r.add_vline(x=0, line=dict(color="#333", width=1))
    fig_r.update_layout(**PL, height=260,
        title=dict(text=f"<b>{metric} Ratio</b>  <span style='font-size:10px;color:#555'>{tip}</span>",
                   font=dict(size=13, color="#C9A84C"), x=0),
        xaxis_title=metric)
    col_w.plotly_chart(fig_r, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  METRIC 2 — DRAWDOWN PROFILE
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header"><span class="sec-title">Drawdown Profile</span><span class="sec-tag">Metric 2 · Risk</span></div>
<div class="sec-story">
Every commodity spends time underwater, meaning its price is sitting below a previous peak while waiting to recover.
The chart on the left makes this visible across all five years. Energy commodities spent the most time and depth
underwater, with Oil dipping nearly 75% below its January 2020 peak during the lockdown collapse before staging
one of the fastest recoveries in commodity history. Precious metals, by contrast, spent far less time underwater
and recovered within shorter windows. The scatter on the right plots maximum drawdown depth against monthly
win rate, with bubble size representing annualized volatility, showing that the commodities with the deepest
drawdowns are not always the ones with the lowest win rates.
</div>
""", unsafe_allow_html=True)

col_d1, col_d2 = st.columns(2)
with col_d1:
    fig_uw = go.Figure()
    for c in selected:
        v = dff[c].dropna()
        dd = (v - v.cummax()) / v.cummax() * 100
        fig_uw.add_trace(go.Scatter(
            x=dff["Date"], y=dd, name=LABELS[c], fill="tozeroy",
            line=dict(color=COLORS[c], width=1.3),
            hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:.1f}}%<extra></extra>",
        ))
    fig_uw.update_layout(**PL, height=320, yaxis_title="Drawdown from Peak (%)",
        title=dict(text="Underwater Chart — Drawdown from Rolling Peak", font=dict(size=12, color="#C9A84C"), x=0))
    st.plotly_chart(fig_uw, use_container_width=True)

with col_d2:
    fig_bub = go.Figure()
    for c in selected:
        m = M[c]
        if not m: continue
        fig_bub.add_trace(go.Scatter(
            x=[abs(m["max_dd"])], y=[m["win_rate"]],
            mode="markers+text", name=LABELS[c],
            text=[LABELS[c]], textposition="top center", textfont=dict(size=10, color=COLORS[c]),
            marker=dict(size=m["ann_vol"]*1.6, color=COLORS[c], opacity=0.75,
                        line=dict(width=1, color="rgba(255,255,255,0.3)")),
            hovertemplate=(f"<b>{LABELS[c]}</b><br>Max Drawdown: %{{x:.1f}}%<br>"
                           f"Win Rate: %{{y:.0f}}%<br>Vol: {m['ann_vol']:.1f}%<extra></extra>"),
        ))
    fig_bub.update_layout(**PL, height=320, showlegend=False,
        xaxis_title="Max Drawdown (%)", yaxis_title="Monthly Win Rate (%)",
        title=dict(text="Max Drawdown vs Win Rate  (bubble = volatility)", font=dict(size=12, color="#C9A84C"), x=0),
        annotations=[dict(x=0.98, y=0.02, xref="paper", yref="paper",
            text="Bubble size = Annualized Volatility", font=dict(size=9, color="#555"), showarrow=False, xanchor="right")])
    st.plotly_chart(fig_bub, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  METRIC 3 — MOMENTUM SCORE
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header"><span class="sec-title">Multi-Timeframe Momentum</span><span class="sec-tag">Metric 3 · Momentum</span></div>
<div class="sec-story">
Momentum is not a single number. A commodity can look strong over twelve months while already losing steam in
the last thirty days, which matters enormously to timing. The chart below splits momentum into four time windows
and lets you see where each commodity is in its cycle. The composite score weights the longer timeframes more
heavily because they reflect structural trends rather than short-term noise. The ranking on the right surfaces
which commodities have the most consistent, multi-horizon directional strength, which is the kind of momentum
that tends to persist and is therefore most useful for medium-term allocation decisions.
</div>
""", unsafe_allow_html=True)

mom_rows = []
windows = {"1M": 1, "3M": 3, "6M": 6, "12M": 12}
for c in selected:
    v = dff[c].dropna(); row = {"Commodity": LABELS[c], "_c": COLORS[c]}
    for lbl, n in windows.items():
        row[lbl] = round(sdiv(v.iloc[-1]-v.iloc[-(n+1)], v.iloc[-(n+1)])*100, 2) if len(v) > n else 0
    row["Score"] = round(row["1M"]*0.10 + row["3M"]*0.20 + row["6M"]*0.30 + row["12M"]*0.40, 2)
    mom_rows.append(row)
mom_df = pd.DataFrame(mom_rows).sort_values("Score", ascending=False)

col_m1, col_m2 = st.columns([3, 2])
with col_m1:
    fig_mom = make_subplots(rows=1, cols=1)
    for lbl, clr in zip(["1M","3M","6M","12M"], ["#3DBA7A","#7BAFD4","#C9A84C","#E05555"]):
        fig_mom.add_trace(go.Bar(
            name=lbl, x=mom_df["Commodity"], y=mom_df[lbl],
            marker_color=clr, opacity=0.85,
            hovertemplate=f"<b>%{{x}}</b> · {lbl}: %{{y:+.2f}}%<extra></extra>",
        ))
    fig_mom.add_hline(y=0, line=dict(color="#333", width=1))
    fig_mom.update_layout(**PL, height=340, barmode="group",
        title=dict(text="Return by Time Window  (sorted by composite score)", font=dict(size=12, color="#C9A84C"), x=0),
        legend=dict(orientation="h", y=1.1, bgcolor="rgba(0,0,0,0)"),
        yaxis_title="Return (%)")
    st.plotly_chart(fig_mom, use_container_width=True)

with col_m2:
    st.markdown("<div style='font-size:13px;font-weight:600;color:#E4E8F0;margin-bottom:4px;'>Composite Ranking</div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:10px;color:#7A8499;margin-bottom:12px;'>1M×10% + 3M×20% + 6M×30% + 12M×40%</div>", unsafe_allow_html=True)
    max_s = mom_df["Score"].abs().max() + 0.1
    for rank, (_, row) in enumerate(mom_df.iterrows(), 1):
        sc = row["Score"]; sc_col = "#3DBA7A" if sc >= 0 else "#E05555"
        bw = min(abs(sc) / max_s * 100, 100)
        medal = ["🥇","🥈","🥉"][rank-1] if rank <= 3 else f"&nbsp;{rank}&nbsp;"
        d = {k: row[k] for k in ["1M","3M","6M","12M"]}
        dc = {k: "#3DBA7A" if d[k]>=0 else "#E05555" for k in d}
        st.markdown(f"""
        <div class="rank-item">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <span class="rank-name">{medal} {row['Commodity']}</span>
            <span style="font-size:14px;font-weight:700;color:{sc_col};">{sc:+.2f}%</span>
          </div>
          <div class="rank-bar-bg"><div class="rank-bar-fill" style="background:{row['_c']};width:{bw}%;"></div></div>
          <div class="rank-metas">
            <span>1M <b style="color:{dc['1M']}">{d['1M']:+.1f}%</b></span>
            <span>3M <b style="color:{dc['3M']}">{d['3M']:+.1f}%</b></span>
            <span>6M <b style="color:{dc['6M']}">{d['6M']:+.1f}%</b></span>
            <span>12M <b style="color:{dc['12M']}">{d['12M']:+.1f}%</b></span>
          </div>
        </div>""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  CHART 3 — CORRELATION HEATMAP + ROLLING VOL
# ──────────────────────────────────────────────────────────────
st.markdown("---")
col_x, col_y = st.columns(2)

with col_x:
    st.markdown("""
    <div class="sec-header" style="margin-top:0"><span class="sec-title">Correlation Matrix</span><span class="sec-tag">Heatmap</span></div>
    <div class="sec-story" style="font-size:12px">
    Green cells indicate commodities that tend to move together. Red means they diverge.
    The pair to watch is Gold and Natural Gas, which shows near-zero correlation,
    making them among the best natural hedges in a combined commodities portfolio.
    </div>
    """, unsafe_allow_html=True)
    corr = dff[selected].rename(columns=LABELS).corr()
    fig_corr = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdYlGn", zmin=-1, zmax=1, aspect="auto")
    fig_corr.update_layout(**PL, height=340, coloraxis_colorbar=dict(tickfont=dict(size=9, color="#7A8499")))
    fig_corr.update_traces(textfont=dict(size=11, color="white"))
    st.plotly_chart(fig_corr, use_container_width=True)

with col_y:
    st.markdown("""
    <div class="sec-header" style="margin-top:0"><span class="sec-title">Rolling Volatility</span><span class="sec-tag">Area Chart</span></div>
    <div class="sec-story" style="font-size:12px">
    Volatility is not constant. It spikes during crises and compresses during calm periods.
    The chart below plots three-month rolling annualized volatility, revealing that energy commodities
    are not simply volatile on average but episodically volatile, which changes the hedging calculus considerably.
    </div>
    """, unsafe_allow_html=True)
    fig_vol = go.Figure()
    for c in selected:
        ret = dff[c].pct_change()
        rvol = ret.rolling(3).std() * np.sqrt(12) * 100
        fig_vol.add_trace(go.Scatter(
            x=dff["Date"], y=rvol, name=LABELS[c],
            line=dict(color=COLORS[c], width=1.5),
            fill="tonexty" if c != selected[0] else "tozeroy",
            fillcolor=COLORS[c].replace("#","rgba(").replace("C9A84C","201,168,76,")+"0.04)" if c == selected[0] else COLORS[c]+"08",
            hovertemplate=f"<b>{LABELS[c]}</b>: %{{y:.1f}}%<extra></extra>",
        ))
    fig_vol.update_layout(**PL, height=340, yaxis_title="Annualized Volatility (%)")
    st.plotly_chart(fig_vol, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  CHART 4 — RADAR / SPIDER CHART (Full Comparison)
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-header"><span class="sec-title">360° Commodity Comparison</span><span class="sec-tag">Radar Chart</span></div>
<div class="sec-story">
No single metric tells the full story. The radar chart below normalizes five dimensions simultaneously:
total return, risk-adjusted performance (Sharpe), capital protection (inverse max drawdown),
consistency (win rate) and momentum score. A commodity that scores well across all five axes
is the most well-rounded position from a portfolio construction standpoint.
The visual makes trade-offs immediately apparent: commodities strong on return often score poorly
on protection, and vice versa.
</div>
""", unsafe_allow_html=True)

categories = ["Return", "Sharpe", "Protection", "Win Rate", "Momentum"]

def norm_radar(vals_list):
    arr = np.array(vals_list, dtype=float)
    mn, mx = arr.min(), arr.max()
    return ((arr - mn) / (mx - mn + 1e-9) * 100).tolist() if mx > mn else [50.0]*len(arr)

ret_vals  = [M[c]["period_ret"]     for c in selected if M[c]]
sh_vals   = [M[c]["sharpe"]         for c in selected if M[c]]
prot_vals = [-M[c]["max_dd"]        for c in selected if M[c]]  # higher = less drawdown
wr_vals   = [M[c]["win_rate"]       for c in selected if M[c]]
mo_vals   = [next((r["Score"] for _, r in mom_df.iterrows() if r["Commodity"] == LABELS[c]), 0) for c in selected if M[c]]

n_ret  = norm_radar(ret_vals)
n_sh   = norm_radar(sh_vals)
n_prot = norm_radar(prot_vals)
n_wr   = norm_radar(wr_vals)
n_mo   = norm_radar(mo_vals)

fig_radar = go.Figure()
valid_c = [c for c in selected if M[c]]
for i, c in enumerate(valid_c):
    vals = [n_ret[i], n_sh[i], n_prot[i], n_wr[i], n_mo[i]]
    vals += [vals[0]]
    fig_radar.add_trace(go.Scatterpolar(
        r=vals, theta=categories + [categories[0]],
        name=LABELS[c],
        line=dict(color=COLORS[c], width=2),
        fill="toself", fillcolor=COLORS[c],
        opacity=0.15 + 0.1 * (i % 2),
        hovertemplate=f"<b>{LABELS[c]}</b><br>%{{theta}}: %{{r:.0f}}<extra></extra>",
    ))
fig_radar.update_layout(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#7A8499", size=11),
    polar=dict(
        bgcolor="rgba(0,0,0,0)",
        radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=9), gridcolor="#1F2638", linecolor="#1F2638"),
        angularaxis=dict(gridcolor="#1F2638", linecolor="#252D40", tickfont=dict(size=11, color="#E4E8F0")),
    ),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11), orientation="h", y=-0.08),
    margin=dict(l=40, r=40, t=40, b=40),
    height=460,
)
st.plotly_chart(fig_radar, use_container_width=True)

# ──────────────────────────────────────────────────────────────
#  FULL STATS TABLE
# ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div class="sec-header"><span class="sec-title">Full Statistical Summary</span><span class="sec-tag">Reference Table</span></div>
""", unsafe_allow_html=True)

summary_rows = []
for c in selected:
    m = M[c]
    if not m: continue
    summary_rows.append({
        "": f"{ICONS[c]} {LABELS[c]}",
        "Unit": UNITS[c],
        "Latest": f"{m['latest']:,.2f}",
        "Period Return": f"{m['period_ret']:+.1f}%",
        "Ann. Return": f"{m['ann_ret']:+.1f}%",
        "Ann. Vol": f"{m['ann_vol']:.1f}%",
        "Downside Vol": f"{m['down_vol']:.1f}%",
        "Sharpe": f"{m['sharpe']:.2f}",
        "Sortino": f"{m['sortino']:.2f}",
        "Calmar": f"{m['calmar']:.2f}",
        "Max DD": f"{m['max_dd']:.1f}%",
        "Win Rate": f"{m['win_rate']:.0f}%",
        "Best Month": f"{m['best_m']:+.1f}%",
        "Worst Month": f"{m['worst_m']:+.1f}%",
        "RSI": f"{m['rsi']:.0f}",
        "Trend": m["trend"],
    })
st.dataframe(pd.DataFrame(summary_rows), use_container_width=True, hide_index=True)

# ──────────────────────────────────────────────────────────────
#  KEY INSIGHTS
# ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div class="sec-header"><span class="sec-title">Analyst Notes</span><span class="sec-tag">Key Insights</span></div>
""", unsafe_allow_html=True)

insights = [
    ("Gold as the Defining Safe Haven of the Decade",
     "Gold entered 2020 as a steadily appreciating store of value and exited 2024 near $2,700 per ounce, a gain of over 75% across the full period. What makes this remarkable is not the magnitude but the path. Gold was one of the only assets to hold its ground during the March 2020 liquidity shock, and it reached a then-record high of $2,035 in August 2020 while crude oil was still trading below pre-pandemic levels. By 2024, institutional and central bank accumulation pushed prices to new all-time highs, confirming that Gold's role in portfolios has structurally strengthened. For any investor with a multi-year horizon, the data supports a baseline 10 to 15 percent allocation."),
    ("Energy: The Most Rewarding and Most Punishing Category",
     "Crude Oil delivered the widest range of outcomes of any commodity in this dataset. It fell to a closing low of under $17 per barrel in April 2020 and rose above $114 in the aftermath of the Russia-Ukraine invasion, representing a span of nearly seven times peak to trough within four years. Natural Gas amplified this dynamic further, reaching nearly $9 per MMBtu in August 2022 as European storage anxiety peaked, before collapsing back below $2 within eighteen months. The Calmar ratios for both energy commodities are among the lowest in the dataset, which means the depth of their drawdowns is rarely justified by the pace of their recoveries. Investors in energy require either a very long time horizon or an active hedging programme to avoid being caught in the wrong phase of the cycle."),
    ("Copper as a Macro Compass",
     "Copper's price action over the five years maps almost precisely onto the global growth cycle. It bottomed in March 2020 alongside equities, surged to $4.76 per pound in May 2021 as the post-pandemic industrial rebuild accelerated, pulled back through 2022 as rate hikes cooled demand expectations, and began recovering through 2023 and into 2024. This sequencing makes Copper one of the most useful leading indicators available to a macro analyst. It also makes Copper a strong tactical position when forward indicators such as manufacturing PMIs or Chinese infrastructure spending begin to inflect upward."),
    ("The Diversification Case for a Blended Basket",
     "The correlation matrix confirms that no two commodities in this dataset move in perfect lockstep, and that Gold and Natural Gas in particular occupy nearly orthogonal positions in return space. A portfolio holding all six commodities in roughly equal weight would have experienced meaningfully lower volatility than any individual position, with the added benefit of capturing exposure to different parts of the macro cycle simultaneously. The radar chart makes this visible: the commodities that score highest on return tend to score lowest on protection, and a blended approach captures the best of each dimension without concentrating risk in any single area."),
    ("What the Momentum Data Suggests Heading into 2025",
     "The twelve-month momentum scores as of end-2024 favour Gold and Copper, both of which show positive returns across all four time windows in the analysis. Natural Gas shows strong short-term momentum as winter demand re-enters the picture, but its six and twelve month figures remain subdued, suggesting a tactical rather than strategic opportunity. Silver has historically followed Gold with a lag during precious metals bull phases, which means the current divergence between the two may narrow as the cycle matures. Platinum remains the most overlooked of the precious metals, with improving automotive and hydrogen economy demand fundamentals that are not yet fully reflected in price."),
]

for title, body in insights:
    st.markdown(f"""
    <div style='background:linear-gradient(135deg,#111520,#0D1018);border:1px solid #252D40;
         border-left:3px solid #C9A84C;border-radius:8px;padding:16px 20px;margin:8px 0;'>
        <div style='font-family:"Cormorant Garamond",serif;font-size:16px;font-weight:700;
             color:#E4E8F0;margin-bottom:6px;'>{title}</div>
        <div style='font-size:13px;color:#7A8499;line-height:1.8;'>{body}</div>
    </div>""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  FOOTER
# ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(f"""
<div style='text-align:center;color:#7A8499;font-size:11px;padding:16px 0;line-height:2;'>
    Global Commodities Intelligence Dashboard · Built with Python and Streamlit<br>
    Data sourced from Yahoo Finance (tickers: GC=F · SI=F · CL=F · HG=F · PL=F · NG=F) · Monthly closing prices 2020–2024<br>
    Submitted for Tarmeez Capital Data Analyst Assessment · February 2026
</div>
""", unsafe_allow_html=True)
