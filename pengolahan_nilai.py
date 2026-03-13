# === LIBRARY ===
from datetime import datetime
import statistics
import random


def tampilkan_menu() -> None:
    print("\n=== Program Pengelolaan Nilai Sederhana ===")
    print("1. Tambah data siswa")
    print("2. Tampilkan semua data")
    print("3. Tampilkan statistik nilai")
    print("4. Pilih siswa acak (quiz cepat)")
    print("5. Keluar")


def main() -> None:
    # === STRUKTUR DATA ===
    data_siswa = []

    # === STRUKTUR KONTROL ===
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            nama = input("Nama siswa: ").strip()
            nilai_input = input("Nilai (0-100): ").strip()

            if not nilai_input.isdigit():
                print("Nilai harus berupa angka bulat.")
                continue

            nilai = int(nilai_input)
            if nilai < 0 or nilai > 100:
                print("Nilai harus berada di rentang 0-100.")
                continue

            data_siswa.append(
                {
                    "nama": nama,
                    "nilai": nilai,
                    "waktu_input": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                }
            )
            print("Data siswa berhasil ditambahkan.")

        elif pilihan == "2":
            if not data_siswa:
                print("Belum ada data siswa.")
                continue

            print("\n--- Daftar Siswa ---")
            for i, siswa in enumerate(data_siswa, start=1):
                print(
                    f"{i}. {siswa['nama']} | Nilai: {siswa['nilai']} | Input: {siswa['waktu_input']}"
                )

        elif pilihan == "3":
            if not data_siswa:
                print("Belum ada data untuk dihitung statistik.")
                continue

            nilai_semua = [siswa["nilai"] for siswa in data_siswa]
            rata_rata = statistics.mean(nilai_semua)
            nilai_tertinggi = max(nilai_semua)
            nilai_terendah = min(nilai_semua)

            print("\n--- Statistik Nilai ---")
            print(f"Jumlah siswa   : {len(data_siswa)}")
            print(f"Rata-rata      : {rata_rata:.2f}")
            print(f"Nilai tertinggi: {nilai_tertinggi}")
            print(f"Nilai terendah : {nilai_terendah}")

        elif pilihan == "4":
            if not data_siswa:
                print("Belum ada data siswa untuk dipilih acak.")
                continue

            siswa_acak = random.choice(data_siswa)
            print(
                f"Siswa terpilih: {siswa_acak['nama']} (nilai: {siswa_acak['nilai']})"
            )

        elif pilihan == "5":
            print("Terima kasih, program selesai.")
            break

        else:
            print("Pilihan tidak valid. Silakan pilih 1-5.")


if __name__ == "__main__":
    main()
