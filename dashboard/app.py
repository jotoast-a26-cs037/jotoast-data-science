import streamlit as st
import pandas as pd
from pathlib import Path
from itertools import combinations
import base64
from PIL import Image
import altair as alt

ASSETS_DIR = Path(__file__).resolve().parent / "assets"
LOGO_PATH = ASSETS_DIR / "jotoast-logo.png"

try:
    ICON = Image.open(LOGO_PATH)
except Exception:
    ICON = "🥪"


# ==========================================
# 1. KONFIGURASI
# ==========================================

st.set_page_config(
    page_title="Dashboard Jotoast",
    page_icon=ICON,
    layout="wide"
)

# ==========================================
# 1B. TAMPILAN (SELARAS DENGAN WEB JOTOAST)
# ==========================================

MERAH = "#E10019"
TINTA = "#231A14"
REDUP = "#6B5E55"
GARIS = "#E8E0D5"
COKELAT = "#5A3A22"
EMAS = "#D9A21B"

WARNA_SERI = {"Likes": MERAH, "Comments": COKELAT, "Shares": EMAS}
PALET = [MERAH, COKELAT, EMAS, "#8C7B6B"]

try:
    LOGO_B64 = base64.b64encode(LOGO_PATH.read_bytes()).decode()
except Exception:
    LOGO_B64 = ""

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,800;9..144,900&family=Hanken+Grotesk:wght@400;500;600;700&display=swap');

html, body, .stApp, [data-testid="stSidebar"] {
    font-family: 'Hanken Grotesk', system-ui, sans-serif;
}
.stApp { background: #FBF7F0; }
.block-container { max-width: 1220px; padding-top: 2rem; }

h1, h2, h3, .jt-title {
    font-family: 'Fraunces', Georgia, serif !important;
    font-weight: 800 !important;
    color: #231A14;
    letter-spacing: -0.01em;
}

[data-testid="stSidebar"] {
    background: #F3ECE1;
    border-right: 1px solid #E8E0D5;
}

.jt-header { display: flex; align-items: center; gap: 1.1rem; margin-bottom: .6rem; }
.jt-header img { height: 76px; width: auto; }
.jt-kicker {
    color: #E10019; font-weight: 700; font-size: .8rem;
    letter-spacing: .09em; text-transform: uppercase; margin-bottom: .2rem;
}
.jt-title { font-size: 2.5rem; line-height: 1.05; margin: 0; font-weight: 900 !important; }

button[data-baseweb="tab"] { font-weight: 600; }
button[data-baseweb="tab"][aria-selected="true"] { color: #E10019; }
div[data-baseweb="tab-highlight"] { background-color: #E10019 !important; }
div[data-baseweb="tab-border"] { background-color: #E8E0D5 !important; }

[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #E8E0D5;
    border-radius: 14px; padding: 14px 18px;
}
.stButton > button, .stDownloadButton > button { border-radius: 10px; font-weight: 600; }
[data-testid="stDataFrame"] {
    border: 1px solid #E8E0D5; border-radius: 12px; overflow: hidden;
}
hr { border-color: #E8E0D5; }

/* ---- Paksa tema terang & kontras, apa pun tema bawaan Streamlit ---- */
:root, .stApp { color-scheme: light; }
.block-container { padding-top: 4rem; }

[data-testid="stHeader"] { background: #FBF7F0 !important; }
[data-testid="stHeader"] *, [data-testid="stToolbar"] * { color: #231A14 !important; }
[data-testid="stAppDeployButton"], .stDeployButton { display: none !important; }

.stApp, .stApp p, .stApp li, .stApp label, .stApp span, .stApp div,
[data-testid="stMarkdownContainer"] *, [data-testid="stWidgetLabel"] *,
[data-testid="stCaptionContainer"] *, [data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"] *, [data-testid="stSidebar"] * {
    color: #231A14;
}
[data-testid="stCaptionContainer"] *, [data-testid="stMetricLabel"] * { color: #6B5E55; }
h1, h2, h3, h4, .jt-title { color: #231A14 !important; }
.jt-kicker { color: #E10019 !important; }

/* Input, tanggal, dropdown */
[data-baseweb="input"], [data-baseweb="base-input"], [data-baseweb="select"] > div,
[data-testid="stDateInput"] input, input, textarea {
    background-color: #FFFFFF !important;
    color: #231A14 !important;
    border-color: #E8E0D5 !important;
}
[data-baseweb="input"], [data-baseweb="select"] > div { border: 1px solid #E8E0D5 !important; border-radius: 10px !important; }
[data-baseweb="select"] svg, [data-baseweb="input"] svg { fill: #6B5E55 !important; }
[data-baseweb="popover"] *, ul[role="listbox"], ul[role="listbox"] li {
    background-color: #FFFFFF !important; color: #231A14 !important;
}
[data-baseweb="tag"], [data-baseweb="tag"] * { background-color: #E10019 !important; color: #FFFFFF !important; }
.stApp span[data-tag], .stApp span[data-tag] * { color: #FFFFFF !important; }

/* Unggah file */
[data-testid="stFileUploaderDropzone"] {
    background: #FFFFFF !important; border: 1px dashed #D9CFC2 !important; border-radius: 12px !important;
}
[data-testid="stFileUploaderDropzone"] * { color: #231A14 !important; background: transparent; }
[data-testid="stFileUploaderDropzone"] button {
    background: #FFFFFF !important; border: 1px solid #D9CFC2 !important; border-radius: 10px !important;
}

/* Kartu metrik */
[data-testid="stMetricValue"] * { color: #231A14 !important; font-family: 'Fraunces', Georgia, serif; font-weight: 800; }

/* Kotak info: krem dengan garis merah */
[data-testid="stAlert"] {
    background: #F6ECDD !important;
    border: 1px solid #E8E0D5 !important;
    border-left: 4px solid #E10019 !important;
    border-radius: 12px !important;
}
[data-testid="stAlert"] * { background: transparent !important; color: #231A14 !important; }
[data-testid="stAlert"] svg { fill: #E10019 !important; }

/* Toolbar kecil di atas grafik/tabel */
[data-testid="stElementToolbar"] {
    background: #FFFFFF !important; border: 1px solid #E8E0D5 !important; border-radius: 10px !important;
}
[data-testid="stElementToolbar"] * { color: #6B5E55 !important; background: transparent !important; }
[data-testid="stElementToolbar"] svg { fill: #6B5E55 !important; }
[data-testid="stVerticalBlock"] { gap: 1rem; }

/* Tooltip grafik (Vega) */
#vg-tooltip-element, .vg-tooltip {
    background: #FFFFFF !important; color: #231A14 !important;
    border: 1px solid #E8E0D5 !important; border-radius: 10px !important;
    box-shadow: 0 4px 14px rgba(35,26,20,.12) !important;
    font-family: 'Hanken Grotesk', system-ui, sans-serif !important;
}
#vg-tooltip-element td, #vg-tooltip-element .key, #vg-tooltip-element .value { color: #231A14 !important; }
#vg-tooltip-element .key { color: #6B5E55 !important; }

/* Sembunyikan menu "..." bawaan Vega */
.vega-embed summary, .vega-embed .vega-actions { display: none !important; }

/* Tab */
button[data-baseweb="tab"] * { color: #6B5E55 !important; }
button[data-baseweb="tab"][aria-selected="true"] * { color: #E10019 !important; }
</style>
""",
    unsafe_allow_html=True,
)

if hasattr(st, "logo"):
    try:
        st.logo(str(LOGO_PATH))
    except Exception:
        pass


# ==========================================
# 1C. FORMAT ANGKA, TANGGAL, DAN GRAFIK BERMEREK
# ==========================================

BULAN_ID = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
            "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]

URUTAN_HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

HARI_EN_ID = {
    "Monday": "Senin", "Tuesday": "Selasa", "Wednesday": "Rabu",
    "Thursday": "Kamis", "Friday": "Jumat", "Saturday": "Sabtu",
    "Sunday": "Minggu",
}


def id_angka(nilai, desimal=0):
    """1234567.8 -> '1.234.568' (atau '1.234.567,8' bila desimal=1)."""
    if nilai is None or pd.isna(nilai):
        return "-"
    teks = f"{float(nilai):,.{desimal}f}"
    return teks.replace(",", "§").replace(".", ",").replace("§", ".")


def format_angka(nilai):
    return id_angka(nilai)


def format_rupiah(nilai):
    if nilai is None or pd.isna(nilai):
        return "-"
    return "Rp" + id_angka(nilai)


def format_desimal(nilai):
    return id_angka(nilai, 1)


def tgl_id(nilai):
    """Timestamp -> '04 Apr 2026'."""
    waktu = pd.to_datetime(nilai, errors="coerce")
    if pd.isna(waktu):
        return "-"
    return f"{waktu.day:02d} {BULAN_ID[waktu.month - 1]} {waktu.year}"


# Label sumbu tanggal berbahasa Indonesia (Mei, Agu, Okt, Des).
BULAN_EXPR = (
    "replace(replace(replace(replace("
    "timeFormat(datum.value, '%d %b'), 'May', 'Mei'), 'Aug', 'Agu'), "
    "'Oct', 'Okt'), 'Dec', 'Des')"
)

# Angka sumbu Y memakai titik sebagai pemisah ribuan.
FORMAT_ID = (
    "replace(replace(replace(datum.label, regexp(',', 'g'), '#'), "
    "regexp('[.]', 'g'), ','), regexp('#', 'g'), '.')"
)

if not hasattr(st, "_jt_bar_asli"):
    st._jt_bar_asli = st.bar_chart
    st._jt_line_asli = st.line_chart


def _ke_frame(data):
    if isinstance(data, pd.DataFrame) and data.shape[1] == 1:
        data = data.iloc[:, 0]
    if not isinstance(data, pd.Series) or isinstance(data.index, pd.MultiIndex):
        return None
    df = data.reset_index()
    if df.shape[1] != 2:
        return None
    judul_x = str(data.index.name) if data.index.name is not None else ""
    judul_y = str(data.name) if data.name is not None else ""
    df.columns = ["x", "y"]
    return df, judul_x, judul_y


def _gaya(chart, tinggi=300):
    return (
        chart.properties(
            height=tinggi, width="container", background="rgba(0,0,0,0)",
            padding={"left": 8, "right": 14, "top": 8, "bottom": 4},
        )
        .configure_view(stroke=None)
        .configure_axis(
            labelColor=REDUP, titleColor=REDUP, domainColor=GARIS,
            gridColor=GARIS, tickColor=GARIS, labelFont="Hanken Grotesk",
        )
        .configure_legend(
            labelColor=TINTA, labelFont="Hanken Grotesk", labelFontSize=12,
            symbolType="stroke",
        )
    )


def _tampil(chart):
    try:
        st.altair_chart(chart, theme=None, width="stretch")
    except TypeError:
        st.altair_chart(chart, theme=None, use_container_width=True)


def _format_y(df):
    try:
        besar = float(pd.to_numeric(df["y"], errors="coerce").abs().max()) >= 10
    except Exception:
        besar = True
    return ",.0f" if besar else ",.2~f"


def _sumbu_y(df, mendatar=False):
    if mendatar:
        return alt.Axis(format=_format_y(df), labelExpr=FORMAT_ID, tickCount=6)
    try:
        besar = float(pd.to_numeric(df["y"], errors="coerce").abs().max())
    except Exception:
        besar = 1e7
    # Lebar minimum sumbu supaya angka besar tidak terpotong di sisi kiri.
    if besar >= 1e7:
        lebar = 84
    elif besar >= 1e6:
        lebar = 74
    elif besar >= 1e5:
        lebar = 62
    elif besar >= 1e3:
        lebar = 50
    else:
        lebar = 34
    return alt.Axis(format=_format_y(df), labelExpr=FORMAT_ID, minExtent=lebar)


def _sumbu_tanggal():
    return alt.Axis(labelExpr=BULAN_EXPR, labelAngle=0, tickCount=8)


def bar_merk(data, *args, **kwargs):
    horizontal = kwargs.pop("horizontal", False)
    hasil = _ke_frame(data)
    if hasil is None:
        return st._jt_bar_asli(data, *args, **kwargs)
    df, judul_x, judul_y = hasil
    df["x"] = df["x"].astype(str)
    tooltip = [
        alt.Tooltip("x:N", title=judul_x or "Kategori"),
        alt.Tooltip("y:Q", title=judul_y or "Nilai", format=",.2~f"),
    ]

    if horizontal:
        batang = alt.Chart(df).mark_bar(
            color=MERAH, cornerRadiusTopRight=4, cornerRadiusBottomRight=4
        ).encode(
            y=alt.Y("x:N", sort=None, title=None, axis=alt.Axis(labelLimit=460)),
            x=alt.X("y:Q", title=None, axis=_sumbu_y(df, mendatar=True)),
            tooltip=tooltip,
        )
        angka = alt.Chart(df).mark_text(
            align="left", dx=5, color=TINTA, fontSize=12
        ).encode(
            y=alt.Y("x:N", sort=None),
            x=alt.X("y:Q"),
            text=alt.Text("y:Q", format=",.0f"),
        )
        _tampil(_gaya(batang + angka, max(220, 34 * len(df) + 40)))
        return

    banyak = len(df) > 7 or df["x"].str.len().max() * len(df) > 70
    chart = alt.Chart(df).mark_bar(
        color=MERAH, cornerRadiusTopLeft=4, cornerRadiusTopRight=4
    ).encode(
        x=alt.X(
            "x:N", sort=None, title=None,
            axis=alt.Axis(labelAngle=-35 if banyak else 0, labelLimit=260),
        ),
        y=alt.Y("y:Q", title=None, axis=_sumbu_y(df)),
        tooltip=tooltip,
    )
    _tampil(_gaya(chart))


def _line_banyak_seri(data):
    """Grafik garis untuk beberapa kolom sekaligus (mis. Likes, Comments, Shares)."""
    df = data.copy()
    df.index.name = "tanggal"
    panjang = df.reset_index().melt(
        id_vars="tanggal", var_name="seri", value_name="y"
    )
    waktu = pd.to_datetime(panjang["tanggal"], errors="coerce")
    if waktu.isna().any():
        return False
    panjang["x"] = waktu
    panjang["tgl"] = panjang["x"].map(tgl_id)
    seri = [str(s) for s in df.columns]
    panjang["seri"] = panjang["seri"].astype(str)
    warna = [WARNA_SERI.get(s, PALET[i % len(PALET)]) for i, s in enumerate(seri)]

    chart = alt.Chart(panjang).mark_line(
        strokeWidth=2.2, point=alt.OverlayMarkDef(size=20)
    ).encode(
        x=alt.X("x:T", title=None, axis=_sumbu_tanggal()),
        y=alt.Y("y:Q", title=None, axis=_sumbu_y(panjang)),
        color=alt.Color(
            "seri:N",
            scale=alt.Scale(domain=seri, range=warna),
            legend=alt.Legend(orient="top", title=None),
        ),
        tooltip=[
            alt.Tooltip("tgl:N", title="Tanggal"),
            alt.Tooltip("seri:N", title="Metrik"),
            alt.Tooltip("y:Q", title="Jumlah", format=",.0f"),
        ],
    )
    _tampil(_gaya(chart))
    return True


def line_merk(data, *args, **kwargs):
    if (
        isinstance(data, pd.DataFrame)
        and data.shape[1] > 1
        and not isinstance(data.index, pd.MultiIndex)
    ):
        if _line_banyak_seri(data):
            return
        return st._jt_line_asli(data, *args, **kwargs)

    hasil = _ke_frame(data)
    if hasil is None:
        return st._jt_line_asli(data, *args, **kwargs)
    df, judul_x, judul_y = hasil
    waktu = pd.to_datetime(df["x"], errors="coerce")
    if waktu.notna().all():
        df["x"] = waktu
        df["tgl"] = waktu.map(tgl_id)
        sumbu_x = alt.X("x:T", title=None, axis=_sumbu_tanggal())
        tip_x = alt.Tooltip("tgl:N", title=judul_x or "Tanggal")
    else:
        df["x"] = df["x"].astype(str)
        sumbu_x = alt.X("x:N", sort=None, title=None)
        tip_x = alt.Tooltip("x:N", title=judul_x or "Kategori")
    chart = alt.Chart(df).mark_line(
        color=MERAH, strokeWidth=2.5,
        point=alt.OverlayMarkDef(color=MERAH, size=28),
    ).encode(
        x=sumbu_x,
        y=alt.Y("y:Q", title=None, axis=_sumbu_y(df)),
        tooltip=[tip_x, alt.Tooltip("y:Q", title=judul_y or "Nilai", format=",.2~f")],
    )
    _tampil(_gaya(chart))


st.bar_chart = bar_merk
st.line_chart = line_merk


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "02_Data_Cleaning"

TRANSAKSI_LEVEL_PATH = DATA_DIR / "transaksi_level.csv"
TRANSAKSI_PATH = DATA_DIR / "transaksi_prepared.csv"
MENU_PATH = DATA_DIR / "menu_prepared.csv"
TIKTOK_PATH = DATA_DIR / "tiktok_prepared.csv"


# ==========================================
# 2. FUNGSI BANTU
# ==========================================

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


def tampil_tabel(data, format_kolom=None):
    """Tabel dengan angka dan tanggal berformat Indonesia (urutan tetap numerik)."""
    if format_kolom:
        format_kolom = {k: f for k, f in format_kolom.items() if k in data.columns}
        objek = data.style.format(format_kolom, na_rep="-")
    else:
        objek = data
    try:
        st.dataframe(objek, hide_index=True, width="stretch")
    except Exception:
        st.dataframe(objek, hide_index=True, use_container_width=True)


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


def _input_tanggal(label, **kwargs):
    try:
        return st.date_input(label, format="DD/MM/YYYY", **kwargs)
    except TypeError:
        return st.date_input(label, **kwargs)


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
        tanggal_awal = _input_tanggal(
            "Tanggal awal",
            value=tanggal_min,
            min_value=tanggal_min,
            max_value=tanggal_max,
            key=f"{key}_awal_{tanggal_min}_{tanggal_max}"
        )

    with col2:
        tanggal_akhir = _input_tanggal(
            "Tanggal akhir",
            value=tanggal_max,
            min_value=tanggal_min,
            max_value=tanggal_max,
            key=f"{key}_akhir_{tanggal_min}_{tanggal_max}"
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
# 2B. PENGOLAHAN FILE MENTAH YANG DIUNGGAH
# ==========================================

BULAN_UNGGAH = {
    "januari": 1, "februari": 2, "maret": 3, "april": 4, "mei": 5,
    "juni": 6, "juli": 7, "agustus": 8, "september": 9, "oktober": 10,
    "november": 11, "desember": 12,
    "january": 1, "february": 2, "march": 3, "may": 5, "june": 6,
    "july": 7, "august": 8, "october": 10, "december": 12,
}


def baca_unggahan(berkas, wajib, nama):
    """Baca CSV (pemisah koma atau titik koma) dan periksa kolom wajib."""
    try:
        berkas.seek(0)
        data = pd.read_csv(berkas, sep=None, engine="python",
                           encoding="utf-8-sig")
    except Exception:
        st.error(f"{nama} tidak bisa dibaca. Pastikan formatnya CSV.")
        st.stop()

    data.columns = [str(k).strip() for k in data.columns]
    kurang = [k for k in wajib if k not in data.columns]
    if kurang:
        st.error(
            f"{nama} sepertinya bukan file yang benar. "
            f"Kolom yang tidak ditemukan: {', '.join(kurang)}."
        )
        st.stop()
    return data


def ke_tanggal(kolom):
    """Terima 2026-09-01 maupun 01/09/2026."""
    teks = kolom.astype(str).str.strip()
    hasil = pd.to_datetime(teks, format="%Y-%m-%d", errors="coerce")
    if hasil.isna().all():
        hasil = pd.to_datetime(teks, dayfirst=True, errors="coerce")
    return hasil


def olah_transaksi(berkas):
    """Dari ekspor kasir (satu baris per menu) menjadi dua tabel dashboard."""
    data = baca_unggahan(
        berkas,
        ["id_transaksi", "tanggal", "jam", "menu_id", "qty",
         "subtotal", "total", "nama_metode_bayar", "status"],
        "File transaksi",
    )
    data = data[data["status"].astype(str).str.lower().str.strip() == "completed"].copy()
    data["tanggal"] = ke_tanggal(data["tanggal"])
    data = data.dropna(subset=["id_transaksi", "tanggal"])
    if data.empty:
        st.error("File transaksi tidak berisi transaksi 'completed' yang bisa dibaca.")
        st.stop()

    per_transaksi = data.drop_duplicates("id_transaksi")[
        ["id_transaksi", "tanggal", "jam", "total",
         "nama_metode_bayar", "status"]
    ].copy()
    per_transaksi["hari"] = per_transaksi["tanggal"].dt.day_name()
    per_transaksi["jam_ke"] = pd.to_numeric(
        per_transaksi["jam"].astype(str).str.split(r"[:.]", regex=True).str[0],
        errors="coerce",
    )
    return per_transaksi, data


def urai_tanggal_tiktok(kolom, tahun_terakhir):
    """Ekspor TikTok menulis '23 November' tanpa tahun, urut lama ke baru."""
    pasangan = []
    for teks in kolom.astype(str):
        bagian = teks.strip().split()
        try:
            pasangan.append((BULAN_UNGGAH[bagian[1].lower()], int(bagian[0])))
        except (IndexError, KeyError, ValueError):
            pasangan.append(None)

    hasil = [pd.NaT] * len(pasangan)
    tahun = tahun_terakhir
    # Statistik tidak mungkin berasal dari masa depan
    akhir = next((x for x in reversed(pasangan) if x is not None), None)
    hari_ini = pd.Timestamp.today()
    if akhir and tahun == hari_ini.year and akhir > (hari_ini.month, hari_ini.day):
        tahun -= 1
    sebelumnya = None
    for i in range(len(pasangan) - 1, -1, -1):
        if pasangan[i] is None:
            continue
        if sebelumnya is not None and pasangan[i] > sebelumnya:
            tahun -= 1
        sebelumnya = pasangan[i]
        hasil[i] = pd.to_datetime(
            f"{tahun}-{pasangan[i][0]:02d}-{pasangan[i][1]:02d}", errors="coerce"
        )
    return pd.to_datetime(pd.Series(hasil, index=kolom.index))


def olah_tiktok(berkas, tahun_terakhir):
    data = baca_unggahan(
        berkas,
        ["Date", "Video Views", "Profile Views", "Likes", "Comments", "Shares"],
        "File TikTok",
    )
    data["tanggal"] = urai_tanggal_tiktok(data["Date"], tahun_terakhir)
    if data["tanggal"].isna().all():
        st.error("Tanggal di file TikTok tidak bisa dibaca (contoh: 23 November).")
        st.stop()

    views = pd.to_numeric(data["Video Views"], errors="coerce").fillna(0)
    q1, q3 = views.quantile(0.25), views.quantile(0.75)
    data["is_lonjakan"] = views > q3 + 1.5 * (q3 - q1)
    data["comments_bersih"] = pd.to_numeric(
        data["Comments"], errors="coerce"
    ).fillna(0).clip(lower=0)
    return data


# ==========================================
# 3. JUDUL DASHBOARD
# ==========================================

_logo_html = (
    f'<img src="data:image/png;base64,{LOGO_B64}" alt="Jotoast">' if LOGO_B64 else ""
)
st.markdown(
    f"""
<div class="jt-header">
  {_logo_html}
  <div>
    <div class="jt-kicker">Jotoast &middot; Data Science</div>
    <div class="jt-title">Dashboard Data Science Jotoast</div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

st.write(
    "Dashboard ini menampilkan ringkasan penjualan "
    "dan hasil analisis data untuk mendukung promosi Jotoast."
)


# ==========================================
# 4. MEMBACA DATA
# ==========================================

with st.sidebar:
    st.header("Perbarui data")
    st.write(
        "Punya data baru? Unggah file CSV apa adanya, "
        "tidak perlu diubah dulu. Kalau tidak diisi, "
        "dashboard memakai data yang sudah ada."
    )
    unggah_transaksi = st.file_uploader(
        "1. Data transaksi (detail_transaksi.csv)",
        type="csv", key="unggah_transaksi")
    unggah_menu = st.file_uploader(
        "2. Daftar menu (menu.csv)", type="csv", key="unggah_menu")
    unggah_tiktok = st.file_uploader(
        "3. Statistik TikTok (Overview.csv)",
        type="csv", key="unggah_tiktok")
    tahun_tiktok = None
    if unggah_tiktok is not None:
        hari_ini = pd.Timestamp.today()
        tahun_tiktok = int(st.number_input(
            "Tahun tanggal terakhir di file TikTok",
            min_value=2020, max_value=hari_ini.year, value=hari_ini.year,
            help="File TikTok tidak mencantumkan tahun.",
        ))
    st.caption(
        "Data yang diunggah hanya tampil di layarmu dan hilang "
        "saat halaman dimuat ulang."
    )

try:
    if unggah_transaksi is not None:
        df_transaksi_level, df_transaksi = olah_transaksi(unggah_transaksi)
    else:
        df_transaksi_level = baca_data(TRANSAKSI_LEVEL_PATH, None)
        df_transaksi = baca_data(TRANSAKSI_PATH, None)

    if unggah_menu is not None:
        df_menu = baca_unggahan(
            unggah_menu, ["id", "nama_menu", "nama_kategori", "hpp"],
            "File menu")
    else:
        df_menu = baca_data(MENU_PATH, None)

    if unggah_tiktok is not None:
        df_tiktok = olah_tiktok(unggah_tiktok, tahun_tiktok)
    else:
        df_tiktok = baca_data(TIKTOK_PATH, None)

except FileNotFoundError as e:
    st.error(str(e))
    st.info(
        "Pastikan semua file CSV berada di folder "
        "02_Data_Cleaning dan nama file sudah sesuai."
    )
    st.stop()

if unggah_transaksi is not None or unggah_menu is not None:
    id_terjual = pd.to_numeric(df_transaksi["menu_id"], errors="coerce").dropna()
    id_menu = pd.to_numeric(df_menu["id"], errors="coerce")
    tidak_dikenal = sorted(set(id_terjual[~id_terjual.isin(id_menu)].astype(int)))
    if tidak_dikenal:
        st.warning(
            "Ada menu di data transaksi yang belum ada di daftar menu "
            f"(id: {', '.join(map(str, tidak_dikenal))}). "
            "Unggah juga daftar menu terbaru."
        )

if any(f is not None for f in [unggah_transaksi, unggah_menu, unggah_tiktok]):
    st.sidebar.info("Sedang menampilkan data yang kamu unggah.")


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

# Nama hari di data berbahasa Inggris, ditampilkan dalam bahasa Indonesia.
if "hari" in df_transaksi_level.columns:
    df_transaksi_level["hari"] = df_transaksi_level["hari"].map(
        lambda h: HARI_EN_ID.get(h, h)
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

NAMA_KOLOM_OVERVIEW = {
    "id_transaksi": "ID Transaksi",
    "tanggal": "Tanggal",
    "jam": "Jam",
    "total": "Total",
    "nama_metode_bayar": "Metode Bayar",
    "status": "Status",
    "hari": "Hari",
}

with tab_overview:

    st.header("Overview Penjualan")

    st.caption(
        "Ringkasan penjualan dari seluruh transaksi."
    )

    df_overview = tampilkan_filter_tanggal(
        df_transaksi_level,
        "tanggal",
        "overview"
    )

    if df_overview is not None:

        if "hari" in df_overview.columns:

            ada = set(df_overview["hari"].dropna().unique().tolist())
            daftar_hari = [h for h in URUTAN_HARI if h in ada] + sorted(
                ada - set(URUTAN_HARI)
            )

            hari_dipilih = st.multiselect(
                "Pilih hari",
                options=daftar_hari,
                default=daftar_hari,
                key=f"overview_hari_{'_'.join(daftar_hari)}"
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
                key=f"overview_metode_{'_'.join(map(str, daftar_metode))}"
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

        tabel_overview = (
            df_overview
            .drop(columns=["datetime", "jam_ke"], errors="ignore")
            .replace({"status": {"completed": "Selesai"}})
            .rename(columns=NAMA_KOLOM_OVERVIEW)
        )

        tampil_tabel(
            tabel_overview,
            {"Tanggal": tgl_id, "Total": format_rupiah}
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

            jumlah_top_menu = jumlah_menu_tersedia
            if jumlah_menu_tersedia > 1:
                jumlah_top_menu = st.slider(
                    "Jumlah menu yang ditampilkan",
                    min_value=1,
                    max_value=jumlah_menu_tersedia,
                    value=min(10, jumlah_menu_tersedia),
                    step=1,
                    key=f"bq1_top_menu_{jumlah_menu_tersedia}"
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

            tampil_tabel(
                tabel_menu,
                {
                    "Jumlah Terjual": format_angka,
                    "Jumlah Transaksi": format_angka,
                    "Omzet": format_rupiah,
                    "Estimasi HPP": format_rupiah,
                    "Estimasi Laba Kotor": format_rupiah,
                }
            )

            st.caption(
                "Estimasi laba kotor dihitung dari subtotal "
                "dikurangi estimasi HPP berdasarkan data menu. "
                "Nilai ini belum memperhitungkan biaya operasional "
                "lainnya dan menggunakan HPP yang tersedia pada data menu."
            )

            tanpa_menu = df_transaksi_level[
                ~df_transaksi_level["id_transaksi"].isin(
                    df_transaksi.dropna(
                        subset=["menu_id", "qty", "subtotal"]
                    )["id_transaksi"]
                )
            ]
            if not tanpa_menu.empty:
                st.caption(
                    "Catatan data: pada keseluruhan periode data, terdapat "
                    f"{format_angka(len(tanpa_menu))} transaksi senilai "
                    f"{format_rupiah(tanpa_menu['total'].sum())} yang tidak "
                    "memiliki rincian menu. Transaksi tersebut tetap dihitung "
                    "pada Overview dan BQ2, tetapi tidak pada BQ1."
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

    penjualan_hari = (
        df_bq2
        .groupby("hari")
        .agg(
            jumlah_transaksi=("id_transaksi", "nunique"),
            omzet=("total", "sum")
        )
        .reindex(URUTAN_HARI, fill_value=0)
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

    tampil_tabel(
        tabel_perbandingan,
        {
            "Jumlah Transaksi": format_angka,
            "Total Omzet": format_rupiah,
            "Jumlah Hari": format_angka,
            "Rata-rata Transaksi per Hari": format_desimal,
            "Rata-rata Omzet per Hari": format_rupiah,
        }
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

        jumlah_top_pasangan = jumlah_pasangan_tersedia
        if jumlah_pasangan_tersedia > 1:
            jumlah_top_pasangan = st.slider(
                "Jumlah pasangan menu yang ditampilkan",
                min_value=1,
                max_value=jumlah_pasangan_tersedia,
                value=min(10, jumlah_pasangan_tersedia),
                step=1,
                key=f"bq3_top_pasangan_{jumlah_pasangan_tersedia}"
            )

        top_pasangan = hasil_pasangan.head(
            jumlah_top_pasangan
        ).copy()

        top_pasangan["Pasangan Menu"] = (
            top_pasangan["Menu A"]
            + " + "
            + top_pasangan["Menu B"]
        )

        # Batang mendatar supaya nama pasangan menu terbaca utuh.
        st.bar_chart(
            top_pasangan.set_index("Pasangan Menu")[
                "Jumlah Transaksi Bersama"
            ],
            horizontal=True
        )

        st.divider()

        st.subheader("Tabel Analisis Pasangan Menu")

        tampil_tabel(
            top_pasangan[
                ["Menu A", "Menu B", "Jumlah Transaksi Bersama"]
            ],
            {"Jumlah Transaksi Bersama": format_angka}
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
                    f"{tgl_id(hari_tertinggi['tanggal'])}, "
                    f"sebanyak "
                    f"{format_angka(hari_tertinggi['Video Views'])} views."
                )

                tampil_tabel(
                    views_harian_detail.head(10).rename(
                        columns={"tanggal": "Tanggal"}
                    ),
                    {"Tanggal": tgl_id, "Video Views": format_angka}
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

                    # Semua baris di sini sudah lonjakan, jadi kolom
                    # is_lonjakan tidak perlu ditampilkan lagi.
                    kolom_tampil = [
                        kolom
                        for kolom in [
                            "tanggal",
                            "Video Views",
                            "Profile Views",
                            "Likes",
                            "Comments",
                            "Shares"
                        ]
                        if kolom in df_lonjakan.columns
                    ]

                    tabel_lonjakan = (
                        df_lonjakan[kolom_tampil]
                        .sort_values("tanggal", ascending=False)
                        .rename(columns={"tanggal": "Tanggal"})
                    )

                    tampil_tabel(
                        tabel_lonjakan,
                        {
                            "Tanggal": tgl_id,
                            "Video Views": format_angka,
                            "Profile Views": format_angka,
                            "Likes": format_angka,
                            "Comments": format_angka,
                            "Shares": format_angka,
                        }
                    )

            st.caption(
                "Catatan: data TikTok merupakan agregat akun per hari, "
                "bukan data per video. Analisis ini menggambarkan pola "
                "performa akun selama periode yang dipilih dan tidak "
                "menunjukkan bahwa perubahan views disebabkan oleh "
                "promosi tertentu."
            )