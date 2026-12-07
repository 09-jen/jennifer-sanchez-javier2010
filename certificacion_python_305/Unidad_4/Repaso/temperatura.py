def celsius_a_fahrenheit(grados):
    return grados * 9 / 5 + 32
def fahrenheit_a_celsius(grados):
    return (grados - 32) * 5 / 9
if __name__ == "__main__":
    print(celsius_a_fahrenheit(0))
    print(fahrenheit_a_celsius(32))
