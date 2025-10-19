import tkinter as tk
from tkinter import messagebox
import random

# Ödüller
oduller = ["100 TL", "200 TL", "300 TL", "500 TL", "1000 TL", "Boş", "Çifte Hakkınız Var"]

# Ana pencere
pencere = tk.Tk()
pencere.title("Çarkıfelek Oyunu")
pencere.geometry("400x300")

# Çarkın durumu
def cark_cevir():
    secilen = random.choice(oduller)
    messagebox.showinfo("Tebrikler!", f"Çark durdu: {secilen}")

# Başlık
baslik = tk.Label(pencere, text="Çarkıfelek", font=("Helvetica", 24))
baslik.pack(pady=20)

# Çevir butonu
cevir_buton = tk.Button(pencere, text="Çevir", font=("Helvetica", 16), command=cark_cevir)
cevir_buton.pack(pady=50)

pencere.mainloop()
