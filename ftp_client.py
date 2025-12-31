from ftplib import FTP, all_errors

try:
    # 1. Koneksi ke server FTP
    print("Menghubungkan ke server FTP...")
    ftp = FTP("ftp.dlptest.com")
    ftp.login(user="dlpuser", passwd="rNrKYTX9g7z3RgJRmxWuGHbeu")
    print("Login berhasil")

    # 2. Menampilkan direktori saat ini
    print("Direktori saat ini:", ftp.pwd())

    # 3. Menampilkan daftar file di server
    print("Daftar file di server:")
    daftar_file = ftp.nlst()
    for file in daftar_file:
        print("-", file)

    # 4. Download file dari server
    nama_file_remote = "README"
    nama_file_lokal = "README_downloaded.txt"

    with open(nama_file_lokal, "wb") as file_lokal:
        ftp.retrbinary(f"RETR {nama_file_remote}", file_lokal.write)

    print(f"File '{nama_file_remote}' berhasil diunduh")

except all_errors as e:
    print("Terjadi kesalahan FTP:", e)

finally:
    # 5. Menutup koneksi
    try:
        ftp.quit()
        print("Koneksi FTP ditutup")
    except:
        pass
