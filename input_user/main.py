from geometri import Kubus, Bola, info

def main():
  while True:
    print("\n=== MENU BANGUN RUANG ===")
    print("1. Hitung Kubus")
    print("2. Hitung Bola")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ")

    match pilihan:
      case "1":
        print("\n=== INPUT DATA KUBUS ===")

        sisi = float(input("Masukkan panjang sisi: "))
        warna = input("Masukkan warna kubus: ")

        kubus = Kubus(sisi, warna)

        print("\n=== HASIL ===")
        info(kubus)

      case "2":
        print("\n=== INPUT DATA BOLA ===")

        r = float(input("Masukkan jari-jari bola: "))
        warna = input("Masukkan warna bola: ")

        bola = Bola(r, warna)

        print("\n=== HASIL ===")
        info(bola)

      case "3":
        print("Program selesai.")
        break

      case _:
        print("Pilihan tidak valid!")

if __name__ == "__main__":
  main()