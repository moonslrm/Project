import platform
jawaban = input("Apakah anda mahasiswa POLIBAN? : ")

if(jawaban == "iya") or (jawaban == "IYA"):
    jawaban1 = input("Apakah anda mahasiswa baru di POLIBAN? : ")
    if(jawaban1 == "tidak") or (jawaban1 == "TIDAK"):
        print("Baik, berarti anda termasuk semester III ke atas")
    
print("Nama Komputer\t: ", platform.node()) 