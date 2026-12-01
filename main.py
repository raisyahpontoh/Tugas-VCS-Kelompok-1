import random


def buat_angka_rahasia(batas_bawah=1, batas_atas=100):
    """Membangkitkan angka rahasia acak dalam rentang tertentu."""
    return random.randint(batas_bawah, batas_atas)


def tampilkan_menu():
    print("\n=== GAME TEBAK ANGKA KELOMPOK 1 ===")
    print("1. Mulai Bermain")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            rahasia = buat_angka_rahasia(1, 100)
            print(f"[DEBUG] Angka rahasia sementara: {rahasia}")
            print("Menunggu integrasi fitur tebakan, petunjuk, dan level.")
        elif pilihan == "0":
            print("Terima kasih sudah bermain.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()

def minta_tebakan(batas_bawah=1, batas_atas=100):
    """Meminta input tebakan pemain dan memvalidasi agar valid."""
    while True:
        tebakan_str = input(f"Masukkan tebakan ({batas_bawah}-{batas_atas}): ").strip()

        if not tebakan_str:
            print("Input tidak boleh kosong. Silakan masukkan angka.")
            continue

        try:
            tebakan = int(tebakan_str)
        except ValueError:
            print("Input harus berupa angka bulat (contoh: 42).")
            continue

        if tebakan < batas_bawah or tebakan > batas_atas:
            print(f"Angka harus berada di antara {batas_bawah} dan {batas_atas}.")
            continue

        return tebakan