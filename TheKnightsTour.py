import random
import sys
import time

try:
    import tkinter as tk
    from tkinter import ttk, messagebox, filedialog
except ImportError:
    tk = None

GERAK = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
HURUF = "abcdefghij"

def buat_graf(n):
    graf = {}
    for r in range(n):
        for c in range(n):
            graf[(r, c)] = [(r + dr, c + dc) for dr, dc in GERAK if 0 <= r + dr < n and 0 <= c + dc < n]
    return graf

def notasi(k):
    return HURUF[k[1]] + str(k[0] + 1)

def dari_notasi(teks):
    teks = teks.strip().lower()
    if len(teks) < 2 or teks[0] not in HURUF or not teks[1:].isdigit():
        return None
    return (int(teks[1:]) - 1, HURUF.index(teks[0]))

def bisa_dicari(n, awal, tertutup):
    if not 5 <= n <= 10:
        return False, "ukuran papan harus 5 sampai 10"
    if not (0 <= awal[0] < n and 0 <= awal[1] < n):
        return False, "kotak awal di luar papan"
    if n % 2 == 1:
        if tertutup:
            return False, "papan berukuran ganjil tidak punya closed tour"
        if (awal[0] + awal[1]) % 2 == 1:
            return False, "pada papan ganjil, open tour hanya bisa dimulai dari kotak yang warnanya sama dengan pojok"
    return True, ""

def coba(graf, total, awal, tertutup, jatah):
    jalur = [awal]
    dikunjungi = {awal}
    sisa = [jatah]

    def derajat(k):
        return sum(1 for t in graf[k] if t not in dikunjungi)

    def telusur():
        if len(jalur) == total:
            return (not tertutup) or awal in graf[jalur[-1]]
        if sisa[0] <= 0:
            return False
        sisa[0] -= 1
        kandidat = [k for k in graf[jalur[-1]] if k not in dikunjungi]
        random.shuffle(kandidat)
        kandidat.sort(key=derajat)
        for k in kandidat:
            jalur.append(k)
            dikunjungi.add(k)
            if telusur():
                return True
            jalur.pop()
            dikunjungi.remove(k)
        return False
    return jalur if telusur() else None

def cari_tour(n, awal, tertutup, batas=15.0):
    graf = buat_graf(n)
    mulai = time.time()
    if tertutup:
        pangkal = [k for k, tetangga in graf.items() if len(tetangga) == 8]
        while time.time() - mulai < batas:
            hasil = coba(graf, n * n, random.choice(pangkal), True, 20000)
            if hasil:
                i = hasil.index(awal)
                hasil = hasil[i:] + hasil[:i]
                if random.random() < 0.5:
                    hasil = [hasil[0]] + hasil[:0:-1]
                return hasil
        return None
    while time.time() - mulai < batas:
        hasil = coba(graf, n * n, awal, False, 20000)
        if hasil:
            return hasil
    return None

def periksa(jalur, n, tertutup):
    if len(jalur) != n * n or len(set(jalur)) != n * n:
        return False
    if any(not (0 <= r < n and 0 <= c < n) for r, c in jalur):
        return False
    pasangan = list(zip(jalur, jalur[1:]))
    if tertutup:
        pasangan.append((jalur[-1], jalur[0]))
    for a, b in pasangan:
        if (abs(a[0] - b[0]), abs(a[1] - b[1])) not in ((1, 2), (2, 1)):
            return False
    return True

def matriks_teks(jalur, n):
    nomor = {k: i + 1 for i, k in enumerate(jalur)}
    lebar = len(str(n * n))
    baris = []
    for r in range(n - 1, -1, -1):
        baris.append(" ".join(str(nomor[(r, c)]).rjust(lebar) for c in range(n)))
    return "\n".join(baris)

def rute_teks(jalur, tertutup):
    teks = " -> ".join(notasi(k) for k in jalur)
    if tertutup:
        teks += " -> " + notasi(jalur[0])
    return teks

def mode_terminal(argv):
    n = int(argv[0]) if len(argv) > 0 else 8
    awal = dari_notasi(argv[1]) if len(argv) > 1 else (0, 0)
    tertutup = len(argv) > 2 and argv[2].lower() in ("tertutup", "closed")
    if awal is None:
        print("kotak awal tidak valid, contoh: a1")
        return
    ok, alasan = bisa_dicari(n, awal, tertutup)
    if not ok:
        print("tidak bisa:", alasan)
        return
    t0 = time.time()
    jalur = cari_tour(n, awal, tertutup)
    if jalur is None or not periksa(jalur, n, tertutup):
        print("tour tidak ditemukan")
        return
    print(("Closed" if tertutup else "Open") + " tour", f"{n}x{n}", "mulai dari", notasi(awal), f"({time.time() - t0:.3f} detik)\n")
    print(matriks_teks(jalur, n))
    print()
    print(rute_teks(jalur, tertutup))

TERANG = "#fcd9b0"
GELAP = "#d9904a"

class Aplikasi:
    def __init__(self, root):
        self.root = root
        root.title("Knight's Tour")
        root.resizable(False, False)
        self.n = tk.IntVar(value=8)
        self.mode = tk.StringVar(value="terbuka")
        self.nomor = tk.BooleanVar(value=True)
        self.jeda = tk.IntVar(value=80)
        self.status = tk.StringVar(value="Klik kotak di papan untuk memilih posisi awal kuda.")
        self.awal = (0, 0)
        self.jalur = []
        self.tertutup = False
        self.tampil = 0
        self.job = None
        self.sisi = 640
        self.sel = self.sisi // self.n.get()
        kiri = ttk.Frame(root, padding=8)
        kiri.grid(row=0, column=0)
        kanan = ttk.Frame(root, padding=8)
        kanan.grid(row=0, column=1, sticky="n")
        self.kanvas = tk.Canvas(kiri, width=self.sisi, height=self.sisi, highlightthickness=0)
        self.kanvas.pack()
        self.kanvas.bind("<Button-1>", self.klik)
        ttk.Label(kanan, text="Ukuran papan").grid(row=0, column=0, sticky="w")
        ttk.Spinbox(kanan, from_=5, to=10, width=5, textvariable=self.n, state="readonly", command=self.ganti_ukuran).grid(row=0, column=1, sticky="e")
        ttk.Radiobutton(kanan, text="Open tour (berakhir di mana saja)", variable=self.mode, value="terbuka", command=self.reset).grid(row=1, column=0, columnspan=2, sticky="w", pady=(10, 0))
        ttk.Radiobutton(kanan, text="Closed tour (berakhir di attacking square)", variable=self.mode, value="tertutup", command=self.reset).grid(row=2, column=0, columnspan=2, sticky="w")
        ttk.Label(kanan, text="Kotak awal").grid(row=3, column=0, sticky="w", pady=(10, 0))
        self.isian = ttk.Entry(kanan, width=6)
        self.isian.insert(0, notasi(self.awal))
        self.isian.grid(row=3, column=1, sticky="e", pady=(10, 0))
        self.isian.bind("<Return>", self.dari_isian)
        ttk.Button(kanan, text="Cari tour", command=self.cari).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(12, 2))
        ttk.Button(kanan, text="Putar ulang animasi", command=self.mulai_animasi).grid(row=5, column=0, columnspan=2, sticky="ew", pady=2)
        ttk.Button(kanan, text="Tampilkan semua langkah", command=self.tampil_semua).grid(row=6, column=0, columnspan=2, sticky="ew", pady=2)
        ttk.Button(kanan, text="Acak kotak awal", command=self.acak_awal).grid(row=7, column=0, columnspan=2, sticky="ew", pady=2)
        ttk.Button(kanan, text="Simpan hasil (.txt)", command=self.simpan).grid(row=8, column=0, columnspan=2, sticky="ew", pady=2)
        ttk.Label(kanan, text="Jeda animasi (ms)").grid(row=9, column=0, columnspan=2, sticky="w", pady=(10, 0))
        ttk.Scale(kanan, from_=5, to=500, variable=self.jeda, orient="horizontal", command=lambda v: self.jeda.set(int(float(v)))).grid(row=10, column=0, columnspan=2, sticky="ew")
        ttk.Checkbutton(kanan, text="Tampilkan nomor langkah", variable=self.nomor, command=self.gambar).grid(row=11, column=0, columnspan=2, sticky="w", pady=(6, 0))
        ttk.Label(kanan, textvariable=self.status, wraplength=250, justify="left").grid(row=12, column=0, columnspan=2, sticky="w", pady=(10, 4))
        ttk.Label(kanan, text="Rute").grid(row=13, column=0, sticky="w")
        self.teks = tk.Text(kanan, width=34, height=9, wrap="word", state="disabled")
        self.teks.grid(row=14, column=0, columnspan=2, sticky="ew")
        self.gambar()

    def ganti_ukuran(self):
        self.hentikan()
        n = self.n.get()
        self.sel = self.sisi // n
        self.awal = (0, 0)
        self.isian.delete(0, "end")
        self.isian.insert(0, notasi(self.awal))
        self.reset()

    def hentikan(self):
        if self.job is not None:
            self.root.after_cancel(self.job)
            self.job = None

    def reset(self):
        self.hentikan()
        self.jalur = []
        self.tampil = 0
        self.isi_rute("")
        self.status.set("Klik kotak di papan untuk memilih posisi awal kuda.")
        self.gambar()

    def pilih_awal(self, kotak):
        self.awal = kotak
        self.isian.delete(0, "end")
        self.isian.insert(0, notasi(kotak))
        self.reset()

    def klik(self, e):
        n = self.n.get()
        c = e.x // self.sel
        r = n - 1 - e.y // self.sel
        if 0 <= r < n and 0 <= c < n:
            self.pilih_awal((r, c))

    def dari_isian(self, _=None):
        kotak = dari_notasi(self.isian.get())
        n = self.n.get()
        if kotak is None or not (0 <= kotak[0] < n and 0 <= kotak[1] < n):
            messagebox.showwarning("Kotak awal", "Isi dengan notasi catur yang ada di papan, contoh: a1")
            self.isian.delete(0, "end")
            self.isian.insert(0, notasi(self.awal))
            return False
        self.pilih_awal(kotak)
        return True

    def acak_awal(self):
        n = self.n.get()
        self.pilih_awal((random.randrange(n), random.randrange(n)))

    def isi_rute(self, isi):
        self.teks.config(state="normal")
        self.teks.delete("1.0", "end")
        self.teks.insert("1.0", isi)
        self.teks.config(state="disabled")

    def cari(self):
        if not self.dari_isian():
            return
        self.hentikan()
        n = self.n.get()
        tertutup = self.mode.get() == "tertutup"
        ok, alasan = bisa_dicari(n, self.awal, tertutup)
        if not ok:
            messagebox.showinfo("Tidak bisa dicari", alasan)
            return
        self.status.set("Sedang mencari...")
        self.root.update_idletasks()
        t0 = time.time()
        jalur = cari_tour(n, self.awal, tertutup)
        lama = time.time() - t0
        if jalur is None or not periksa(jalur, n, tertutup):
            self.status.set("Tour tidak ditemukan dalam batas waktu, coba lagi.")
            return
        self.jalur = jalur
        self.tertutup = tertutup
        jenis = "Closed" if tertutup else "Open"
        self.status.set(f"{jenis} tour {n}x{n} dari {notasi(self.awal)} ditemukan ({lama:.3f} detik). " f"Semua {n * n} kotak terkunjungi tepat satu kali.")
        self.isi_rute(rute_teks(jalur, tertutup))
        self.mulai_animasi()

    def mulai_animasi(self):
        if not self.jalur:
            return
        self.hentikan()
        self.tampil = 1
        self.gambar()
        self.job = self.root.after(self.jeda.get(), self.langkah)

    def langkah(self):
        self.job = None
        if self.tampil < len(self.jalur):
            self.tampil += 1
            self.gambar()
            self.job = self.root.after(self.jeda.get(), self.langkah)

    def tampil_semua(self):
        if not self.jalur:
            return
        self.hentikan()
        self.tampil = len(self.jalur)
        self.gambar()

    def pusat(self, k):
        return (k[1] + 0.5) * self.sel, (self.n.get() - k[0] - 0.5) * self.sel

    def gambar(self):
        cv = self.kanvas
        n = self.n.get()
        s = self.sel
        cv.delete("all")
        for r in range(n):
            for c in range(n):
                x, y = c * s, (n - 1 - r) * s
                cv.create_rectangle(x, y, x + s, y + s, fill=GELAP if (r + c) % 2 == 0 else TERANG, outline="")
        if not self.jalur:
            x, y = self.pusat(self.awal)
            cv.create_text(x, y, text="\u265e", font=("Segoe UI Symbol", int(s * 0.6)))
            return
        jalan = self.jalur[:self.tampil]
        for a, b in zip(jalan, jalan[1:]):
            xa, ya = self.pusat(a)
            xb, yb = self.pusat(b)
            cv.create_line(xa, ya, xb, yb, fill="#7a1f1f", width=2)
        if self.tertutup and self.tampil == len(self.jalur):
            xa, ya = self.pusat(self.jalur[-1])
            xb, yb = self.pusat(self.jalur[0])
            cv.create_line(xa, ya, xb, yb, fill="#1f4f9a", width=3, dash=(6, 4))
        r = s * 0.18
        for i, k in enumerate(jalan):
            x, y = self.pusat(k)
            if i == 0:
                cv.create_oval(x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.5, fill="#2e8b3d", outline="")
            elif i == len(jalan) - 1:
                cv.create_oval(x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.5, fill="#c0392b", outline="")
            else:
                cv.create_oval(x - r, y - r, x + r, y + r, fill="#fff4e0", outline="#7a1f1f")
            if self.nomor.get():
                cv.create_text(x, y, text=str(i + 1), font=("Arial", max(7, int(s * 0.17)), "bold"), fill="white" if i in (0, len(jalan) - 1) else "black")

    def simpan(self):
        if not self.jalur:
            messagebox.showinfo("Simpan", "Belum ada tour yang dicari.")
            return
        n = self.n.get()
        nama = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Teks", "*.txt")], initialfile=f"knight_tour_{n}x{n}_{notasi(self.awal)}.txt")
        if not nama:
            return
        jenis = "Closed" if self.tertutup else "Open"
        with open(nama, "w", encoding="utf-8") as f:
            f.write(f"{jenis} tour {n}x{n}, mulai dari {notasi(self.awal)}\n\n")
            f.write("Nomor langkah per kotak (baris atas = baris {}):\n".format(n))
            f.write(matriks_teks(self.jalur, n) + "\n\n")
            f.write("Rute:\n" + rute_teks(self.jalur, self.tertutup) + "\n")
        self.status.set("Hasil disimpan ke " + nama)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        mode_terminal(sys.argv[2:])
        return
    if tk is None:
        print("tkinter tidak tersedia. Pakai mode terminal: python knight_tour.py --cli 8 a1 tertutup")
        return
    root = tk.Tk()
    Aplikasi(root)
    root.mainloop()

if __name__ == "__main__":
    main()