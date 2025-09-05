import math    

class figurageometrica:
    def __init__(self):
        pass
    def descripcion(self):
        return "soy una figura geometrica"
    def area(self):
        return 0
    def perimetro(self):
        return 0
    def dibujo(self):
        return ""

class cuadrilatero (figurageometrica):
    def __init__(self, base, altura):
        self.base=base
        self.altura=altura
    def descripcion(self):
        return "cuadrilatero"
    def area (self):
        return self.base * self.altura
    def perimetro(self):
        return 2*(self.base+self.altura)
    def dibujo(self):
        return "\n".join(["*"*int(self.base) for _ in range(int(self.altura))])

class triangulo (figurageometrica):
    def __init__(self, base, altura):
        self.base=base
        self.altura=altura
    def descripcion(self):
        return "triangulo"
    def area (self):
        return (self.base * self.altura)/2
    def perimetro(self):
        return 3*self.base
    def dibujo(self):
        dibujo = ""
        for i in range(1, int(self.altura)+1):
            dibujo += " "*(int(self.altura)-i) + "*"*(2*i-1) + "\n"
        return dibujo

class circulo (figurageometrica):
    def __init__(self, radio):
        self.radio=radio
    def descripcion(self):
        return "circulo"
    def area (self):
        return math.pi *(self.radio **2)
    def perimetro(self):
        return 2*math.pi*self.radio
    def dibujo(self):
        r = int(self.radio)
        dibujo = ""
        for y in range(-r, r+1):
            fila = ""
            for x in range(-r, r+1):
                if x**2 + y**2 <= r**2:
                    fila += "*"
                else:
                    fila += " "
            dibujo += fila + "\n"
        return dibujo

def main():
    while True:
        print("\nSelecciona una figura geometrica")
        print("1. Cuadrilatero")
        print("2. Triangulo")
        print("3. Circulo")
        print("4. Salir")

        try:
            opcion=int(input("Ingresa un valor del 1 al 4: \n"))
        except ValueError:
            print("Ingresa un valor correcto")
            continue

        if opcion == 1:
            try:
                base=float(input("Ingrese el valor de la base: "))
                altura = float (input("Ingrese el valor de la altura: "))
                Figura = cuadrilatero(base, altura)
            except ValueError:
                print ("Ingrese valores correctos para el cuadrilatero")
                continue

        elif opcion == 2:
            try:
                base=float(input("Ingrese el valor de la base: "))
                altura = float (input("Ingrese el valor de la altura: "))
                Figura = triangulo(base, altura)
            except ValueError:
                print("Error: ingrese valores correctos para el triangulo")
                continue

        elif opcion ==3:
            try:
                radio=float(input("Ingrese el valor del radio: "))
                Figura = circulo(radio)
            except ValueError:
                print("Error: ingrese valores validos para circulo")
                continue

        elif opcion ==4:
            print("Saliendo del programa...")
            break

        else:
            print("Opcion invalida")
            continue

        print(f"\nFigura: {Figura.descripcion()}")
        print(f"Área: {Figura.area():.2f}")
        print(f"Perímetro: {Figura.perimetro():.2f}")
        print("Dibujo:\n")
        print(Figura.dibujo())

if __name__ =="__main__":
    main()
