import platform
jawaban = input("Apakah anda mahasiswa pada Jurusan Teknik Elektro? : ")

if(jawaban == "iya") or (jawaban == "IYA"):
    print("Sebagai informasi gedung Jurusan Teknik Elektro yaitu Gedung D")
else:
    print("Baik, terima kasih atas responsinya")

print("Nama Komputer\t: ", platform.node())