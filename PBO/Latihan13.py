import platform

nilai1 = float(input("Masukkan nilai pecahan-1: "))
nilai2 = float(input("Masukkan nilai pecahan-2: "))
operator = str(input("Tentukan Operator: (+,-,x,/) "))

match operator:
    case "+":
        print("Anda Memiliih Penjumlahan")
        total = nilai1 + nilai2
        print("Total = ", f"{total:.2f}")
    case "x":
        print("Anda Memiliih Perkalian")
        total = nilai1 +     nilai2
        print("Total = ", f"{total:.2f}")
    case "/":
        print("Anda Memiliih Pembagian")
        total = nilai1 / nilai2
        print("Total = ", f"{total:.2f}")
    case "-":
        print("Anda Memiliih Pengurangan")
        total = nilai1 - nilai2
        print("Total = ", f"{total:.2f}")
    case _:
        print("Tidak ada pilihan lainnya")
    
print("Nama Komputer\t: ", platform.node())