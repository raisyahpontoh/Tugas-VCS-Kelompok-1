import random


def buat_angka_rahasia(batas_bawah=1, batas_atas=100):
    """Membangkitkan angka rahasia acak dalam rentang tertentu."""
    return random.randint(batas_bawah, batas_atas)


def tampilkan_menu():
    print("\n=== GAME TEBAK ANGKA KELOMPOK 1 ===")
    print("1. Mulai Bermain")
    print("0. Keluar")

def beri_petunjuk(tebakan, rahasia):
    """Mengembalikan petunjuk berdasarkan tebakan pemain."""
    if tebakan < rahasia :
        return "Terlalu Kecil!"
    elif tebakan > rahasia :
        return "Terlalu Besar!"
    return "Benar!"

def cek_menang (tebakan, rahasia):
    """True Kalau tebakan tepat."""
    return tebakan == rahasia

def cek_kalah(percobaan, maks percobaan):
    """True kalau jatah percobaan sudah habis."""
    return percobaan >= maks_percobaan 

def hitung_skor(percobaan, skor_awal=100, pengurang=10):
    """Semakin sedikit percobaan, semakin tinggi skor."""
    return max (0, skor_awal - (percobaan - 1) * pengurang)
    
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
