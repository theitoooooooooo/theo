def menu():
    print("\n** MENU PRINCIPAL**")
    print("1) calculadora")
    print("2) conversores")
    print("3) salir")

def menu_calculadora():
    print("n\** CALCULADORA **")
    print("1) Operaciones basicas")
    print("2) Tientificas")
    print("3) Trigonometria")
    print("4) Volver")


def menu_conversor():
    print("1) Kilometros -> Millas")
    print("2) Millas -> Kilometros")
    print("3) Kilos -> Libras")
    print("4) Libras -> Kilos")
    print("5) Volver")

def calc_basica():
    a = float(input("numero 1: "))
    b = float(input("numero 2: "))
    op = input("eliga la operacion(+ - . :) a realizar: ")
    if op == "+": print("Resultado: ", a+b)
    elif op == "-": print("Resultado: ", a-b)
    elif op == ".": print("Resultado: ", a*b)
    elif op == ":": print("Resultado: ", a/b)


while True:
    menu()
    op = input("elegi: ")
    if op == "1": 
      while True:
          menu_calculadora()
          sub = input("elegi: ")
          if sub == "1":
            calc_basica()
    else:
        break
    
