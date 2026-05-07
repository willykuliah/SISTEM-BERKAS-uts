import csv

file_name = "SOAL 1/mahasiswa.txt"
data_mahasiswa = []

# Baca file
def load_data():
    with open(file_name, mode="r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            data_mahasiswa.append([
                row[0],
                row[1],
                row[2],
                float(row[3]),
                int(row[4])
            ])

# Tampilkan tabel
def tampilkan():
    print("\n=== DATA MAHASISWA ===")
    print(f"{'NIM':<10}{'Nama':<10}{'Prodi':<10}{'IPK':<10}{'Angkatan':<10}")
    for m in data_mahasiswa:
        print(f"{m[0]:<10}{m[1]:<10}{m[2]:<10}{m[3]:<10}{m[4]:<10}")

def tambah():
    nim = input("NIM: ")
    nama = input("Nama: ")
    prodi = input("Prodi: ")

    try:
        ipk = float(input("IPK: "))
        angkatan = int(input("Angkatan: "))
    except:
        print("Input salah!")
        return

    with open(file_name, "rb+") as f:
        f.seek(0, 2) 
        if f.tell() > 0:
            f.seek(-1, 2)
            if f.read(1) != b"\n":
                f.write(b"\n")

    with open(file_name, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([nim, nama, prodi, ipk, angkatan])

    print("Data berhasil ditambahkan!")
# Selective Retrieval
def ipk_tinggi():
    print("\n=== Mahasiswa IPK > 3.5 ===")
    for m in data_mahasiswa:
        if m[3] > 3.5:
            print(f"{m[0]} | {m[1]} | {m[3]}")

# MAIN
load_data()
tampilkan()

tambah()

# reload biar data baru kebaca
data_mahasiswa.clear()
load_data()

tampilkan()
ipk_tinggi()