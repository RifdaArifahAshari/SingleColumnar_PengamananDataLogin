import math

def encrypt(message, key):
    # 1. Bersihkan input dasar
    # Kita hanya strip kunci, pesan biarkan apa adanya dulu
    key = key.strip()
    
    key_len = len(key)
    if key_len == 0: return message
    
    # 2. PADDING OTOMATIS (Ini kuncinya!)
    # Tambahkan spasi di ujung pesan sampai panjangnya habis dibagi panjang kunci
    while len(message) % key_len != 0:
        message += " "
        
    msg_len = len(message)
    
    # 3. Urutkan Kunci
    key_indices = sorted(range(key_len), key=lambda k: key[k])
    
    # 4. Hitung Grid (Sekarang pasti bulat, tidak ada koma)
    row_count = msg_len // key_len
    
    # 5. Buat Matrix
    matrix = [['' for _ in range(key_len)] for _ in range(row_count)]
    k = 0
    for r in range(row_count):
        for c in range(key_len):
            if k < msg_len:
                matrix[r][c] = message[k]
                k += 1
    
    # 6. Baca Matrix (Ciphertext)
    ciphertext = ""
    for idx in key_indices:
        for r in range(row_count):
            ciphertext += matrix[r][idx]
            
    return ciphertext

def decrypt(ciphertext, key):
    # 1. Bersihkan Kunci
    key = key.strip()
    # JANGAN STRIP CIPHERTEXT! Spasi di sini adalah padding yang krusial.
    
    key_len = len(key)
    msg_len = len(ciphertext)
    
    if key_len == 0: return ciphertext
    
    # 2. Hitung Grid
    # Karena sudah dipadding saat enkripsi, pembagian ini PASTI bulat
    row_count = msg_len // key_len
    
    # 3. Urutkan Kunci
    key_indices = sorted(range(key_len), key=lambda k: key[k])
    
    # 4. Siapkan Matrix Kosong
    matrix = [['' for _ in range(key_len)] for _ in range(row_count)]
    
    # 5. Isi Matrix (Kolom demi Kolom)
    # Logika ini jauh lebih sederhana karena semua kolom PANJANGNYA SAMA
    current_idx = 0
    for k in key_indices:
        for r in range(row_count):
            if current_idx < msg_len:
                matrix[r][k] = ciphertext[current_idx]
                current_idx += 1
                
    # 6. Baca Hasil (Baris demi Baris)
    plaintext = ""
    for r in range(row_count):
        for c in range(key_len):
            plaintext += matrix[r][c]
            
    # 7. Hapus Padding (Spasi tambahan) di ujung kanan
    return plaintext.rstrip()