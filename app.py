import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import calendar

st.set_page_config(
    page_title="Dashboard Saham BBCA",
    page_icon="📈",
    layout="wide"
)

# MEMBACA DATASET
df = pd.read_csv("BBCA_clean.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

# JUDUL DAN IDENTITAS
st.title("Dashboard Analisis Saham BBCA")
st.subheader("Analisis Historis Saham Bank Central Asia Tbk.")

st.write(
    "Dashboard ini menyajikan analisis historis saham BBCA "
    "melalui ringkasan statistik dan tujuh visualisasi interaktif "
    "untuk memahami pergerakan harga serta aktivitas perdagangan."
)

st.markdown(
    "**Disusun oleh:** Muhammad Thufail Zakirul Mu'min (23090250046) - Sains Data 3B"
)

# DESKRIPSI DATASET
with st.expander("Deskripsi Dataset", expanded=True):
    st.write(
        "Dataset berisi data historis perdagangan saham "
        "Bank Central Asia Tbk. (BBCA) dengan periode Juli 2019 "
        "hingga Februari 2024. Data mencakup harga pembukaan, "
        "harga tertinggi, harga terendah, harga penutupan, "
        "perubahan harga, volume perdagangan, dan nilai transaksi."
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Jumlah Observasi", f"{len(df):,} Baris")
    col2.metric("Jumlah Variabel", f"{len(df.columns):,} Kolom")
    col3.metric(
        "Periode Pengamatan",
        f"{df['date'].min():%Y}–{df['date'].max():%Y}"
    )

st.markdown("---")

# FILTER DATA
st.sidebar.header("Filter Data")

daftar_tahun = sorted(df["date"].dt.year.unique())

pilihan_tahun = st.sidebar.selectbox(
    "Pilih Tahun",
    ["Semua"] + daftar_tahun
)

daftar_bulan = ["Semua"] + [
    calendar.month_name[i] for i in range(1, 13)
]

pilihan_bulan = st.sidebar.selectbox(
    "Pilih Bulan",
    daftar_bulan
)

df_filter = df.copy()

if pilihan_tahun != "Semua":
    df_filter = df_filter[
        df_filter["date"].dt.year == pilihan_tahun
    ]

if pilihan_bulan != "Semua":
    nomor_bulan = list(calendar.month_name).index(pilihan_bulan)
    df_filter = df_filter[
        df_filter["date"].dt.month == nomor_bulan
    ]

if df_filter.empty:
    st.warning("Tidak terdapat data pada periode yang dipilih.")
    st.stop()

df_filter = df_filter.sort_values("date").reset_index(drop=True)

# RINGKASAN DATA
st.header("Ringkasan Data Saham")

kolom1, kolom2, kolom3, kolom4 = st.columns(4)

kolom1.metric(
    "Jumlah Data",
    f"{len(df_filter):,} Hari"
)

kolom2.metric(
    "Harga Penutupan Terakhir",
    f"Rp {df_filter.iloc[-1]['close']:,.0f}"
)

kolom3.metric(
    "Rata-Rata Harga Penutupan",
    f"Rp {df_filter['close'].mean():,.0f}"
)

kolom4.metric(
    "Total Volume Perdagangan",
    f"{df_filter['volume'].sum() / 1_000_000_000:.2f} Miliar"
)

st.markdown("---")

# 1. LINE CHART
st.header("Visualisasi Data Saham BBCA")

st.subheader("1. Pergerakan Harga Penutupan Saham")

fig1 = px.line(
    df_filter,
    x="date",
    y="close",
    labels={
        "date": "Tanggal",
        "close": "Harga Penutupan (Rp)"
    },
    title="Pergerakan Harga Penutupan Saham BBCA"
)

fig1.update_traces(
    name="Harga Penutupan",
    hovertemplate=
    "Tanggal: %{x|%d-%m-%Y}<br>"
    "Harga: Rp %{y:,.0f}<extra></extra>"
)

fig1.update_layout(
    template="plotly_white",
    xaxis_title="Tanggal",
    yaxis_title="Harga Penutupan (Rp)",
    showlegend=True,
    legend_title="Keterangan"
)

st.plotly_chart(fig1, use_container_width=True)

st.caption(
    "Grafik Pergerakan Harga Penutupan Saham BBCA menunjukkan perubahan harga saham dari Juli 2019 hingga Februari 2024. " \
    "Secara umum, harga saham mengalami kenaikan dan penurunan selama periode tersebut. Terdapat perubahan tingkat harga yang cukup besar sekitar Oktober 2021. " \
    "Hal ini berkaitan dengan kebijakan stock split atau pemecahan saham BBCA dengan rasio 1:5. Kebijakan ini membuat jumlah saham menjadi lima kali lebih banyak, sedangkan harga per lembar saham menjadi sekitar seperlima dari harga sebelumnya. " \
    "Oleh karena itu, penurunan harga yang terlihat pada grafik di sekitar periode tersebut tidak bisa langsung dianggap sebagai penurunan nilai perusahaan. Grafik ini membantu mengamati pergerakan harga saham, tetapi investor tetap perlu mempertimbangkan faktor lain sebelum mengambil keputusan investasi."
)

# 2. BAR CHART
st.subheader("2. Total Volume Perdagangan per Bulan")

volume_bulanan = (
    df_filter.assign(
        month_year=df_filter["date"].dt.to_period("M").astype(str)
    )
    .groupby("month_year", as_index=False)["volume"]
    .sum()
)

fig2 = px.bar(
    volume_bulanan,
    x="month_year",
    y="volume",
    labels={
        "month_year": "Periode Bulan",
        "volume": "Volume Perdagangan (Lembar)"
    },
    title="Total Volume Perdagangan Saham BBCA per Bulan"
)

fig2.update_traces(
    name="Total Volume",
    hovertemplate=
    "Bulan: %{x}<br>"
    "Volume: %{y:,.0f} lembar<extra></extra>"
)

fig2.update_layout(
    template="plotly_white",
    xaxis_title="Periode Bulan",
    yaxis_title="Volume Perdagangan (Lembar)",
    xaxis_tickangle=-45,
    showlegend=True,
    legend_title="Keterangan"
)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    "Grafik Total Volume Perdagangan Saham BBCA per Bulan menggunakan diagram batang (bar chart) untuk menunjukkan jumlah saham yang diperdagangkan setiap bulan. " \
    "Terlihat bahwa volume perdagangan pada 2019 hingga 2021 relatif lebih rendah dibandingkan periode setelahnya. Peningkatan cukup besar mulai terlihat pada akhir 2021 dan berlanjut sepanjang 2022, dengan volume tertinggi mencapai lebih dari 2,5 miliar lembar. " \
    "Salah satu hal yang perlu diperhatikan adalah kebijakan stock split BBCA dengan rasio 1:5 pada Oktober 2021. Kebijakan ini meningkatkan jumlah lembar saham yang beredar sehingga dapat memengaruhi perbandingan volume perdagangan sebelum dan sesudahnya. " \
    "Pada 2023 hingga awal 2024, volume perdagangan masih cukup tinggi meskipun mengalami perubahan setiap bulan."
)

# 3. SCATTER PLOT
st.subheader("3. Hubungan Volume Perdagangan dan Nilai Transaksi")

fig3 = px.scatter(
    df_filter,
    x="volume",
    y="value",
    opacity=0.6,
    labels={
        "volume": "Volume Perdagangan (Lembar)",
        "value": "Nilai Transaksi (Rp)"
    },
    title="Hubungan Volume Perdagangan dan Nilai Transaksi"
)

fig3.update_traces(
    name="Data Perdagangan",
    hovertemplate=
    "Volume: %{x:,.0f} lembar<br>"
    "Nilai Transaksi: Rp %{y:,.0f}<extra></extra>"
)

fig3.update_layout(
    template="plotly_white",
    xaxis_title="Volume Perdagangan (Lembar)",
    yaxis_title="Nilai Transaksi (Rp)",
    showlegend=True,
    legend_title="Keterangan"
)

st.plotly_chart(fig3, use_container_width=True)

st.caption(
    "Grafik Hubungan Volume Perdagangan dan Nilai Transaksi Saham BBCA menggunakan diagram pencar (scatter plot) untuk menunjukkan hubungan antara jumlah saham yang diperdagangkan dan nilai transaksinya. " \
    "Terlihat bahwa semakin besar volume perdagangan, nilai transaksi cenderung semakin tinggi. Sebagian besar titik terkumpul pada area volume dan nilai transaksi yang relatif rendah, sedangkan beberapa titik berada jauh dari kumpulan utama. " \
    "Hal ini menunjukkan adanya hari-hari dengan aktivitas perdagangan yang lebih tinggi dibandingkan biasanya. Terlihat pula dua pola kumpulan titik dengan kemiringan berbeda, yang kemungkinan berkaitan dengan perbedaan harga saham sebelum dan sesudah kebijakan stock split BBCA dengan rasio 1:5 pada Oktober 2021. " \
    "Pola ini membantu memahami hubungan aktivitas perdagangan dengan nilai transaksi serta mengidentifikasi periode perdagangan yang tidak biasa."
)

# 4. BAR CHART
st.subheader("4. Rata-Rata Harga Penutupan per Bulan")

harga_bulanan = (
    df_filter.assign(
        month_year=df_filter["date"].dt.to_period("M").astype(str)
    )
    .groupby("month_year", as_index=False)["close"]
    .mean()
)

fig4 = px.bar(
    harga_bulanan,
    x="month_year",
    y="close",
    labels={
        "month_year": "Periode Bulan",
        "close": "Rata-Rata Harga Penutupan (Rp)"
    },
    title="Rata-Rata Harga Penutupan Saham BBCA per Bulan"
)

fig4.update_traces(
    name="Rata-Rata Harga",
    hovertemplate=
    "Bulan: %{x}<br>"
    "Harga: Rp %{y:,.0f}<extra></extra>"
)

fig4.update_layout(
    template="plotly_white",
    xaxis_title="Periode Bulan",
    yaxis_title="Rata-Rata Harga Penutupan (Rp)",
    xaxis_tickangle=-45,
    showlegend=True,
    legend_title="Keterangan"
)

st.plotly_chart(fig4, use_container_width=True)

st.caption(
    "Grafik Rata-Rata Harga Penutupan Saham BBCA per Bulan menggunakan diagram batang (bar chart) untuk menunjukkan perubahan rata-rata harga penutupan saham setiap bulan. " \
    "Pada periode 2019 hingga sebelum Oktober 2021, rata-rata harga saham berada pada kisaran Rp25.000–Rp35.000. Kemudian, terlihat penurunan harga yang cukup besar pada sekitar Oktober 2021. " \
    "Perubahan ini berkaitan dengan kebijakan stock split BBCA dengan rasio 1:5, yaitu pemecahan satu lembar saham menjadi lima lembar saham. Setelah kebijakan tersebut, rata-rata harga saham berada pada kisaran Rp7.000–Rp9.000. Pada 2022 hingga awal 2024, harga saham cenderung mengalami kenaikan secara bertahap. " \
    "Oleh karena itu, perbandingan harga sebelum dan sesudah stock split perlu dilakukan dengan hati-hati karena jumlah lembar saham dan harga per lembarnya telah berubah."
)

# 5. HISTOGRAM
st.subheader("5. Distribusi Perubahan Harga Saham")

fig5 = px.histogram(
    df_filter,
    x="change",
    nbins=40,
    labels={
        "change": "Perubahan Harga",
        "count": "Frekuensi (Hari)"
    },
    title="Distribusi Perubahan Harga Saham BBCA"
)

fig5.update_traces(
    name="Frekuensi",
    hovertemplate=
    "Perubahan Harga: %{x}<br>"
    "Frekuensi: %{y} hari<extra></extra>"
)

fig5.update_layout(
    template="plotly_white",
    xaxis_title="Perubahan Harga",
    yaxis_title="Frekuensi (Hari)",
    showlegend=True,
    legend_title="Keterangan"
)

st.plotly_chart(fig5, use_container_width=True)

st.caption(
    "Grafik Distribusi Perubahan Harga Saham BBCA menggunakan histogram untuk menunjukkan seberapa sering perubahan harga terjadi pada rentang nilai tertentu. " \
    "Terlihat bahwa sebagian besar perubahan harga berada di sekitar angka nol, baik sedikit positif maupun negatif. Hal ini menunjukkan bahwa perubahan harga harian umumnya tidak terlalu besar. " \
    "Selain itu, terdapat beberapa perubahan harga yang cukup ekstrem, terutama pada sisi positif yang mencapai sekitar Rp4.000. Meskipun jumlahnya sedikit, kondisi tersebut menunjukkan adanya hari-hari dengan perubahan harga yang cukup besar. " \
    "Informasi ini dapat membantu memahami tingkat fluktuasi harga saham BBCA serta mengidentifikasi perubahan harga yang tidak biasa."
)

# 6. DOUGHNUT CHART
st.subheader("6. Proporsi Perubahan Harga Saham")

df_filter["kategori_perubahan"] = np.select(
    [
        df_filter["change"] > 0,
        df_filter["change"] < 0
    ],
    ["Naik", "Turun"],
    default="Tetap"
)

proporsi = (
    df_filter["kategori_perubahan"]
    .value_counts()
    .reindex(["Naik", "Turun", "Tetap"], fill_value=0)
    .rename_axis("kategori")
    .reset_index(name="jumlah_hari")
)

fig6 = px.pie(
    proporsi,
    names="kategori",
    values="jumlah_hari",
    hole=0.5,
    title="Proporsi Perubahan Harga Saham BBCA",
    color="kategori",
    color_discrete_map={
        "Naik": "#2EAD65",
        "Turun": "#E05252",
        "Tetap": "#A0A0A0"
    }
)

fig6.update_traces(
    textinfo="percent+label",
    hovertemplate=
    "Kategori: %{label}<br>"
    "Jumlah Hari: %{value} hari<br>"
    "Persentase: %{percent}<extra></extra>"
)

fig6.update_layout(
    template="plotly_white",
    legend_title="Kategori Perubahan"
)

st.plotly_chart(fig6, use_container_width=True)

st.caption(
    "Grafik Proporsi Perubahan Harga Saham BBCA menggunakan diagram donat (doughnut chart) untuk menunjukkan perbandingan jumlah hari ketika harga saham mengalami kenaikan, penurunan, atau tidak berubah. " \
    "Berdasarkan grafik, perubahan harga turun memiliki proporsi terbesar sebesar 46%, diikuti perubahan harga naik sebesar 45,7%, sedangkan harga yang tetap sebesar 8,3%. Hasil ini menunjukkan bahwa jumlah hari ketika harga saham mengalami kenaikan dan penurunan relatif seimbang, meskipun hari penurunan sedikit lebih banyak. " \
    "Kondisi ini menggambarkan bahwa harga saham BBCA mengalami fluktuasi selama periode pengamatan. Informasi tersebut dapat digunakan untuk memahami pola pergerakan harga, tetapi tidak cukup untuk menentukan apakah saham secara keseluruhan mengalami keuntungan atau kerugian."
)

# 7. LINE CHART
st.subheader("7. Rata-Rata Harga Tertinggi dan Terendah per Bulan")

harga_high_low = (
    df_filter.assign(
        month_year=df_filter["date"].dt.to_period("M").astype(str)
    )
    .groupby("month_year", as_index=False)
    .agg({
        "high": "mean",
        "low": "mean"
    })
)

fig7 = go.Figure()

fig7.add_trace(go.Scatter(
    x=harga_high_low["month_year"],
    y=harga_high_low["high"],
    mode="lines",
    name="Rata-Rata Harga Tertinggi",
    line=dict(color="blue", width=2)
))

fig7.add_trace(go.Scatter(
    x=harga_high_low["month_year"],
    y=harga_high_low["low"],
    mode="lines",
    name="Rata-Rata Harga Terendah",
    line=dict(color="red", width=2)
))

fig7.update_layout(
    title="Rata-Rata Harga Tertinggi dan Terendah Saham BBCA per Bulan",
    xaxis_title="Periode Bulan",
    yaxis_title="Rata-Rata Harga (Rp)",
    template="plotly_white",
    xaxis_tickangle=-45,
    hovermode="x unified",
    legend_title="Keterangan"
)

st.plotly_chart(fig7, use_container_width=True)

st.caption(
    "Grafik Rata-Rata Harga Tertinggi dan Terendah Saham BBCA per Bulan menggunakan grafik garis (line chart) untuk membandingkan perubahan rata-rata harga tertinggi (high) dan harga terendah (low) setiap bulan. " \
    "Pada periode 2019 hingga sebelum Oktober 2021, harga saham mengalami beberapa kali kenaikan dan penurunan. Terlihat perubahan tingkat harga yang cukup tajam sekitar Oktober 2021 akibat kebijakan stock split BBCA dengan rasio 1:5. " \
    "Setelah kebijakan tersebut, rata-rata harga tertinggi dan terendah berada pada kisaran Rp7.000–Rp10.000 dan cenderung meningkat secara bertahap hingga awal 2024. Kedua garis yang berdekatan menunjukkan bahwa rata-rata harga tertinggi dan terendah bulanan memiliki selisih yang relatif kecil. " \
    "Visualisasi ini membantu mengamati rentang pergerakan harga saham dan perkembangannya dari waktu ke waktu."
)

# RINGKASAN HASIL ANALISIS
st.markdown("---")

st.header("Ringkasan Hasil Analisis")

harga_awal = df_filter.iloc[0]["close"]
harga_akhir = df_filter.iloc[-1]["close"]

perubahan_persen = (
    (harga_akhir - harga_awal) / harga_awal * 100
    if harga_awal != 0 else 0
)

hari_naik = (df_filter["change"] > 0).sum()
hari_turun = (df_filter["change"] < 0).sum()
hari_tetap = (df_filter["change"] == 0).sum()

volume_tertinggi = df_filter.loc[df_filter["volume"].idxmax()]

st.write(
    f"Pada periode yang dipilih, harga penutupan saham BBCA "
    f"berubah dari Rp {harga_awal:,.0f} menjadi "
    f"Rp {harga_akhir:,.0f}, dengan perubahan sebesar "
    f"{perubahan_persen:.2f}%."
)

st.write(
    f"Jumlah hari perdagangan dengan perubahan harga naik "
    f"sebanyak {hari_naik:,} hari, turun sebanyak "
    f"{hari_turun:,} hari, dan tetap sebanyak {hari_tetap:,} hari."
)

st.write(
    f"Volume perdagangan tertinggi tercatat pada "
    f"{volume_tertinggi['date']:%d %B %Y}, "
    f"yaitu sebanyak {volume_tertinggi['volume']:,.0f} lembar."
)

# KESIMPULAN
st.header("Kesimpulan")

st.write(
    "Berdasarkan hasil visualisasi, pergerakan saham BBCA "
    "menunjukkan adanya perubahan harga dan aktivitas perdagangan "
    "selama periode pengamatan. Hubungan volume perdagangan dan "
    "nilai transaksi memperlihatkan keterkaitan aktivitas "
    "perdagangan dengan nilai transaksi. Distribusi perubahan "
    "harga juga menunjukkan variasi kondisi kenaikan, penurunan, "
    "dan harga tetap."
)

st.write(
    "Selain itu, terdapat perubahan tingkat harga sekitar "
    "Oktober 2021 yang berkaitan dengan pelaksanaan stock split "
    "BBCA dengan rasio 1:5. Oleh karena itu, perbandingan harga "
    "sebelum dan sesudah periode tersebut perlu memperhatikan "
    "penyesuaian akibat stock split."
)

st.info(
    "Dashboard ini dapat digunakan untuk memahami pola historis "
    "perdagangan saham BBCA. Hasil visualisasi menggambarkan "
    "data masa lalu dan bukan merupakan jaminan pergerakan harga "
    "saham pada masa mendatang."
)

# SUMBER DATASET
st.markdown("---")

st.header("Sumber Dataset")

st.markdown(
    "Dataset diperoleh dari Kaggle: "
    "[Saham IDX](https://www.kaggle.com/datasets/tiwill/saham-idx)"
)

st.caption(
    "Periode Data: Juli 2019 – Februari 2024"
)

st.caption(
    "Dashboard Analisis Saham BBCA | Visualisasi Data"
)
