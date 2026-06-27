import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ── Konfigurasi halaman ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="Dashboard Penjualan – Warung Makan Nusantara",
    page_icon="🍜",
    layout="wide",
)

# ── CSS kustom ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #7c3aed 0%, #db2777 100%);
        border-radius: 14px;
        padding: 18px 20px;
        color: white;
        text-align: center;
        margin-bottom: 8px;
    }
    .metric-card.green  { background: linear-gradient(135deg, #059669, #10b981); }
    .metric-card.amber  { background: linear-gradient(135deg, #d97706, #f59e0b); }
    .metric-card.blue   { background: linear-gradient(135deg, #0891b2, #06b6d4); }
    .metric-card.red    { background: linear-gradient(135deg, #dc2626, #f87171); }
    .metric-label { font-size: 0.78rem; opacity: 0.9; margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.5px; }
    .metric-value { font-size: 1.4rem; font-weight: 700; }
    .section-title {
        font-size: 1rem;
        font-weight: 600;
        color: #7c3aed;
        border-left: 4px solid #db2777;
        padding-left: 10px;
        margin: 1.2rem 0 0.8rem;
    }
    div[data-testid="stMetric"] {
        background: var(--background-color);
        border: 1px solid rgba(124,58,237,0.2);
        border-radius: 12px;
        padding: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ── Data ──────────────────────────────────────────────────────────────────────
HARGA = {
    "Nasi Goreng": 20000,
    "Mie Ayam":    18000,
    "Soto Ayam":   17000,
    "Bakso":       15000,
    "Gado-Gado":   16000,
    "Es Teh":       5000,
}

RAW_DATA = [
    ("01-06-2025","Minggu",32,26,42,40,39,33),
    ("02-06-2025","Senin", 38,18,36,38,43,32),
    ("03-06-2025","Selasa",17,33,28,16,15,17),
    ("04-06-2025","Rabu",  21,22,31,34,15,32),
    ("05-06-2025","Kamis", 21,37,35,37,32,28),
    ("06-06-2025","Jumat", 22,29,33,23,40,42),
    ("07-06-2025","Sabtu", 25,35,52,46,42,34),
    ("08-06-2025","Minggu",38,46,31,30,49,31),
    ("09-06-2025","Senin", 26,42,26,34,23,40),
    ("10-06-2025","Selasa",16,38,29,32,18,44),
    ("11-06-2025","Rabu",  27,17,32,24,41,35),
    ("12-06-2025","Kamis", 34,43,42,26,33,21),
    ("13-06-2025","Jumat", 37,17,16,36,22,39),
    ("14-06-2025","Sabtu", 43,30,39,31,49,42),
    ("15-06-2025","Minggu",54,48,35,48,47,38),
    ("16-06-2025","Senin", 36,23,37,44,36,35),
    ("17-06-2025","Selasa",17,34,35,20,32,38),
    ("18-06-2025","Rabu",  22,20,29,27,23,44),
    ("19-06-2025","Kamis", 35,37,32,22,36,25),
    ("20-06-2025","Jumat", 41,39,39,16,22,41),
    ("21-06-2025","Sabtu", 27,45,50,42,29,38),
    ("22-06-2025","Minggu",45,38,56,50,54,34),
    ("23-06-2025","Senin", 23,19,22,38,32,32),
    ("24-06-2025","Selasa",23,38,33,28,43,33),
    ("25-06-2025","Rabu",  27,26,22,19,31,30),
    ("26-06-2025","Kamis", 17,39,16,42,18,19),
    ("27-06-2025","Jumat", 35,20,40,36,28,34),
    ("28-06-2025","Sabtu", 29,49,49,54,58,41),
    ("29-06-2025","Minggu",60,25,32,59,42,46),
    ("30-06-2025","Senin", 18,24,28,20,29,15),
]

MENU_COLS = list(HARGA.keys())
COLORS    = ["#7c3aed","#db2777","#059669","#d97706","#0891b2","#dc2626"]

@st.cache_data
def load_data():
    df = pd.DataFrame(RAW_DATA, columns=["Tanggal","Hari"] + MENU_COLS)
    df["Tanggal"] = pd.to_datetime(df["Tanggal"], format="%d-%m-%Y")
    df["Total Unit"] = df[MENU_COLS].sum(axis=1)
    df["Total Pendapatan"] = sum(df[m] * h for m, h in HARGA.items())
    df["Tipe Hari"] = df["Hari"].apply(
        lambda h: "Weekend" if h in ("Sabtu","Minggu") else "Weekday"
    )
    return df

df = load_data()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#7c3aed,#db2777,#f59e0b);
            border-radius:16px;padding:1.5rem 2rem;color:#fff;margin-bottom:1.5rem">
  <h1 style="margin:0;font-size:1.8rem">🍜 Dashboard Penjualan</h1>
  <p style="margin:4px 0 0;opacity:.85">Warung Makan Nusantara · Juni 2025</p>
</div>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Filter")

    tipe_hari = st.multiselect(
        "Tipe Hari",
        options=["Weekday","Weekend"],
        default=["Weekday","Weekend"],
    )
    menu_filter = st.multiselect(
        "Tampilkan Menu",
        options=MENU_COLS,
        default=MENU_COLS,
    )
    tgl_range = st.date_input(
        "Rentang Tanggal",
        value=(df["Tanggal"].min().date(), df["Tanggal"].max().date()),
        min_value=df["Tanggal"].min().date(),
        max_value=df["Tanggal"].max().date(),
    )

    st.divider()
    st.markdown("**Harga Satuan**")
    for m, h in HARGA.items():
        st.caption(f"{m}: Rp {h:,}")

# ── Filter data ───────────────────────────────────────────────────────────────
if len(tgl_range) == 2:
    s, e = pd.Timestamp(tgl_range[0]), pd.Timestamp(tgl_range[1])
else:
    s, e = df["Tanggal"].min(), df["Tanggal"].max()

if not menu_filter:
    menu_filter = MENU_COLS

fdf = df[
    df["Tipe Hari"].isin(tipe_hari) &
    df["Tanggal"].between(s, e)
].copy()

# ── KPI ───────────────────────────────────────────────────────────────────────
total_pend   = fdf["Total Pendapatan"].sum()
total_unit   = int(fdf[menu_filter].sum().sum())
rata_harian  = fdf["Total Pendapatan"].mean()
hari_terbaik = fdf.loc[fdf["Total Pendapatan"].idxmax(), "Tanggal"].strftime("%d %b")
menu_terlaris = fdf[menu_filter].sum().idxmax()

c1,c2,c3,c4,c5 = st.columns(5)
c1.markdown(f'<div class="metric-card"><div class="metric-label">💰 Total Pendapatan</div><div class="metric-value">Rp {total_pend:,.0f}</div></div>', unsafe_allow_html=True)
c2.markdown(f'<div class="metric-card blue"><div class="metric-label">🍽️ Total Unit</div><div class="metric-value">{total_unit:,}</div></div>', unsafe_allow_html=True)
c3.markdown(f'<div class="metric-card green"><div class="metric-label">📊 Rata-rata/Hari</div><div class="metric-value">Rp {rata_harian:,.0f}</div></div>', unsafe_allow_html=True)
c4.markdown(f'<div class="metric-card amber"><div class="metric-label">🏆 Hari Terbaik</div><div class="metric-value">{hari_terbaik}</div></div>', unsafe_allow_html=True)
c5.markdown(f'<div class="metric-card red"><div class="metric-label">⭐ Menu Terlaris</div><div class="metric-value">{menu_terlaris}</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Baris 1: Tren & Pie ───────────────────────────────────────────────────────
col_l, col_r = st.columns([2,1])

with col_l:
    st.markdown('<div class="section-title">📈 Tren Pendapatan Harian</div>', unsafe_allow_html=True)
    fig = px.area(
        fdf, x="Tanggal", y="Total Pendapatan", color="Tipe Hari",
        color_discrete_map={"Weekday":"#7c3aed","Weekend":"#db2777"},
        markers=True,
        labels={"Total Pendapatan":"Pendapatan (Rp)","Tanggal":""},
    )
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        yaxis_tickformat=",.0f", legend_title_text="",
        hovermode="x unified", margin=dict(t=10,b=10),
        legend=dict(orientation="h", y=1.1),
    )
    st.plotly_chart(fig, use_container_width=True)

with col_r:
    st.markdown('<div class="section-title">🥧 Porsi per Menu</div>', unsafe_allow_html=True)
    pie_vals = pd.Series({m: fdf[m].sum() * HARGA[m] for m in menu_filter})
    fig2 = px.pie(
        values=pie_vals.values, names=pie_vals.index,
        hole=0.5, color_discrete_sequence=COLORS,
    )
    fig2.update_layout(margin=dict(t=10,b=10), showlegend=True,
                       legend=dict(orientation="v", font=dict(size=10)))
    fig2.update_traces(textposition="inside", textinfo="percent+label", textfont_size=10)
    st.plotly_chart(fig2, use_container_width=True)

# ── Baris 2: Bar & Heatmap ────────────────────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.markdown('<div class="section-title">🍽️ Unit Terjual per Menu</div>', unsafe_allow_html=True)
    unit_menu = fdf[menu_filter].sum().reset_index()
    unit_menu.columns = ["Menu","Total Unit"]
    unit_menu = unit_menu.sort_values("Total Unit", ascending=True)
    fig3 = px.bar(
        unit_menu, x="Total Unit", y="Menu", orientation="h",
        color="Menu", color_discrete_sequence=COLORS,
        text="Total Unit",
    )
    fig3.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        showlegend=False, margin=dict(t=10,b=10),
        yaxis_title="", xaxis_title="Unit Terjual",
    )
    fig3.update_traces(texttemplate="%{text:,}", textposition="outside")
    st.plotly_chart(fig3, use_container_width=True)

with col_b:
    st.markdown('<div class="section-title">🗓️ Pola per Hari dalam Seminggu</div>', unsafe_allow_html=True)
    ORDER = ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
    weekly = fdf.groupby("Hari")[menu_filter].sum()
    weekly = weekly.reindex([d for d in ORDER if d in weekly.index])
    fig4 = px.imshow(
        weekly.T, aspect="auto",
        color_continuous_scale=["#FFFFFF","#e9d5ff","#7c3aed"],
        labels={"x":"Hari","y":"Menu","color":"Unit"},
    )
    fig4.update_layout(margin=dict(t=10,b=10))
    st.plotly_chart(fig4, use_container_width=True)

# ── Stacked area ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">📊 Komposisi Penjualan Harian</div>', unsafe_allow_html=True)
long_df = fdf[["Tanggal"] + menu_filter].melt(id_vars="Tanggal", var_name="Menu", value_name="Unit")
fig5 = px.area(
    long_df, x="Tanggal", y="Unit", color="Menu",
    color_discrete_sequence=COLORS,
)
fig5.update_layout(
    plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
    hovermode="x unified", legend_title_text="",
    margin=dict(t=10,b=10), yaxis_title="Jumlah Unit", xaxis_title="",
)
st.plotly_chart(fig5, use_container_width=True)

# ── Ranking & Tabel ───────────────────────────────────────────────────────────
col_x, col_y = st.columns(2)

with col_x:
    st.markdown('<div class="section-title">🏅 Ranking Menu</div>', unsafe_allow_html=True)
    emojis = ["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣"]
    ring = pd.DataFrame([{
        "Menu": m,
        "Total Unit": int(fdf[m].sum()),
        "Total Pendapatan": int(fdf[m].sum() * HARGA[m]),
    } for m in menu_filter]).sort_values("Total Pendapatan", ascending=False).reset_index(drop=True)
    ring.index = [emojis[i] for i in range(len(ring))]
    ring["Total Pendapatan"] = ring["Total Pendapatan"].apply(lambda x: f"Rp {x:,}")
    ring["Total Unit"] = ring["Total Unit"].apply(lambda x: f"{x:,}")
    st.dataframe(ring, use_container_width=True)

with col_y:
    st.markdown('<div class="section-title">📋 Ringkasan per Menu</div>', unsafe_allow_html=True)
    summ = pd.DataFrame([{
        "Menu": m,
        "Harga (Rp)": f"Rp {HARGA[m]:,}",
        "Unit": f"{int(fdf[m].sum()):,}",
        "Pendapatan": f"Rp {int(fdf[m].sum()*HARGA[m]):,}",
    } for m in menu_filter])
    st.dataframe(summ, use_container_width=True, hide_index=True)

# ── Data mentah ───────────────────────────────────────────────────────────────
with st.expander("🔍 Lihat & Download Data Mentah"):
    show = fdf[["Tanggal","Hari","Tipe Hari"] + menu_filter + ["Total Unit","Total Pendapatan"]].copy()
    show["Tanggal"] = show["Tanggal"].dt.strftime("%d-%m-%Y")
    show["Total Pendapatan"] = show["Total Pendapatan"].apply(lambda x: f"Rp {x:,}")
    st.dataframe(show, use_container_width=True, hide_index=True)

    csv = fdf.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download CSV",
        data=csv,
        file_name="penjualan_juni2025.csv",
        mime="text/csv",
    )

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.caption("© 2025 Warung Makan Nusantara · Dibuat dengan ❤️ menggunakan Streamlit")
