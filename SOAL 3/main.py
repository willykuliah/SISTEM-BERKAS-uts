MAX = 100
file = [None] * MAX  

def insert():
    rrn = int(input("RRN (0-99): "))
    if file[rrn] is None:
        data = {
            "nim": input("NIM: "),
            "nama": input("Nama: "),
            "prodi": input("Prodi: "),
            "ipk": float(input("IPK: ")),
            "status": input("Status (A/C/L): ")
        }
        file[rrn] = data
        print("Data masuk!")
    else:
        print("Slot sudah terisi!")

def tampil_rrn():
    rrn = int(input("RRN: "))
    print(file[rrn])

def tampil_semua():
    for i, d in enumerate(file):
        if d:
            print(i, d)

def update():
    rrn = int(input("RRN: "))
    if file[rrn]:
        file[rrn]["nama"] = input("Nama baru: ")
        print("Updated!")

def hapus():
    rrn = int(input("RRN: "))
    if file[rrn]:
        file[rrn]["status"] = "D"  

def cari():
    nim = input("Cari NIM: ")
    for d in file:
        if d and d["nim"] == nim:
            print(d)

def menu():
    while True:
        print("\n1.Insert\n2.RRN\n3.Semua\n4.Update\n5.Hapus\n6.Cari\n7.Keluar")
        p = input("Pilih: ")
        if p == "1": insert()
        elif p == "2": tampil_rrn()
        elif p == "3": tampil_semua()
        elif p == "4": update()
        elif p == "5": hapus()
        elif p == "6": cari()
        else: break

menu()