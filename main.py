import random


def buat_angka_rahasia(batas_atas=100):
    """Kerangka awal: membangkitkan angka acak."""
    return random.randint(1, batas_atas)


def tampilkan_menu():
    print("\n=== GAME TEBAK ANGKA KELOMPOK 1 ===")
    print("1. Mulai Bermain")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            rahasia = buat_angka_rahasia(100)
            print(f"[DEBUG] Angka rahasia sementara: {rahasia}")
            print("Kerangka game siap dikembangkan oleh tim!")
        elif pilihan == "0":
            print("Terima kasih sudah bermain.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()