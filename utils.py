def konversi_suhu(nilai, dari, ke):
    # ubah input jadi huruf kecil
    dari = dari.lower()
    ke = ke.lower()

    # validasi satuan
    if dari not in ["c", "f", "k"] or ke not in ["c", "f", "k"]:
        return "Error: Satuan tidak valid! Gunakan hanya C/F/K."

    # validasi nilai suhu untuk Kelvin
    if dari == "k" and nilai < 0:
        return "Error: Suhu dalam Kelvin tidak boleh negatif."

    # jika satuan asal == tujuan
    if dari == ke:
        return nilai

    hasil = None

    # Celsius ke ...
    if dari == "c":
        if ke == "f":
            hasil = (nilai * 9/5) + 32
        elif ke == "k":
            hasil = nilai + 273.15

    # Fahrenheit ke ...
    elif dari == "f":
        if ke == "c":
            hasil = (nilai - 32) * 5/9
        elif ke == "k":
            hasil = (nilai - 32) * 5/9 + 273.15

    # Kelvin ke ...
    elif dari == "k":
        if ke == "c":
            hasil = nilai - 273.15
        elif ke == "f":
            hasil = (nilai - 273.15) * 9/5 + 32

    return hasil
