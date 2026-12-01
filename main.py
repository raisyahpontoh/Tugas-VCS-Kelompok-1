import random


def buat_angka_rahasia(batas_bawah=1, batas_atas=100):
    """Membangkitkan angka rahasia acak dalam rentang tertentu."""
    return random.randint(batas_bawah, batas_atas)


def tampilkan_menu():
    print("\n=== GAME TEBAK ANGKA KELOMPOK 1 ===")
    print("1. Mulai Bermain")
    print("0. Keluar")
    
    
LEVEL = {
    "1": ("Mudah", 10, 7),
    "2": ("Sedang", 50, 6),
    "3": ("Sulit", 100, 5),
}

def pilih_level():
    print("\n=== PILIH LEVEL ===")
    for kode, (nama, batas, percobaan) in LEVEL.items():
        print(f"{kode}. {nama} (angka 1-{batas}, {percobaan} kali tebak)")
    while True:
        pilihan = input("Pilih level (1/2/3): ").strip()
        if pilihan in LEVEL:
            nama, batas, percobaan = LEVEL[pilihan]
            print(f"Level {nama} dipilih. Semangat!")
            return batas, percobaan
        print("Pilihan tidak valid, coba lagi.")

def tanya_main_lagi():
    print("\nRonde selesai! Mau apa selanjutnya?")
    print("1. Main lagi")
    print("2. Kembali ke menu")
    print("0. Keluar")
    while True:
        pilihan = input("Pilihanmu (1/2/0): ").strip()
        if pilihan == "1":
            return "lagi"
        if pilihan == "2":
            return "menu"
        if pilihan == "0":
            return "keluar"
        print("Pilihan tidak valid, coba lagi.")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            batas, maks_percobaan = pilih_level()
            while True:
                rahasia = buat_angka_rahasia(1, batas)
                print(f"[DEBUG] Angka rahasia sementara: {rahasia}")
                print("Menunggu integrasi fitur tebakan dan petunjuk.")
                aksi = tanya_main_lagi()
                if aksi == "lagi":
                    continue
                break
            if aksi == "keluar":
                print("Terima kasih sudah bermain!")
                break
        elif pilihan == "0":
            print("Terima kasih sudah bermain.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()
