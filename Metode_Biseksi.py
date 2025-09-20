def f(x):
    return x ** 3 - x - 2
# Syntax ini bertujuan untuk membuat mesin hitung bernama f.
# Kalau kamu masukin angka, dia akan ngitung:
# angka³ – angka – 2.
# Misalnya:
#
# f(1) = 1³ – 1 – 2 = -2
#
# f(2) = 2³ – 2 – 2 = 4


def bisection(a, b, tol=1e-6, max_iter=100):
    #Syntax ini  bertujuan untuk membuat mesin lain bernama bisection.
    #Dia dapat diberi dua angka dalam parameternya (input yang dikasih ke fungsi), misalnya 1 dan 2.
    #Tugasnya: "Buat fungsi bernama bisection yang punya input: a, b, tol, dan max_iter.
    #Kalau tol dan max_iter tidak diisi waktu dipanggil, otomatis python nilainya 0.000001 untuk toleransi dan 100 untuk iterasi.".
    #Fungsi tol itu "seberapa rapat kita mau cari atau sekecil mana yang kita inginkan", misalnya kita bilang "cukup sampai sekecil ini aja".
    #Fungsi max_iter itu "berapa kali maksimal yang kita coba-coba".

    if f(a) * f(b) >= 0:
        print("Syarat f(a)*f(b)<0 tidak terpenuhi")
        return None
    #Kalau di ujung kiri itu ada (f(a)) dan ujung kanan ada (f(b)) sama-sama plus atau sama-sama minus, artinya di dalamnya belum tentu ada akar.
    #Jadi hasil dari syntax ini langsung bilang: “Eh salah, coba interval lain!”

    for i in range(max_iter):
        c = (a + b) / 2
        fc = f(c)
        print(f"Iterasi {i + 1}: a={a}, b={b}, c={c}, f(c)={fc}")
        #Mesin bertujuan untuk mengambil nilai tengah-tengah antara a dan b (disebut c).
        #Lalu hitung f(c).
        #Dan hasilnya dicetak agar kita bisa lihat langkah-langkahnya.

        if fc == 0 or abs(b - a) < tol:
            return c
        #Kalau f(c) atau nilai absolut (angka tanpa tanda minus) sudah pas nol (atau hampir nol banget), syntax akan berhenti: "itu akarnya!"
        #Kalau jarak a dan b udah super kecil juga boleh berhenti.

        if f(a) * fc < 0:
            b = c
        else:
            a = c
        #Kalau kondisi benar tanda akan berubah ke kiri dimana interval akan dipersempit (antara a dan c), berarti akar ada di situ → geser b jadi c.
        #Kalau kondisi salah, akar ada di kanan (antara c dan b) → geser a jadi c.

    return (a + b) / 2
    #Kalau udah habis percobaan tapi belum pas, kasih saja titik tengah terakhir sebagai jawaban.

akar = bisection(1, 2)
print("\nAkar persamaan adalah:", akar)
#Syntax ini menyuruh mesin bisection cari akar antara angka 1 sampai 2.
#Hasilnya dimasukin ke kotak bernama akar.
#Terus dicetak ke layar:
#“Akar persamaan adalah: …”
