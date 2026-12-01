import random

LEVEL = {
    "1": ("Mudah", 1, 50, 10),
    "2": ("Sedang", 1, 100, 7),
    "3": ("Sulit", 1, 200, 5),
}


def buat_angka_rahasia(batas_bawah=1, batas_atas=100):
    """Membangkitkan angka rahasia acak dalam rentang tertentu."""
    return random.randint(batas_bawah, batas_atas)


def tampilkan_menu():
    """Menampilkan menu utama permainan."""
    print("\n=== GAME TEBAK ANGKA KELOMPOK 1 ===")
    print("1. Mulai Bermain")
    print("0. Keluar")


def pilih_level():
    """Meminta pemain memilih level dan mengembalikan (nama, batas_bawah, batas_atas, maks_percobaan)."""
    print("\n=== PILIH LEVEL KESULITAN ===")
    for kode, (nama, bawah, atas, percobaan) in LEVEL.items():
        print(f"{kode}. {nama} (Angka {bawah} - {atas}, {percobaan} percobaan)")

    while True:
        pilihan = input("Pilih level (1/2/3): ").strip()
        if pilihan in LEVEL:
            nama, bawah, atas, percobaan = LEVEL[pilihan]
            print(f"Level {nama} dipilih!")
            return nama, bawah, atas, percobaan
        print("Pilihan tidak valid. Masukkan 1, 2, atau 3.")


def minta_tebakan(batas_bawah, batas_atas):
    """Meminta input tebakan pemain dan memvalidasi agar berupa angka bulat dalam rentang."""
    while True:
        tebakan_str = input(f"Masukkan tebakan ({batas_bawah}-{batas_atas}): ").strip()

        if not tebakan_str:
            print("Input tidak boleh kosong. Silakan masukkan angka.")
            continue

        try:
            tebakan = int(tebakan_str)
        except ValueError:
            print("Input harus berupa angka bulat (contoh: 25).")
            continue

        if tebakan < batas_bawah or tebakan > batas_atas:
            print(f"Angka harus berada di antara {batas_bawah} dan {batas_atas}.")
            continue

        return tebakan


def cek_tebakan(tebakan, angka_rahasia):
    """Memberikan petunjuk apakah tebakan terlalu kecil, terlalu besar, atau benar."""
    if tebakan < angka_rahasia:
        return "terlalu_kecil", "Terlalu kecil! Coba angka yang lebih besar."
    if tebakan > angka_rahasia:
        return "terlalu_besar", "Terlalu besar! Coba angka yang lebih kecil."
    return "benar", "Selamat! Tebakanmu benar!"


def hitung_skor_dan_status(jumlah_percobaan, maks_percobaan, berhasil_menebak):
    """Menghitung skor akhir dan mengembalikan (status, skor, pesan_hasil)."""
    if berhasil_menebak:
        sisa_percobaan = maks_percobaan - jumlah_percobaan
        skor = max(10, (sisa_percobaan + 1) * 10)
        pesan = (
            f"Status: MENANG! Kamu menebak dalam {jumlah_percobaan} percobaan. "
            f"Skor akhir: {skor}"
        )
        return "MENANG", skor, pesan

    pesan = (
        f"Status: KALAH! Kesempatan habis ({maks_percobaan} percobaan). "
        f"Skor akhir: 0"
    )
    return "KALAH", 0, pesan


def tanya_main_lagi():
    """Menanyakan apakah pemain ingin bermain lagi (True/False)."""
    while True:
        jawaban = input("\nApakah ingin main lagi? (y/t): ").strip().lower()
        if jawaban in ("y", "ya"):
            return True
        if jawaban in ("t", "tidak"):
            return False
        print("Input tidak valid. Masukkan 'y' untuk ya atau 't' untuk tidak.")


def mainkan_satu_ronde(nama_level, batas_bawah, batas_atas, maks_percobaan):
    """Menjalankan satu ronde penuh permainan tebak angka."""
    angka_rahasia = buat_angka_rahasia(batas_bawah, batas_atas)
    jumlah_percobaan = 0
    berhasil_menebak = False

    print(f"\n--- Ronde Dimulai ({nama_level}) ---")

    while jumlah_percobaan < maks_percobaan:
        jumlah_percobaan += 1
        sisa_termasuk_ini = maks_percobaan - jumlah_percobaan + 1
        print(
            f"\nPercobaan ke-{jumlah_percobaan}/{maks_percobaan} "
            f"(sisa kesempatan termasuk ini: {sisa_termasuk_ini})"
        )
        tebakan = minta_tebakan(batas_bawah, batas_atas)
        status_tebakan, pesan_petunjuk = cek_tebakan(tebakan, angka_rahasia)
        print(pesan_petunjuk)

        if status_tebakan == "benar":
            berhasil_menebak = True
            break

    _, _, pesan_hasil = hitung_skor_dan_status(
        jumlah_percobaan, maks_percobaan, berhasil_menebak
    )
    print("\n" + pesan_hasil)
    if not berhasil_menebak:
        print(f"Angka rahasianya adalah: {angka_rahasia}")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            nama_level, batas_bawah, batas_atas, maks_percobaan = pilih_level()
            while True:
                mainkan_satu_ronde(
                    nama_level, batas_bawah, batas_atas, maks_percobaan
                )
                if not tanya_main_lagi():
                    break
        elif pilihan == "0":
            print("Terima kasih sudah bermain.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()