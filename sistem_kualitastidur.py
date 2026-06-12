import tkinter as tk
from tkinter import messagebox

# ==========================
# FUNGSI DIAGNOSA
# ==========================
def diagnosa():

    g01 = var1.get()
    g02 = var2.get()
    g03 = var3.get()
    g04 = var4.get()
    g05 = var5.get()

    # RULE 3
    if g01 and g02 and g03 and g04 and g05:
        hasil = "Gangguan Tidur"
        persen = "100%"
        warna = "#FDEDEC"

        saran = """
• Konsultasikan ke dokter apabila keluhan berlangsung lama.
• Hindari konsumsi kopi atau minuman berkafein pada malam hari.
• Kurangi penggunaan gadget sebelum tidur.
• Tidur dan bangun pada jam yang sama setiap hari.
• Ciptakan lingkungan tidur yang nyaman dan tenang.
"""

    # RULE 1
    elif g01 and g02:
        hasil = "Gangguan Tidur"
        persen = "80%"
        warna = "#FADBD8"

        saran = """
• Hindari tidur terlalu siang.
• Lakukan relaksasi sebelum tidur.
• Batasi konsumsi kopi atau teh pada malam hari.
• Terapkan jadwal tidur yang teratur.
"""

    # RULE 2
    elif g03 and g04:
        hasil = "Kualitas Tidur Kurang Baik"
        persen = "60%"
        warna = "#FCF3CF"

        saran = """
• Perbanyak aktivitas fisik ringan.
• Hindari begadang.
• Pastikan tidur 7–9 jam setiap malam.
• Kurangi penggunaan gadget sebelum tidur.
"""

    # RULE 4
    else:
        hasil = "Kualitas Tidur Baik"
        persen = "90%"
        warna = "#D5F5E3"

        saran = """
• Pertahankan pola tidur yang baik.
• Tetap tidur 7–9 jam setiap malam.
• Konsumsi makanan sehat.
• Lakukan olahraga secara rutin.
"""

    hasil_label.config(
        bg=warna,
        text=f"""
📊 HASIL DIAGNOSA

📝 Status :
{hasil}

🎯 Tingkat Keyakinan :
{persen}

💡 Saran :
{saran}
"""
    )

    messagebox.showinfo(
        "Diagnosa Selesai",
        f"Hasil Diagnosa : {hasil}"
    ) 


# ==========================
# FUNGSI RESET
# ==========================
def reset_data():

    var1.set(False)
    var2.set(False)
    var3.set(False)
    var4.set(False)
    var5.set(False)

    hasil_label.config(
        bg="white",
        text="📊 HASIL DIAGNOSA AKAN MUNCUL DI SINI"
    )


# ==========================
# WINDOW
# ==========================
root = tk.Tk()
root.title("Sistem Pakar Diagnosa Kualitas Tidur")
root.geometry("700x650")
root.configure(bg="#F5F7FA")
root.resizable(False, False)

# ==========================
# JUDUL
# ==========================
judul = tk.Label(
    root,
    text="🛌 SISTEM PAKAR DIAGNOSA KUALITAS TIDUR",
    font=("Segoe UI", 16, "bold"),
    bg="#F5F7FA",
    fg="#2C3E50"
)
judul.pack(pady=20)

# ==========================
# FRAME GEJALA
# ==========================
frame_gejala = tk.LabelFrame(
    root,
    text="📋 Pilih Gejala yang Dialami",
    font=("Segoe UI", 11, "bold"),
    padx=20,
    pady=15,
    bg="white"
)
frame_gejala.pack(pady=10)

# ==========================
# VARIABEL
# ==========================
var1 = tk.BooleanVar()
var2 = tk.BooleanVar()
var3 = tk.BooleanVar()
var4 = tk.BooleanVar()
var5 = tk.BooleanVar()

# ==========================
# CHECKBOX GEJALA
# ==========================
tk.Checkbutton(
    frame_gejala,
    text="Sulit Tidur",
    variable=var1,
    bg="white",
    font=("Segoe UI", 10)
).pack(anchor="w")

tk.Checkbutton(
    frame_gejala,
    text="Sering Terbangun Malam",
    variable=var2,
    bg="white",
    font=("Segoe UI", 10)
).pack(anchor="w")

tk.Checkbutton(
    frame_gejala,
    text="Bangun Tidak Segar",
    variable=var3,
    bg="white",
    font=("Segoe UI", 10)
).pack(anchor="w")

tk.Checkbutton(
    frame_gejala,
    text="Mengantuk di Siang Hari",
    variable=var4,
    bg="white",
    font=("Segoe UI", 10)
).pack(anchor="w")

tk.Checkbutton(
    frame_gejala,
    text="Tidur Kurang dari 6 Jam",
    variable=var5,
    bg="white",
    font=("Segoe UI", 10)
).pack(anchor="w")

# ==========================
# FRAME TOMBOL
# ==========================
frame_tombol = tk.Frame(
    root,
    bg="#F5F7FA"
)
frame_tombol.pack(pady=20)

# Tombol Diagnosa
btn_diagnosa = tk.Button(
    frame_tombol,
    text="🔍 Diagnosa",
    command=diagnosa,
    bg="#3498DB",
    fg="white",
    width=15,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    cursor="hand2"
)
btn_diagnosa.grid(row=0, column=0, padx=10)

# Tombol Reset
btn_reset = tk.Button(
    frame_tombol,
    text="🔄 Reset",
    command=reset_data,
    bg="#E74C3C",
    fg="white",
    width=15,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    cursor="hand2"
)
btn_reset.grid(row=0, column=1, padx=10)

# ==========================
# HASIL DIAGNOSA
# ==========================
hasil_label = tk.Label(
    root,
    text="📊 HASIL DIAGNOSA AKAN MUNCUL DI SINI",
    font=("Segoe UI", 11, "bold"),
    bg="white",
    fg="#2C3E50",
    width=55,
    height=15,
    relief="ridge",
    bd=3,
    justify="left"
)
hasil_label.pack(pady=20)

# ==========================
# FOOTER
# ==========================
footer = tk.Label(
    root,
    text="© Sistem Pakar Diagnosa Kualitas Tidur | Metode Forward Chaining",
    bg="#F5F7FA",
    fg="gray",
    font=("Segoe UI", 9)
)
footer.pack(side="bottom", pady=10)

# ==========================
# MAINLOOP
# ==========================
root.mainloop()