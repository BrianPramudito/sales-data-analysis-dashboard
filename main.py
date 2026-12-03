
import pandas as pd
import matplotlib.pyplot as plt


def baca_data():
    return pd.read_csv("data/sales_data.csv")


def hitung_penjualan(data):
    data["total"] = data["harga"] * data["jumlah"]
    return data


def tampilkan_ringkasan(data):
    jumlah_transaksi = len(data)
    total_barang = data["jumlah"].sum()
    total_pendapatan = data["total"].sum()

    produk = data.groupby("produk")["jumlah"].sum()
    produk = produk.sort_values(ascending=False)

    print("=" * 45)
    print("       SALES DATA ANALYSIS DASHBOARD")
    print("=" * 45)
    print("Jumlah transaksi       :", jumlah_transaksi)
    print("Total barang terjual   :", total_barang)
    print("Total pendapatan       : Rp", total_pendapatan)
    print("Produk paling laris    :", produk.index[0])
    print("Jumlah produk terlaris :", produk.iloc[0])
    print("=" * 45)

    return produk


def simpan_grafik(produk):
    plt.figure(figsize=(10, 6))
    produk.plot(kind="bar")

    plt.title("SALES DATA ANALYSIS")
    plt.xlabel("Nama Produk")
    plt.ylabel("Jumlah Terjual")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        "output/grafik_penjualan.png",
        dpi=300,
        bbox_inches="tight"
    )

    print("Grafik berhasil disimpan!")
    plt.show()




def simpan_laporan(data):
    laporan = data.groupby("produk").agg(
        jumlah_terjual=("jumlah", "sum"),
        total_pendapatan=("total", "sum")
    ).reset_index()

    laporan = laporan.sort_values(
        by="total_pendapatan",
        ascending=False
    )

    laporan["total_pendapatan"] = laporan["total_pendapatan"].apply(
        lambda angka: f"Rp {angka:,.0f}".replace(",", ".")
    )

    laporan.to_csv(
        "output/laporan_penjualan.csv",
        index=False
    )

    print("Laporan CSV berhasil disimpan!")

    laporan.to_csv(
        "output/laporan_penjualan.csv",
        index=False
    )

    print("Laporan CSV berhasil disimpan!")


def main():
    data = baca_data()
    data = hitung_penjualan(data)
    produk = tampilkan_ringkasan(data)
    simpan_grafik(produk)
    simpan_laporan(data)


if __name__ == "__main__":
    main()
