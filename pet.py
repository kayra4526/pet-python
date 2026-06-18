import tkinter as tk
import random

root = tk.Tk()
root.title("Masaüstü Kedisi")

# 1. BÜYÜ: Pencerenin kenarlıklarını tamamen kaldırır
root.overrideredirect(True)

# 2. BÜYÜ: Her zaman üstte kalmasını sağlar
root.attributes("-topmost", True)

# 3. MAC İÇİN BÜYÜ: Arka planı Mac sistemine özel şeffaf yapıyoruz
root.attributes("-transparent", True)
root.config(bg='systemTransparent')

# Pet olarak bir kedi emojisi yerleştiriyoruz (Onun da arkası şeffaf)
pet = tk.Label(root, text="🐱", font=("Arial", 38), bg='systemTransparent')
pet.pack()

# Ekran boyutlarını otomatik alalım
ekran_genislik = root.winfo_screenwidth()
ekran_yukseklik = root.winfo_screenheight()

# Başlangıç koordinatları (Ekranın alt kısmı)
x = 500
y = ekran_yukseklik - 110 

def kedi_yurusun():
    global x
    # Kedi sağa sola rastgele adımlar atsın
    adim = random.choice([-10, 0, 5, 15])
    x += adim
    
    # Ekranın sağından çıkarsa solundan girsin
    if x > ekran_genislik:
        x = -50
    elif x < -50:
        x = ekran_genislik

    # Pencere konumunu güncelle
    root.geometry(f"+{x}+{y}")
    
    # Her 200 milisaniyede bir bu fonksiyonu tekrar çalıştır
    root.after(200, kedi_yurusun)

# Döngüyü başlat
kedi_yurusun()
root.mainloop()