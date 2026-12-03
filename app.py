
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Data Analysis Dashboard")
st.write("Dashboard analisis data penjualan menggunakan Python.")

# Membaca data
data = pd.read_csv("data/sales_data.csv")
data["total"] = data["harga"] * data["jumlah"]

# Format Rupiah
def rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")

# Filter produk
st.sidebar.header("Filter Data")

daftar_produk = sorted(data["produk"].unique())

produk_dipilih = st.sidebar.multiselect(
    "Pilih Produk",
    options=daftar_produk,
    default=daftar_produk
)

# Memfilter data
data_filter = data[
    data["produk"].isin(produk_dipilih)
]

st.subheader("Ringkasan Penjualan")

if data_filter.empty:
    st.warning("Silakan pilih minimal satu produk.")
else:
    total_transaksi = len(data_filter)
    total_barang = data_filter["jumlah"].sum()
    total_pendapatan = data_filter["total"].sum()

    produk = data_filter.groupby("produk")["jumlah"].sum()
    produk_terlaris = produk.idxmax()

    # Menampilkan ringkasan
    kolom1, kolom2, kolom3, kolom4 = st.columns(4)

    kolom1.metric("Transaksi", total_transaksi)
    kolom2.metric("Barang Terjual", total_barang)
    kolom3.metric("Pendapatan", rupiah(total_pendapatan))
    kolom4.metric("Produk Terlaris", produk_terlaris)

    st.divider()

    # Membuat dua grafik
    kolom_grafik1, kolom_grafik2 = st.columns(2)

    with kolom_grafik1:
        st.subheader("Jumlah Barang Terjual")

        fig1, ax1 = plt.subplots(figsize=(7, 4))

        produk.sort_values(ascending=False).plot(
            kind="bar",
            ax=ax1
        )

        ax1.set_xlabel("Produk")
        ax1.set_ylabel("Jumlah Terjual")
        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig1)
        plt.close(fig1)

    with kolom_grafik2:
        st.subheader("Pendapatan per Produk")

        pendapatan = data_filter.groupby("produk")["total"].sum()
        pendapatan = pendapatan.sort_values(ascending=False)

        fig2, ax2 = plt.subplots(figsize=(7, 4))

        pendapatan.plot(
            kind="bar",
            ax=ax2
        )

        ax2.set_xlabel("Produk")
        ax2.set_ylabel("Pendapatan (Rp)")
        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig2)
        plt.close(fig2)

    st.divider()

    # Tabel transaksi
    st.subheader("Data Penjualan")

    st.dataframe(
        data_filter,
        use_container_width=True
    )
