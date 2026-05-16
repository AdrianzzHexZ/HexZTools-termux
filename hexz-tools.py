import os
import sys
import time

# Fungsi untuk animasi teks mengetik (biar lebih keren)
def jalan_teks(teks, kecepatan=0.03):
    for huruf in teks:
        sys.stdout.write(huruf)
        sys.stdout.flush()
        time.sleep(kecepatan)
    print()

# Fungsi untuk membersihkan layar
def clear_screen():
    os.system('clear')

# Tampilan ASCII Art Tengkorak (by adrianzz)
def tampilkan_tengkorak():
    tengkorak = """
\033[91m
      .-"-.
     / .-. \     [ DESIGNED BY: ADRIANZZ ]
    | |   | |
    \ \   / /
     '-`"`-'
   _.-'```'-._
 .'  _______  '.
/   /       \   \\
|  |         |  |
|  | (o) (o) |  |   MALICIOUS EXPLOIT DETECTED...
\   \   _   /   /
 '._ '.___' _.'
    `-.....-'
\033[0m
"""
    print(tengkorak)

# Animasi progress hacking palsu
def animasi_progress():
    clear_screen()
    tampilkan_tengkorak()
    jalan_teks("\033[93m[+] INITIALIZING EXPLOIT DATABASE...", 0.05)
    time.sleep(1)
    jalan_teks("[+] BYPASSING FIREWALL & PROTOCOL...", 0.05)
    time.sleep(1)
    jalan_teks("[+] INJECTING PAYLOAD INTO TARGET...", 0.05)
    time.sleep(1)
    
    print("\n\033[92mPROGRESS:")
    # Animasi loading bar
    for i in range(1, 101):
        sys.stdout.write(f"\r\033[92m[{'#' * (i // 5)}{'.' * (20 - (i // 5))}] {i}% LOADING...")
        sys.stdout.flush()
        time.sleep(0.04)
    
    print("\n\n\033[92m[✓] ATTACK SUCCESSFUL! LAUNCHING SYSTEM CONTROL...\033[0m")
    time.sleep(2)

# Main Program
def main():
    clear_screen()
    tampilkan_tengkorak()
    
    print("\033[96m=======================================")
    print("      HACKING TOOLS SIMULATOR          ")
    print("=======================================\033[0m")
    print("[1] Bug WA (WhatsApp Crash)")
    print("[2] Spam OTP Pesan (SMS Flood)")
    print("[3] Spam OTP Call (Voice Flood)")
    print("\033[96m=======================================\033[0m")
    
    pilihan = input("\033[93mMasukkan pilihan Anda (1/2/3): \033[0m")
    
    if pilihan in ['1', '2', '3']:
        nomor = input("\033[93mMasukkan nomor target (contoh: 0812xxx): \033[0m")
        
        # Konfirmasi palsu untuk efek dramatis
        print(f"\n\033[91m[!] Mengunci target: {nomor}")
        jalan_teks("[-] Mempersiapkan serangan... [READY]", 0.05)
        time.sleep(1.5)
        
        # Jalankan animasi hacking
        animasi_progress()
        
        # Menjalankan cmatrix setelah berhasil
        clear_screen()
        os.system('clear')
        print("Gagal injecting device karena HP anda terdeteksi belum di root! Perlu device tambahan seperti Linux/Windows untuk membuka akses root")
        
    else:
        print("\n\033[91m[-] Pilihan tidak valid! Program dihentikan.\033[0m")

if __name__ == "__main__":
    main()