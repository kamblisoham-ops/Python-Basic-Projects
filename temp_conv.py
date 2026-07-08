celsi = float(input("Enter Temperature In Celsius :"))
def cel_fah(celsi):
    return (celsi * 1.8) +32
def fah_kel(fah):
    return (fah-32)*5/9 +273.15

convert1 = cel_fah(celsi)
print(f"Celsius To Fahrenheit Is :{convert1}")
convert2= fah_kel(convert1)
print(f"Fahrenheit To Kelvin Is : {convert2}")