import streamlit as st
import pandas as pd

# 1. KONFIGURASI HALAMAN
st.set_page_config(
    page_title="HydroCalc - Estimasi Curah Hujan Hilang",
    page_icon="🌧️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. INISIALISASI STATE METODE AKTIF
DAFTAR_METODE = [
    "1. Metode Rata-Rata Aritmatika (Arithmetic Mean Method)",
    "2. Metode Rasio Normal (Normal Ratio Method)",
    "3. Metode Inverse Square Distance (ISD)"
]

if "metode" not in st.session_state or st.session_state.metode not in DAFTAR_METODE:
    st.session_state.metode = DAFTAR_METODE[0]

# 3. CUSTOM CSS (BANNER HEADER + TOMBOL PILIHAN DI DALAM BANNER)
st.markdown("""
    <style>
    /* Hilangkan sidebar sebelah kiri */
    section[data-testid="stSidebar"],
    button[data-testid="collapsedControl"] {
        display: none !important;
    }

    /* Kotak Banner Biru (Kompatibel untuk Streamlit lama & baru) */
    .st-key-hero_banner,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%) !important;
        padding: 2rem 2.2rem 2.2rem 2.2rem !important;
        border-radius: 16px !important;
        border: none !important;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25) !important;
        margin-bottom: 1.5rem !important;
    }

    .hero-title {
        color: #ffffff !important;
        text-align: center;
        margin: 0 0 0.5rem 0 !important;
        font-size: 2.2rem !important;
        font-weight: 700 !important;
    }

    .hero-desc {
        color: #d1e8ff !important;
        text-align: center;
        font-size: 1.02rem !important;
        margin: 0 auto 1.4rem auto !important;
        max-width: 780px;
    }

    .hero-nav-caption {
        color: #93c5fd !important;
        text-align: center;
        font-size: 0.8rem !important;
        font-weight: 600;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 0.6rem !important;
    }

    /* Tombol metode TIDAK aktif di dalam banner */
    .st-key-hero_banner button[kind="secondary"],
    .st-key-hero_banner button[data-testid="stBaseButton-secondary"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[kind="secondary"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[data-testid="stBaseButton-secondary"] {
        background-color: rgba(255, 255, 255, 0.14) !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        border-radius: 25px !important;
        padding: 0.55rem 0.9rem !important;
        min-height: 56px !important;
        transition: all 0.2s ease !important;
    }
    .st-key-hero_banner button[kind="secondary"] p,
    .st-key-hero_banner button[data-testid="stBaseButton-secondary"] p,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[kind="secondary"] p,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[data-testid="stBaseButton-secondary"] p {
        color: #e0f2fe !important;
        font-weight: 500 !important;
        font-size: 0.88rem !important;
        line-height: 1.25 !important;
    }
    .st-key-hero_banner button[kind="secondary"]:hover,
    .st-key-hero_banner button[data-testid="stBaseButton-secondary"]:hover,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[kind="secondary"]:hover,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[data-testid="stBaseButton-secondary"]:hover {
        background-color: rgba(255, 255, 255, 0.28) !important;
        border-color: #ffffff !important;
    }

    /* Tombol metode AKTIF di dalam banner */
    .st-key-hero_banner button[kind="primary"],
    .st-key-hero_banner button[data-testid="stBaseButton-primary"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[kind="primary"],
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[data-testid="stBaseButton-primary"] {
        background-color: #38bdf8 !important;
        border: 1px solid #7dd3fc !important;
        border-radius: 25px !important;
        padding: 0.55rem 0.9rem !important;
        min-height: 56px !important;
        box-shadow: 0 0 14px rgba(56, 189, 248, 0.5) !important;
    }
    .st-key-hero_banner button[kind="primary"] p,
    .st-key-hero_banner button[data-testid="stBaseButton-primary"] p,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[kind="primary"] p,
    div[data-testid="stVerticalBlockBorderWrapper"]:has(#hero-marker) button[data-testid="stBaseButton-primary"] p {
        color: #0f2027 !important;
        font-weight: 700 !important;
        font-size: 0.88rem !important;
        line-height: 1.25 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 4. HEADER UTAMA + TOMBOL PILIHAN METODE DI TENGAH BANNER
try:
    hero_box = st.container(key="hero_banner")
except TypeError:
    hero_box = st.container(border=True)

with hero_box:
    st.markdown("""
        <div id="hero-marker"></div>
        <h1 class="hero-title">🌧️ HydroCalc: Estimasi Curah Hujan Hilang</h1>
        <p class="hero-desc">
            Alat bantu analisis hidrologi untuk melengkapi data curah hujan yang kosong pada Stasiun X
            berdasarkan data stasiun pembanding di sekitarnya (A, B, dan C).
        </p>
        <div class="hero-nav-caption">Pilih Metode Hidrologi</div>
    """, unsafe_allow_html=True)

    # Baris tombol pilihan metode
    col_m1, col_m2, col_m3 = st.columns([1.2, 1.05, 1.05])

    with col_m1:
        is_m1 = st.session_state.metode == DAFTAR_METODE[0]
        if st.button(
            "📊 Metode Rata-Rata Aritmatika (Arithmetic Mean Method)",
            key="btn_m1",
            type="primary" if is_m1 else "secondary",
            use_container_width=True
        ):
            st.session_state.metode = DAFTAR_METODE[0]
            st.rerun()

    with col_m2:
        is_m2 = st.session_state.metode == DAFTAR_METODE[1]
        if st.button(
            "⚖️ Metode Rasio Normal (Normal Ratio Method)",
            key="btn_m2",
            type="primary" if is_m2 else "secondary",
            use_container_width=True
        ):
            st.session_state.metode = DAFTAR_METODE[1]
            st.rerun()

    with col_m3:
        is_m3 = st.session_state.metode == DAFTAR_METODE[2]
        if st.button(
            "📍 Metode Inverse Square Distance (ISD)",
            key="btn_m3",
            type="primary" if is_m3 else "secondary",
            use_container_width=True
        ):
            st.session_state.metode = DAFTAR_METODE[2]
            st.rerun()

# PANDUAN CEPAT
with st.expander("🧭 Panduan Memilih Metode Hidrologi"):
    st.markdown("""
    * **1. Metode Rata-Rata Aritmatika (Arithmetic Mean Method):** Gunakan jika selisih curah hujan normal tahunan antar stasiun **≤ 10%**.
    * **2. Metode Rasio Normal (Normal Ratio Method):** Gunakan jika selisih curah hujan normal tahunan antar stasiun **> 10%**.
    * **3. Metode Inverse Square Distance (ISD):** Gunakan jika jarak geografis antar stasiun sangat memengaruhi curah hujan.
    """)


# FUNGSI BANTU UNTUK MENAMPILKAN HASIL & GRAFIK
def tampilkan_hasil(pa, pb, pc, px, rumus_langkah, nama_metode):
    p_rata_rata = (pa + pb + pc + px) / 4.0
    selisih = px - p_rata_rata

    st.toast("Perhitungan estimasi berhasil!", icon="🌧️")
    st.divider()
    st.subheader("📈 Hasil Analisis & Visualisasi")

    m1, m2, m3 = st.columns(3)
    m1.metric(
        label="Estimasi Curah Hujan Hilang (PX)",
        value=f"{px:.2f} mm",
        delta=f"{selisih:+.2f} mm dari rata-rata wilayah"
    )
    m2.metric(
        label="Curah Hujan Rata-rata Wilayah (P̄)",
        value=f"{p_rata_rata:.2f} mm"
    )
    m3.metric(
        label="Total Curah Hujan (4 Stasiun)",
        value=f"{(pa + pb + pc + px):.2f} mm"
    )

    col_chart, col_table = st.columns([2, 1])

    df_hasil = pd.DataFrame({
        "Stasiun": ["Stasiun A", "Stasiun B", "Stasiun C", "Stasiun X (Estimasi)"],
        "Curah Hujan (mm)": [pa, pb, pc, round(px, 2)]
    })

    with col_chart:
        st.markdown("**Perbandingan Curah Hujan Antar Stasiun**")
        st.bar_chart(df_hasil.set_index("Stasiun"), color="#38bdf8")

    with col_table:
        st.markdown("**Ringkasan Data**")
        st.dataframe(df_hasil, use_container_width=True, hide_index=True)

        csv = df_hasil.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Unduh Hasil (CSV)",
            data=csv,
            file_name=f"estimasi_hujan_{nama_metode.lower()}.csv",
            mime="text/csv",
            use_container_width=True
        )

    with st.expander("🔍 Lihat Rincian Langkah Perhitungan"):
        st.latex(rumus_langkah)
        st.latex(rf"\bar{{P}} = \frac{{{pa} + {pb} + {pc} + {px:.2f}}}{{4}} = {p_rata_rata:.2f}\text{{ mm}}")


metode = st.session_state.metode

# ==========================================
# METODE 1: RATA-RATA ARITMATIKA
# ==========================================
if metode == DAFTAR_METODE[0]:
    col_info, col_rumus = st.columns([3, 2])
    with col_info:
        st.info(
            "**1. Metode Rata-Rata Aritmatika (Arithmetic Mean Method)**\n\n"
            "Cocok digunakan apabila stasiun pembanding (A, B, C) memiliki karakteristik iklim yang seragam "
            "dan perbedaan curah hujan normal tahunannya tidak lebih dari **10%** terhadap stasiun X."
        )
    with col_rumus:
        with st.container(border=True):
            st.markdown("**Persamaan Matematis:**")
            st.latex(r"P_X = \frac{P_A + P_B + P_C}{3}")

    with st.container(border=True):
        st.subheader("📝 Input Data Curah Hujan Tahunan")
        c1, c2, c3 = st.columns(3)
        with c1:
            PA = st.number_input("Stasiun A (PA) [mm]", min_value=0.0, value=100.0, step=1.0)
        with c2:
            PB = st.number_input("Stasiun B (PB) [mm]", min_value=0.0, value=110.0, step=1.0)
        with c3:
            PC = st.number_input("Stasiun C (PC) [mm]", min_value=0.0, value=105.0, step=1.0)

        if st.button("🚀 Hitung Estimasi", type="primary", use_container_width=True):
            PX = (PA + PB + PC) / 3.0
            langkah = rf"P_X = \frac{{{PA} + {PB} + {PC}}}{{3}} = {PX:.2f}\text{{ mm}}"
            tampilkan_hasil(PA, PB, PC, PX, langkah, "rata_rata_aritmatika")


# ==========================================
# METODE 2: RASIO NORMAL
# ==========================================
elif metode == DAFTAR_METODE[1]:
    col_info, col_rumus = st.columns([3, 2])
    with col_info:
        st.info(
            "**2. Metode Rasio Normal (Normal Ratio Method)**\n\n"
            "Digunakan apabila perbedaan curah hujan normal tahunan antar stasiun **lebih dari 10%**. "
            "Metode ini membobotkan curah hujan tahunan dengan rasio curah hujan normal tahunannya."
        )
    with col_rumus:
        with st.container(border=True):
            st.markdown("**Persamaan Matematis:**")
            st.latex(r"P_X = \frac{1}{3} \left( P_A \frac{N_X}{N_A} + P_B \frac{N_X}{N_B} + P_C \frac{N_X}{N_C} \right)")

    with st.container(border=True):
        st.subheader("📝 1. Data Curah Hujan Tahunan")
        c1, c2, c3 = st.columns(3)
        with c1:
            PA = st.number_input("Stasiun A (PA) [mm]", min_value=0.0, value=120.0, step=1.0)
        with c2:
            PB = st.number_input("Stasiun B (PB) [mm]", min_value=0.0, value=150.0, step=1.0)
        with c3:
            PC = st.number_input("Stasiun C (PC) [mm]", min_value=0.0, value=130.0, step=1.0)

        st.subheader("⚖️ 2. Data Curah Hujan Normal Tahunan (> 0)")
        n1, n2, n3, n4 = st.columns(4)
        with n1:
            NA = st.number_input("Normal A (NA) [mm]", min_value=0.1, value=110.0, step=1.0)
        with n2:
            NB = st.number_input("Normal B (NB) [mm]", min_value=0.1, value=140.0, step=1.0)
        with n3:
            NC = st.number_input("Normal C (NC) [mm]", min_value=0.1, value=125.0, step=1.0)
        with n4:
            NX = st.number_input("Normal X (NX) [mm]", min_value=0.1, value=135.0, step=1.0)

        if st.button("🚀 Hitung Estimasi", type="primary", use_container_width=True):
            PX = (1.0 / 3.0) * (PA * (NX / NA) + PB * (NX / NB) + PC * (NX / NC))
            langkah = (
                rf"P_X = \frac{{1}}{{3}} \left( {PA}\frac{{{NX}}}{{{NA}}} + "
                rf"{PB}\frac{{{NX}}}{{{NB}}} + {PC}\frac{{{NX}}}{{{NC}}} \right) = {PX:.2f}\text{{ mm}}"
            )
            tampilkan_hasil(PA, PB, PC, PX, langkah, "rasio_normal")


# ==========================================
# METODE 3: INVERSE SQUARE DISTANCE (ISD)
# ==========================================
elif metode == DAFTAR_METODE[2]:
    col_info, col_rumus = st.columns([3, 2])
    with col_info:
        st.info(
            "**3. Metode Inverse Square Distance (ISD)**\n\n"
            "Digunakan ketika data pos hujan indeks (A, B, C) berada di kuadran sekitar titik X dan "
            "**jarak geografis** memengaruhi bobot perhitungan (semakin dekat, pengaruhnya semakin besar)."
        )
    with col_rumus:
        with st.container(border=True):
            st.markdown("**Persamaan Matematis:**")
            st.latex(r"P_X = \frac{\frac{P_A}{D_A^2} + \frac{P_B}{D_B^2} + \frac{P_C}{D_C^2}}{\frac{1}{D_A^2} + \frac{1}{D_B^2} + \frac{1}{D_C^2}}")

    with st.container(border=True):
        st.subheader("📝 1. Data Curah Hujan Tahunan")
        c1, c2, c3 = st.columns(3)
        with c1:
            PA = st.number_input("Stasiun A (PA) [mm]", min_value=0.0, value=100.0, step=1.0)
        with c2:
            PB = st.number_input("Stasiun B (PB) [mm]", min_value=0.0, value=120.0, step=1.0)
        with c3:
            PC = st.number_input("Stasiun C (PC) [mm]", min_value=0.0, value=110.0, step=1.0)

        st.subheader("📍 2. Jarak Stasiun ke Titik X (> 0)")
        d1, d2, d3 = st.columns(3)
        with d1:
            DA = st.number_input("Jarak A ke X (DA) [km]", min_value=0.1, value=5.0, step=0.5)
        with d2:
            DB = st.number_input("Jarak B ke X (DB) [km]", min_value=0.1, value=8.0, step=0.5)
        with d3:
            DC = st.number_input("Jarak C ke X (DC) [km]", min_value=0.1, value=6.0, step=0.5)

        if st.button("🚀 Hitung Estimasi", type="primary", use_container_width=True):
            pembilang = (PA / (DA ** 2)) + (PB / (DB ** 2)) + (PC / (DC ** 2))
            penyebut = (1.0 / (DA ** 2)) + (1.0 / (DB ** 2)) + (1.0 / (DC ** 2))
            PX = pembilang / penyebut
            langkah = (
                rf"P_X = \frac{{\frac{{{PA}}}{{{DA}^2}} + \frac{{{PB}}}{{{DB}^2}} + \frac{{{PC}}}{{{DC}^2}}}}"
                rf"{{\frac{{1}}{{{DA}^2}} + \frac{{1}}{{{DB}^2}} + \frac{{1}}{{{DC}^2}}}} = {PX:.2f}\text{{ mm}}"
            )
            tampilkan_hasil(PA, PB, PC, PX, langkah, "inverse_square_distance_isd")
