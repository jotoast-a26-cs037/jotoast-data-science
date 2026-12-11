import streamlit as st
import pandas as pd
from pathlib import Path
from itertools import combinations


# ==========================================
# 1. KONFIGURASI
# ==========================================

st.set_page_config(
    page_title="Dashboard Jotoast",
    page_icon="🥪",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "02_Data_Cleaning"

TRANSAKSI_LEVEL_PATH = DATA_DIR / "transaksi_level.csv"
TRANSAKSI_PATH = DATA_DIR / "transaksi_prepared.csv"
MENU_PATH = DATA_DIR / "menu_prepared.csv"
TIKTOK_PATH = DATA_DIR / "tiktok_prepared.csv"


# ==========================================
# 2. FUNGSI BANTU
# ==========================================

def format_rupiah(nilai):
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def format_angka(nilai):
    return f"{nilai:,.0f}".replace(",", ".")


def load_csv(path):
    if not path.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {path}")

    return pd.read_csv(path)


KOLOM_WAJIB = {
    "transaksi_level.csv": ["tanggal", "total"],
    "transaksi_prepared.csv": ["tanggal", "menu_id", "qty", "subtotal"],
    "menu_prepared.csv": ["id", "hpp"],
    "tiktok_prepared.csv": ["tanggal"],
}


def baca_data(path, unggahan):
    """Pakai file yang diunggah pengguna bila ada, kalau tidak pakai data bawaan."""
    if unggahan is not None:
        data = pd.read_csv(unggahan)
        sumber = unggahan.name
    else:
        data = load_csv(path)
        sumber = path.name

    kurang = [k for k in KOLOM_WAJIB[path.name] if k not in data.columns]
    if kurang:
        st.error(
            f"File {sumber} tidak punya kolom wajib: {', '.join(kurang)}. "
            "Gunakan file dengan format yang sama seperti folder 02_Data_Cleaning."
        )
        st.stop()

    return data


def filter_tanggal(data, kolom_tanggal, tanggal_awal, tanggal_akhir):
    data = data.copy()

    data[kolom_tanggal] = pd.to_datetime(
        data[kolom_tanggal],
        errors="coerce"
    )

    data = data.dropna(subset=[kolom_tanggal])

    data = data[
        (data[kolom_tanggal].dt.date >= tanggal_awal)
        & (data[kolom_tanggal].dt.date <= tanggal_akhir)
    ]

    return data


def tampilkan_filter_tanggal(data, kolom, key):
    tanggal_valid = pd.to_datetime(
        data[kolom],
        errors="coerce"
    ).dropna()

    if tanggal_valid.empty:
        st.warning("Data tanggal tidak tersedia.")
        return None

    tanggal_min = tanggal_valid.min().date()
    tanggal_max = tanggal_valid.max().date()

    col1, col2 = st.columns(2)

    with col1:
        tanggal_awal = st.date_input(
            "Tanggal awal",
            value=tanggal_min,
            min_value=tanggal_min,
            max_value=tanggal_max,
            key=f"{key}_awal"
        )

    with col2:
        tanggal_akhir = st.date_input(
            "Tanggal akhir",
            value=tanggal_max,
            min_value=tanggal_min,
            max_value=tanggal_max,
            key=f"{key}_akhir"
        )

    if tanggal_awal > tanggal_akhir:
        st.error("Tanggal awal tidak boleh melebihi tanggal akhir.")
        return None

    return filter_tanggal(
        data,
        kolom,
        tanggal_awal,
        tanggal_akhir
    )


# ==========================================
# 3. JUDUL DASHBOARD
# ==========================================

st.title("Dashboard Data Science Jotoast")

st.write(
    "Dashboard ini menampilkan ringkasan penjualan "
    "dan hasil analisis data untuk mendukung promosi Jotoast."
)


# ==========================================
# 4. MEMBACA DATA
# ==========================================

with st.sidebar:
    st.header("Perbarui data")
    st.caption(
        "Opsional. Unggah CSV baru dengan kolom yang sama untuk memperbarui "
        "tampilan. Bila kosong, dipakai data bawaan."
    )
    unggah_level = st.file_uploader("transaksi_level.csv", type="csv", key="unggah_level")
    unggah_transaksi = st.file_uploader("transaksi_prepared.csv", type="csv", key="unggah_transaksi")
    unggah_menu = st.file_uploader("menu_prepared.csv", type="csv", key="unggah_menu")
    unggah_tiktok = st.file_uploader("tiktok_prepared.csv", type="csv", key="unggah_tiktok")

try:
    df_transaksi_level = baca_data(TRANSAKSI_LEVEL_PATH, unggah_level)
    df_transaksi = baca_data(TRANSAKSI_PATH, unggah_transaksi)
    df_menu = baca_data(MENU_PATH, unggah_menu)
    df_tiktok = baca_data(TIKTOK_PATH, unggah_tiktok)

except FileNotFoundError as e:
    st.error(str(e))
    st.info(
        "Pastikan semua file CSV berada di folder "
        "02_Data_Cleaning dan nama file sudah sesuai."
    )
    st.stop()


# ==========================================
# 5. PERSIAPAN DATA
# ==========================================

df_transaksi_level["tanggal"] = pd.to_datetime(
    df_transaksi_level["tanggal"],
    errors="coerce"
)

df_transaksi["tanggal"] = pd.to_datetime(
    df_transaksi["tanggal"],
    errors="coerce"
)

df_transaksi_level["total"] = pd.to_numeric(
    df_transaksi_level["total"],
    errors="coerce"
)

for kolom in ["menu_id", "qty", "subtotal"]:
    df_transaksi[kolom] = pd.to_numeric(
        df_transaksi[kolom],
        errors="coerce"
    )

df_menu["id"] = pd.to_numeric(
    df_menu["id"],
    errors="coerce"
)

df_menu["hpp"] = pd.to_numeric(
    df_menu["hpp"],
    errors="coerce"
)


# ==========================================
# 6. MEMBUAT TAB
# ==========================================

tab_overview, tab_bq1, tab_bq2, tab_bq3, tab_bq4 = st.tabs([
    "Overview",
    "BQ1 - Menu Potensial",
    "BQ2 - Pola Penjualan",
    "BQ3 - Menu Dibeli Bersama",
    "BQ4 - TikTok Overview"
])


# ==========================================
# TAB OVERVIEW
# ==========================================

with tab_overview:

    st.header("Overview Penjualan")

    st.caption(
        "Ringkasan penjualan berdasarkan data transaksi "
        "level transaksi."
    )

    df_overview = tampilkan_filter_tanggal(
        df_transaksi_level,
        "tanggal",
        "overview"
    )

    if df_overview is not None:

        if "hari" in df_overview.columns:

            daftar_hari = sorted(
                df_overview["hari"].dropna().unique().tolist()
            )

            hari_dipilih = st.multiselect(
                "Pilih hari",
                options=daftar_hari,
                default=daftar_hari,
                key="overview_hari"
            )

            df_overview = df_overview[
                df_overview["hari"].isin(hari_dipilih)
            ]

        if "nama_metode_bayar" in df_overview.columns:

            daftar_metode = sorted(
                df_overview["nama_metode_bayar"]
                .dropna()
                .unique()
                .tolist()
            )

            metode_dipilih = st.multiselect(
                "Metode pembayaran",
                options=daftar_metode,
                default=daftar_metode,
                key="overview_metode"
            )

            df_overview = df_overview[
                df_overview["nama_metode_bayar"].isin(metode_dipilih)
            ]

        jumlah_transaksi = df_overview["id_transaksi"].nunique()
        total_omzet = df_overview["total"].sum()

        rata_rata_transaksi = (
            total_omzet / jumlah_transaksi
            if jumlah_transaksi > 0
            else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Transaksi",
            format_angka(jumlah_transaksi)
        )

        col2.metric(
            "Total Omzet",
            format_rupiah(total_omzet)
        )

        col3.metric(
            "Rata-rata Transaksi",
            format_rupiah(rata_rata_transaksi)
        )

        st.divider()

        st.subheader("Tren Omzet Harian")

        if not df_overview.empty:

            omzet_harian = (
                df_overview
                .groupby(df_overview["tanggal"].dt.date)["total"]
                .sum()
            )

            st.line_chart(omzet_harian)

        else:
            st.info("Tidak ada transaksi pada filter yang dipilih.")

        st.subheader("Data Transaksi")

        st.dataframe(
            df_overview,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# TAB BQ1 - MENU POTENSIAL
# ==========================================

with tab_bq1:

    st.header("BQ1 - Menu Potensial untuk Promosi")

    st.write(
        "Analisis ini digunakan untuk melihat menu Jotoast "
        "berdasarkan jumlah terjual, omzet, dan estimasi laba kotor."
    )

    st.caption(
        "Sumber data: transaksi_prepared.csv dan menu_prepared.csv"
    )

    df_bq1 = tampilkan_filter_tanggal(
        df_transaksi,
        "tanggal",
        "bq1"
    )

    if df_bq1 is not None:

        df_bq1 = df_bq1.dropna(
            subset=["menu_id", "qty", "subtotal"]
        ).copy()

        df_bq1["menu_id"] = df_bq1["menu_id"].astype(int)

        df_gabung = df_bq1.merge(
            df_menu,
            left_on="menu_id",
            right_on="id",
            how="left"
        )

        df_gabung["estimasi_hpp"] = (
            df_gabung["qty"] * df_gabung["hpp"]
        )

        df_gabung["estimasi_laba_kotor"] = (
            df_gabung["subtotal"] - df_gabung["estimasi_hpp"]
        )

        hasil_menu = (
            df_gabung
            .groupby(
                ["menu_id", "nama_menu", "nama_kategori"],
                dropna=False
            )
            .agg(
                jumlah_terjual=("qty", "sum"),
                omzet=("subtotal", "sum"),
                estimasi_hpp=("estimasi_hpp", "sum"),
                estimasi_laba_kotor=(
                    "estimasi_laba_kotor",
                    "sum"
                )
            )
            .reset_index()
        )

        transaksi_per_menu = (
            df_gabung
            .groupby("menu_id")["id_transaksi"]
            .nunique()
            .reset_index(name="jumlah_transaksi")
        )

        hasil_menu = hasil_menu.merge(
            transaksi_per_menu,
            on="menu_id",
            how="left"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Item Terjual",
            format_angka(hasil_menu["jumlah_terjual"].sum())
        )

        col2.metric(
            "Omzet Menu",
            format_rupiah(hasil_menu["omzet"].sum())
        )

        col3.metric(
            "Estimasi Laba Kotor",
            format_rupiah(
                hasil_menu["estimasi_laba_kotor"].sum()
            )
        )

        st.divider()

        jumlah_menu_tersedia = len(hasil_menu)

        if jumlah_menu_tersedia > 0:

            jumlah_top_menu = st.slider(
                "Jumlah menu yang ditampilkan",
                min_value=1,
                max_value=jumlah_menu_tersedia,
                value=min(10, jumlah_menu_tersedia),
                step=1,
                key="bq1_top_menu"
            )

            st.subheader("Menu dengan Jumlah Terjual Terbanyak")

            top_qty = (
                hasil_menu
                .sort_values("jumlah_terjual", ascending=False)
                .head(jumlah_top_menu)
            )

            st.bar_chart(
                top_qty.set_index("nama_menu")["jumlah_terjual"]
            )

            st.subheader("Menu dengan Omzet Tertinggi")

            top_omzet = (
                hasil_menu
                .sort_values("omzet", ascending=False)
                .head(jumlah_top_menu)
            )

            st.bar_chart(
                top_omzet.set_index("nama_menu")["omzet"]
            )

            st.subheader("Menu dengan Estimasi Laba Kotor Tertinggi")

            top_laba = (
                hasil_menu
                .sort_values(
                    "estimasi_laba_kotor",
                    ascending=False
                )
                .head(jumlah_top_menu)
            )

            st.bar_chart(
                top_laba.set_index("nama_menu")[
                    "estimasi_laba_kotor"
                ]
            )

            st.divider()

            st.subheader("Tabel Analisis Menu")

            tabel_menu = hasil_menu[
                [
                    "nama_menu",
                    "nama_kategori",
                    "jumlah_terjual",
                    "jumlah_transaksi",
                    "omzet",
                    "estimasi_hpp",
                    "estimasi_laba_kotor"
                ]
            ].copy()

            tabel_menu = tabel_menu.rename(
                columns={
                    "nama_menu": "Nama Menu",
                    "nama_kategori": "Kategori",
                    "jumlah_terjual": "Jumlah Terjual",
                    "jumlah_transaksi": "Jumlah Transaksi",
                    "omzet": "Omzet",
                    "estimasi_hpp": "Estimasi HPP",
                    "estimasi_laba_kotor": "Estimasi Laba Kotor"
                }
            )

            st.dataframe(
                tabel_menu,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Omzet": st.column_config.NumberColumn(
                        format="Rp %d"
                    ),
                    "Estimasi HPP": st.column_config.NumberColumn(
                        format="Rp %d"
                    ),
                    "Estimasi Laba Kotor": (
                        st.column_config.NumberColumn(
                            format="Rp %d"
                        )
                    )
                }
            )

            st.caption(
                "Estimasi laba kotor dihitung dari subtotal "
                "dikurangi estimasi HPP berdasarkan data menu. "
                "Nilai ini belum memperhitungkan biaya operasional "
                "lainnya dan menggunakan HPP yang tersedia pada data menu."
            )

            st.caption(
                "Catatan data: pada keseluruhan periode data, terdapat "
                "3 transaksi completed senilai Rp45.000 yang tidak memiliki "
                "rincian menu. Transaksi tersebut tetap dihitung pada "
                "Overview dan BQ2, tetapi tidak termasuk dalam perhitungan "
                "omzet menu pada BQ1."
            )

# ==========================================
# TAB BQ2 - POLA PENJUALAN
# ==========================================

with tab_bq2:

    st.header("BQ2 - Pola Penjualan Berdasarkan Hari dan Jam")

    st.write(
        "Analisis ini digunakan untuk melihat pola transaksi "
        "Jotoast berdasarkan hari dan jam, serta membandingkan "
        "aktivitas penjualan pada hari Sabtu dengan hari lainnya."
    )

    st.caption("Sumber data: transaksi_level.csv")

    df_bq2 = df_transaksi_level.copy()

    df_bq2["tanggal"] = pd.to_datetime(
        df_bq2["tanggal"],
        errors="coerce"
    )

    df_bq2["total"] = pd.to_numeric(
        df_bq2["total"],
        errors="coerce"
    )

    df_bq2["jam_ke"] = pd.to_numeric(
        df_bq2["jam_ke"],
        errors="coerce"
    )

    nama_hari = {
        0: "Senin",
        1: "Selasa",
        2: "Rabu",
        3: "Kamis",
        4: "Jumat",
        5: "Sabtu",
        6: "Minggu"
    }

    df_bq2["hari"] = (
        df_bq2["tanggal"]
        .dt.dayofweek
        .map(nama_hari)
    )

    df_bq2 = df_bq2.dropna(
        subset=["id_transaksi", "tanggal", "total", "hari"]
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Transaksi",
        format_angka(df_bq2["id_transaksi"].nunique())
    )

    col2.metric(
        "Total Omzet",
        format_rupiah(df_bq2["total"].sum())
    )

    st.divider()

    st.subheader("Pola Penjualan Berdasarkan Hari")

    urutan_hari = [
        "Senin",
        "Selasa",
        "Rabu",
        "Kamis",
        "Jumat",
        "Sabtu",
        "Minggu"
    ]

    penjualan_hari = (
        df_bq2
        .groupby("hari")
        .agg(
            jumlah_transaksi=("id_transaksi", "nunique"),
            omzet=("total", "sum")
        )
        .reindex(urutan_hari, fill_value=0)
    )

    col1, col2 = st.columns(2)

    with col1:
        st.write("Jumlah Transaksi per Hari")
        st.bar_chart(penjualan_hari["jumlah_transaksi"])

    with col2:
        st.write("Omzet per Hari")
        st.bar_chart(penjualan_hari["omzet"])

    if penjualan_hari["jumlah_transaksi"].sum() > 0:

        hari_teramai = penjualan_hari[
            "jumlah_transaksi"
        ].idxmax()

        st.info(
            f"Hari dengan transaksi terbanyak adalah "
            f"{hari_teramai}, dengan "
            f"{format_angka(penjualan_hari.loc[hari_teramai, 'jumlah_transaksi'])} "
            f"transaksi."
        )

    st.divider()

    st.subheader("Pola Penjualan Berdasarkan Jam")

    df_jam = df_bq2.dropna(
        subset=["jam_ke"]
    ).copy()

    df_jam["jam_ke"] = df_jam["jam_ke"].astype(int)

    penjualan_jam = (
        df_jam
        .groupby("jam_ke")
        .agg(
            jumlah_transaksi=("id_transaksi", "nunique"),
            omzet=("total", "sum")
        )
        .sort_index()
    )

    penjualan_jam.index = [
        f"{jam:02d}.00"
        for jam in penjualan_jam.index
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.write("Jumlah Transaksi per Jam")
        st.bar_chart(penjualan_jam["jumlah_transaksi"])

    with col2:
        st.write("Omzet per Jam")
        st.bar_chart(penjualan_jam["omzet"])

    if not penjualan_jam.empty:

        jam_teramai = penjualan_jam[
            "jumlah_transaksi"
        ].idxmax()

        st.info(
            f"Jam dengan transaksi terbanyak adalah "
            f"pukul {jam_teramai}, dengan "
            f"{format_angka(penjualan_jam.loc[jam_teramai, 'jumlah_transaksi'])} "
            f"transaksi."
        )

    st.divider()

    st.subheader("Perbandingan Hari Sabtu dan Hari Lainnya")

    df_bq2["kelompok_hari"] = df_bq2["hari"].apply(
        lambda hari: "Sabtu" if hari == "Sabtu" else "Hari lainnya"
    )

    perbandingan_hari = (
        df_bq2
        .groupby("kelompok_hari")
        .agg(
            jumlah_transaksi=("id_transaksi", "nunique"),
            omzet=("total", "sum"),
            jumlah_hari=("tanggal", lambda x: x.dt.date.nunique())
        )
    )

    perbandingan_hari["rata_transaksi_per_hari"] = (
        perbandingan_hari["jumlah_transaksi"]
        / perbandingan_hari["jumlah_hari"]
    )

    perbandingan_hari["rata_omzet_per_hari"] = (
        perbandingan_hari["omzet"]
        / perbandingan_hari["jumlah_hari"]
    )

    perbandingan_hari = (
        perbandingan_hari
        .reindex(["Sabtu", "Hari lainnya"])
        .fillna(0)
    )

    col1, col2 = st.columns(2)

    with col1:
        st.write("Rata-rata Transaksi per Hari")
        st.bar_chart(
            perbandingan_hari["rata_transaksi_per_hari"]
        )

    with col2:
        st.write("Rata-rata Omzet per Hari")
        st.bar_chart(
            perbandingan_hari["rata_omzet_per_hari"]
        )

    st.subheader("Detail Perbandingan")

    tabel_perbandingan = (
        perbandingan_hari
        .reset_index()
        .rename(
            columns={
                "kelompok_hari": "Kelompok Hari",
                "jumlah_transaksi": "Jumlah Transaksi",
                "omzet": "Total Omzet",
                "jumlah_hari": "Jumlah Hari",
                "rata_transaksi_per_hari": "Rata-rata Transaksi per Hari",
                "rata_omzet_per_hari": "Rata-rata Omzet per Hari"
            }
        )
    )

    st.dataframe(
        tabel_perbandingan,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Perbandingan menggunakan rata-rata per hari agar "
        "hasil Sabtu dan hari lainnya lebih adil. Jumlah hari "
        "dihitung berdasarkan tanggal yang memiliki transaksi."
    )


# ==========================================
# TAB BQ3 - MENU DIBELI BERSAMA
# ==========================================

with tab_bq3:

    st.header("BQ3 - Menu yang Sering Dibeli Bersama")

    st.write(
        "Analisis ini digunakan untuk mengetahui pasangan menu "
        "yang paling sering dibeli dalam satu transaksi. "
        "Hasilnya dapat membantu Jotoast memahami kombinasi "
        "menu yang berpotensi ditawarkan sebagai paket promosi."
    )

    st.caption(
        "Sumber data: transaksi_prepared.csv dan menu_prepared.csv"
    )

    df_bq3 = df_transaksi.copy()

    df_bq3["menu_id"] = pd.to_numeric(
        df_bq3["menu_id"],
        errors="coerce"
    )

    df_bq3 = df_bq3.dropna(
        subset=["id_transaksi", "menu_id"]
    ).copy()

    df_bq3["menu_id"] = df_bq3["menu_id"].astype(int)

    df_bq3 = df_bq3.merge(
        df_menu[["id", "nama_menu"]].drop_duplicates("id"),
        left_on="menu_id",
        right_on="id",
        how="left"
    )

    df_bq3 = df_bq3.dropna(
        subset=["nama_menu"]
    )

    df_bq3 = df_bq3[
        ["id_transaksi", "menu_id", "nama_menu"]
    ].drop_duplicates()

    menu_per_transaksi = (
        df_bq3
        .groupby("id_transaksi")["nama_menu"]
        .apply(lambda daftar: sorted(set(daftar)))
    )

    pasangan_menu = []

    for daftar_menu in menu_per_transaksi:

        if len(daftar_menu) >= 2:

            for menu_a, menu_b in combinations(daftar_menu, 2):

                pasangan_menu.append({
                    "Menu A": menu_a,
                    "Menu B": menu_b
                })

    if not pasangan_menu:

        st.info(
            "Belum ditemukan transaksi yang memiliki "
            "lebih dari satu menu."
        )

    else:

        df_pasangan = pd.DataFrame(pasangan_menu)

        hasil_pasangan = (
            df_pasangan
            .groupby(["Menu A", "Menu B"])
            .size()
            .reset_index(name="Jumlah Transaksi Bersama")
            .sort_values(
                "Jumlah Transaksi Bersama",
                ascending=False
            )
            .reset_index(drop=True)
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Transaksi dengan Data Menu",
            format_angka(df_bq3["id_transaksi"].nunique())
        )

        col2.metric(
            "Pasangan Menu Unik",
            format_angka(len(hasil_pasangan))
        )

        col3.metric(
            "Frekuensi Pasangan Teratas",
            format_angka(
                hasil_pasangan.iloc[0]["Jumlah Transaksi Bersama"]
            )
        )

        st.divider()

        st.subheader(
            "Pasangan Menu yang Paling Sering Dibeli Bersama"
        )

        jumlah_pasangan_tersedia = len(hasil_pasangan)

        jumlah_top_pasangan = st.slider(
            "Jumlah pasangan menu yang ditampilkan",
            min_value=1,
            max_value=jumlah_pasangan_tersedia,
            value=min(10, jumlah_pasangan_tersedia),
            step=1,
            key="bq3_top_pasangan"
        )

        top_pasangan = hasil_pasangan.head(
            jumlah_top_pasangan
        ).copy()

        top_pasangan["Pasangan Menu"] = (
            top_pasangan["Menu A"]
            + " + "
            + top_pasangan["Menu B"]
        )

        st.bar_chart(
            top_pasangan.set_index("Pasangan Menu")[
                "Jumlah Transaksi Bersama"
            ]
        )

        st.divider()

        st.subheader("Tabel Analisis Pasangan Menu")

        st.dataframe(
            top_pasangan[
                ["Menu A", "Menu B", "Jumlah Transaksi Bersama"]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Jumlah transaksi bersama menunjukkan berapa kali "
            "dua menu muncul dalam transaksi yang sama. "
            "Setiap pasangan dihitung maksimal satu kali per transaksi. "
            "Hasil ini menunjukkan pola pembelian aktual, bukan "
            "jaminan bahwa pelanggan akan memilih paket promosi."
        )


# ==========================================
# TAB BQ4 - TIKTOK OVERVIEW
# ==========================================

with tab_bq4:

    st.header("BQ4 - TikTok Overview")

    st.write(
        "Analisis ini menampilkan gambaran performa akun TikTok "
        "Jotoast berdasarkan metrik harian selama periode pengamatan. "
        "Data yang digunakan merupakan agregat akun per hari, "
        "bukan data performa masing-masing video."
    )

    st.caption("Sumber data: tiktok_prepared.csv")

    df_bq4 = df_tiktok.copy()

    if "tanggal" in df_bq4.columns:

        df_bq4["tanggal"] = pd.to_datetime(
            df_bq4["tanggal"],
            errors="coerce"
        )

    elif "Date" in df_bq4.columns:

        df_bq4["tanggal"] = pd.to_datetime(
            df_bq4["Date"],
            errors="coerce"
        )

    else:

        st.error(
            "Kolom tanggal atau Date tidak ditemukan "
            "di data TikTok."
        )
        st.stop()

    kolom_metrik = [
        "Video Views",
        "Profile Views",
        "Likes",
        "Comments",
        "Shares"
    ]

    for kolom in kolom_metrik:

        if kolom in df_bq4.columns:

            df_bq4[kolom] = pd.to_numeric(
                df_bq4[kolom],
                errors="coerce"
            ).fillna(0)

    # Menggunakan komentar yang sudah dibersihkan
    if "comments_bersih" in df_bq4.columns:

        df_bq4["Comments"] = pd.to_numeric(
            df_bq4["comments_bersih"],
            errors="coerce"
        ).fillna(0)

    df_bq4 = df_bq4.dropna(
        subset=["tanggal"]
    ).copy()

    if df_bq4.empty:

        st.warning(
            "Data TikTok tidak memiliki tanggal yang valid."
        )

    else:

        df_bq4 = tampilkan_filter_tanggal(
            df_bq4,
            "tanggal",
            "bq4"
        )

        if df_bq4 is not None and not df_bq4.empty:

            total_views = (
                df_bq4["Video Views"].sum()
                if "Video Views" in df_bq4.columns
                else 0
            )

            total_profile_views = (
                df_bq4["Profile Views"].sum()
                if "Profile Views" in df_bq4.columns
                else 0
            )

            total_likes = (
                df_bq4["Likes"].sum()
                if "Likes" in df_bq4.columns
                else 0
            )

            total_comments = (
                df_bq4["Comments"].sum()
                if "Comments" in df_bq4.columns
                else 0
            )

            total_shares = (
                df_bq4["Shares"].sum()
                if "Shares" in df_bq4.columns
                else 0
            )

            total_interaksi = (
                total_likes
                + total_comments
                + total_shares
            )

            st.subheader("Ringkasan Performa TikTok")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Video Views",
                format_angka(total_views)
            )

            col2.metric(
                "Total Profile Views",
                format_angka(total_profile_views)
            )

            col3.metric(
                "Total Interaksi",
                format_angka(total_interaksi)
            )

            col4, col5, col6 = st.columns(3)

            col4.metric(
                "Total Likes",
                format_angka(total_likes)
            )

            col5.metric(
                "Total Comments",
                format_angka(total_comments)
            )

            col6.metric(
                "Total Shares",
                format_angka(total_shares)
            )

            st.divider()

            if "Video Views" in df_bq4.columns:

                st.subheader("Tren Video Views Harian")

                views_harian = (
                    df_bq4
                    .groupby("tanggal")["Video Views"]
                    .sum()
                    .sort_index()
                )

                st.line_chart(views_harian)

            if "Profile Views" in df_bq4.columns:

                st.subheader("Tren Profile Views Harian")

                profile_harian = (
                    df_bq4
                    .groupby("tanggal")["Profile Views"]
                    .sum()
                    .sort_index()
                )

                st.line_chart(profile_harian)

            kolom_interaksi = [
                kolom
                for kolom in ["Likes", "Comments", "Shares"]
                if kolom in df_bq4.columns
            ]

            if kolom_interaksi:

                st.subheader("Tren Interaksi Harian")

                interaksi_harian = (
                    df_bq4
                    .groupby("tanggal")[kolom_interaksi]
                    .sum()
                    .sort_index()
                )

                st.line_chart(interaksi_harian)

            st.divider()

            if "Video Views" in df_bq4.columns:

                st.subheader("Hari dengan Video Views Tertinggi")

                views_harian_detail = (
                    df_bq4
                    .groupby("tanggal")["Video Views"]
                    .sum()
                    .reset_index()
                    .sort_values(
                        "Video Views",
                        ascending=False
                    )
                )

                hari_tertinggi = views_harian_detail.iloc[0]

                st.info(
                    f"Views tertinggi tercatat pada "
                    f"{hari_tertinggi['tanggal'].strftime('%d-%m-%Y')}, "
                    f"sebanyak "
                    f"{format_angka(hari_tertinggi['Video Views'])} views."
                )

                st.dataframe(
                    views_harian_detail.head(10),
                    use_container_width=True,
                    hide_index=True
                )

            if "is_lonjakan" in df_bq4.columns:

                st.divider()

                st.subheader("Hari dengan Lonjakan Performa")

                nilai_lonjakan = (
                    df_bq4["is_lonjakan"]
                    .astype(str)
                    .str.lower()
                    .isin(["true", "1", "yes", "ya"])
                )

                df_lonjakan = df_bq4[
                    nilai_lonjakan
                ].copy()

                if df_lonjakan.empty:

                    st.info(
                        "Tidak ada hari yang terdeteksi sebagai "
                        "lonjakan pada periode yang dipilih."
                    )

                else:

                    kolom_tampil = [
                        kolom
                        for kolom in [
                            "tanggal",
                            "Video Views",
                            "Profile Views",
                            "Likes",
                            "Comments",
                            "Shares",
                            "is_lonjakan"
                        ]
                        if kolom in df_lonjakan.columns
                    ]

                    st.dataframe(
                        df_lonjakan[kolom_tampil].sort_values(
                            "tanggal",
                            ascending=False
                        ),
                        use_container_width=True,
                        hide_index=True
                    )

            st.caption(
                "Catatan: data TikTok merupakan agregat akun per hari, "
                "bukan data per video. Analisis ini menggambarkan pola "
                "performa akun selama periode yang dipilih dan tidak "
                "menunjukkan bahwa perubahan views disebabkan oleh "
                "promosi tertentu."
            )