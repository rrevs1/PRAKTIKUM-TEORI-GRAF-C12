import re
import sys

CONTOH = [4, 1, 13, 7, 0, 2, 8, 11, 3]  # deret pada slide 3
BATAS_CETAK_TREE = 60  # tree tidak dicetak jika node melebihi batas ini


class Node:
    def __init__(self, nilai, indeks):
        self.nilai = nilai      # nilai angka pada node
        self.indeks = indeks    # posisi asli di deret (-1 untuk root)
        self.anak = []


def bangun_tree(deret, strict=True):
    """Bangun tree sesuai aturan slide 3."""
    root = Node(None, -1)

    def isi_anak(node):
        mulai = node.indeks + 1
        for j in range(mulai, len(deret)):
            if node.nilai is None:
                boleh = True
            elif strict:
                boleh = deret[j] > node.nilai
            else:
                boleh = deret[j] >= node.nilai
            if boleh:
                anak = Node(deret[j], j)
                node.anak.append(anak)
                isi_anak(anak)

    isi_anak(root)
    return root


def hitung_node(node):
    return 1 + sum(hitung_node(a) for a in node.anak)


def tinggi(node):
    """Panjang path terpanjang dari node ini ke bawah (tidak menghitung root)."""
    if not node.anak:
        return 0 if node.nilai is None else 1
    t = max(tinggi(a) for a in node.anak)
    return t if node.nilai is None else t + 1


def semua_path_terpanjang(root):
    """Kumpulkan semua path root->daun yang panjangnya = tinggi tree."""
    target = tinggi(root)
    hasil = []

    def dfs(node, jalur):
        if node.nilai is not None:
            jalur.append(node.nilai)
        if len(jalur) == target:
            hasil.append(list(jalur))
        else:
            for a in node.anak:
                dfs(a, jalur)
        if node.nilai is not None:
            jalur.pop()

    dfs(root, [])
    return target, hasil


def cetak_tree(node, awalan="", terakhir=True, adalah_root=True):
    if adalah_root:
        print("(root)")
    else:
        cabang = "└── " if terakhir else "├── "
        print(awalan + cabang + str(node.nilai))
    if adalah_root:
        anak_awalan = ""
    else:
        anak_awalan = awalan + ("    " if terakhir else "│   ")
    for i, a in enumerate(node.anak):
        cetak_tree(a, anak_awalan, i == len(node.anak) - 1, False)


def baca_deret(teks):
    token = re.split(r"[\s,;]+", teks.strip())
    token = [t for t in token if t]
    if not token:
        raise ValueError("Deret kosong.")
    try:
        return [int(t) for t in token]
    except ValueError:
        return [float(t) for t in token]  # kalau ada desimal; error jika bukan angka


def proses(deret, strict):
    print("\nDeret input :", ", ".join(map(str, deret)))
    print("Mode        :", "strict (<)" if strict else "non-strict (<=)")

    root = bangun_tree(deret, strict)
    jumlah_node = hitung_node(root) - 1  # tanpa root

    if jumlah_node <= BATAS_CETAK_TREE:
        print("\n=== STRUKTUR TREE ===")
        cetak_tree(root)
    else:
        print(f"\n(Tree punya {jumlah_node} node, terlalu besar untuk dicetak.)")

    panjang, daftar = semua_path_terpanjang(root)

    print("\n=== HASIL ===")
    print(f"Panjang LMIS          : {panjang}")
    print(f"Jumlah LMIS yang ada  : {len(daftar)}")
    for i, p in enumerate(daftar, 1):
        print(f"  {i}. " + " -> ".join(map(str, p)))
    print(f"Jumlah node pada tree : {jumlah_node}")


def tanya_mode():
    while True:
        j = input("Mode increasing: [1] strict (<)  [2] non-strict (<=) : ").strip()
        if j in ("1", ""):
            return True
        if j == "2":
            return False
        print("Pilih 1 atau 2.")


def main():
    print("=" * 56)
    print(" LARGEST MONOTONICALLY INCREASING SUBSEQUENCE (TREE)")
    print("=" * 56)

    while True:
        print("\nMenu:")
        print(" 1. Gunakan contoh slide (4, 1, 13, 7, 0, 2, 8, 11, 3)")
        print(" 2. Masukkan deret sendiri")
        print(" 0. Keluar")
        pilih = input("Pilihan: ").strip()

        if pilih == "0":
            print("Selesai.")
            break
        elif pilih == "1":
            proses(CONTOH, tanya_mode())
        elif pilih == "2":
            teks = input("Masukkan deret (pisah spasi/koma): ")
            try:
                deret = baca_deret(teks)
            except ValueError:
                print("Input tidak valid, masukkan angka saja.")
                continue
            if len(deret) > 25:
                print("Deret terlalu panjang untuk metode tree (maks 25).")
                continue
            proses(deret, tanya_mode())
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSelesai.")
        sys.exit(0)