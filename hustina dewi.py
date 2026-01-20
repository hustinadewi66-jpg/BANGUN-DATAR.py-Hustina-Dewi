#Daftar bangun datar yang didukung (minimal 4jenis)


def luasperegi(sisi):
    return sisi * sisi
def kelilingpersegi(sisi):
    return 4 * sisi


# Tambahkan fungsi untukbangun datar lain
def luaspersegipanjang(panjang, lebar):
    return panjang * lebar
def kelilingpersegipanjang(panjang,lebar):
    return 2 * (panjang + lebar)
def luassegitiga(alas, tinggi):
    return (alas * tinggi) / 2
def kelilingsegitigan(s1, s2, s3):
    return s1 + s2 + s3
def luaslingkaran(jari2):
    return 3.14 * jari2 * jari2
def kelilinglingkaran(jari2):
    return 2 * 3.14 * jari2


nama = input("masukan nama anda:")
print(nama, ",selamat datang di program Bangun datar")
print("pillih bangun datar:")
daftar_bangun_datar = ["1. persegi", "2.persegi panjang", "3.segitiga", "4.lingkaran"]
for item in daftar_bangun_datar:
    print (item)
    
    
while True:
    pilihan = int(input("masukan pilihan anda(1-4:)"))
    if pilihan == 1:
        sisi = int(input("masukan sisi persegi: "))
        print("luas persegi adalah:", luasperegi(sisi))  
        print("keliling persegi adalah:" ,kelilingpersegi(sisi)) 
        break # keluar loop setelah hitung selesai

    elif pilihan == 2:
        print("Luas Persegi Panjang")
        panjan = int(input("masukan panjang: "))
        lebar = int(input("masukan lrbar: "))
        print("luas persegi panjang adalah:", luaspersegipanjang(panjan,lebar))
        print("keliling persegi panjang adalah:", kelilingpersegipanjang(panjan,lebar))
        break # keluar loop setelah hitung selesai
    
    elif pilihan == 3:
        print("Anda Memilih Segitiga")
        alasan = int(input("masukan alasan: "))
        tinggi = int(input("masukan tinggi"))
        print("luas segitiga adalah:,luaspersegi(alasan, tinggi)")
        s1 = int(input("masukan sisi 1:"))
        s2 = int(input("masukan sisi 2:"))
        s3 = int(input("masukan sisi 3:"))
        print("keliling segitiga adalah:",kelilingsegitigan (s1, s2, s3))
        break
    elif pilihan == 4:
        print("Anda Memilih Lingkaran")
        jari2 = int(input("masukan jari-jari: "))
        print("luas lingkaran adalah:",luaslingkaran(jari2))
        print("keliling lingkaran adalah:",kelilinglingkaran(jari2))
        break
    else:
        print("pilihan tidak tersedia")
        break
        
        

    
        

    
    

    

        
        

    
    

    


