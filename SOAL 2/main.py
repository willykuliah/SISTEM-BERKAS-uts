mahasiswa = []

index_prodi = {}
index_angkatan = {}
index_divisi = {}

def tambah_index(m):
    index_prodi.setdefault(m["prodi"], []).append(m)
    index_angkatan.setdefault(m["angkatan"], []).append(m)
    index_divisi.setdefault(m["divisi"], []).append(m)

def tambah():
    m = {
        "nim": input("NIM: "),
        "nama": input("Nama: "),
        "prodi": input("Prodi: "),
        "angkatan": input("Angkatan: "),
        "divisi": input("Divisi: ")
    }
    mahasiswa.append(m)
    tambah_index(m)
    print("Data ditambahkan!")

def tampil_index():
    print("\nProdi:", index_prodi)
    print("Angkatan:", index_angkatan)
    print("Divisi:", index_divisi)

def cari():
    key = input("Cari berdasarkan (prodi/angkatan/divisi): ")
    val = input("Nilai: ")

    if key == "prodi":
        hasil = index_prodi.get(val, [])
    elif key == "angkatan":
        hasil = index_angkatan.get(val, [])
    else:
        hasil = index_divisi.get(val, [])

    for m in hasil:
        print(m)

def menu():
    while True:
        print("\n1.Tambah\n2.Tampil Index\n3.Cari\n4.Keluar")
        p = input("Pilih: ")
        if p == "1": tambah()
        elif p == "2": tampil_index()
        elif p == "3": cari()
        else: break

menu()