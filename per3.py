#1
def konversi_suhu(value, suhu):
    if suhu == "C":
        # mengonversi dari celcius ke fahrenheit
        return (value * 9/5) + 32
    elif suhu == "F":
        # mengonversi dari fahrenheit ke celcius
        return (value - 32) * 5/9
    else:
        raise ValueError("Suhu tidak valid, Gunakan 'C' untuk celcius / 'F' untuk farenheit:")
print(konversi_suhu(200, "C"))
print(konversi_suhu(46, "F"))