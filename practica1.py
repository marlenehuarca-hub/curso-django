from utilidades import precio_con_iva, buscar # se importan las funciones desde el archivo utildades.py
titulo = "Cien años de soledad" # string
autor = "Gabriel García Márquez" # string
anio = 1967 # integer
precio = 21.90 # float
disponible = True # boolean
print(titulo, autor, anio, precio, disponible)

print(f"{titulo}, de {autor} ({anio})")

anio_texto = str(anio)
print("El año en texto es:", anio_texto)

# TAREA 1

if anio < 1900: # bucle condicional para clasificar el libro según su año de publicación
    print("Es un clásico")
elif anio < 2000:# bucle condicional para clasificar el libro según su año de publicación
    print("Es del siglo XX")
else: # bucle condicional para clasificar el libro según su año de publicación
    print("Es contemporáneo")
if disponible: # bucle condicional para comprobar si el libro está disponible
    print("Está disponible")
else: # bucle condicional para comprobar si el libro está disponible
    print("Está agotado")

precio_final = round(precio * 1.04, 2) # bucle condicional para calcular el precio final con IVA
print("Con el 4 % de IVA:", precio_final)

titulos = ["Don Quijote de la Mancha", "La Tribuna", "Rayuela"]
for t in titulos:# bucle for para recorrer la lista de títulos
    print("En el catálogo:", t)

contador = 0# bucle while para contar los ejemplares reservados
while contador < 3:# bucle while para contar los ejemplares reservados
    print("Ejemplar reservado número", contador + 1)
    contador += 1 # se incrementa el contador en 1
for i in range(3): # for loop para recorrer los estantes de la biblioteca
    print("Estante número:", i)

    # TAREA 2
    # Listas
pendientes = ["Don Quijote de la Mancha", "La Tribuna"]
pendientes.append("Rayuela")# se agrega un nuevo libro a la lista de pendientes
pendientes.remove("La Tribuna")# se elimina un libro de la lista de pendientes
for p in pendientes:# bucle for para recorrer la lista de pendientes
    print("Pendiente de leer:", p)
# Tuplas
sede = (40.4168, -3.7038)# coordenadas de la biblioteca
print("Coordenadas de la biblioteca:", sede)

# Diccionarios
favorito = {"titulo": "Nada", "autor": "Carmen Laforet", "anio": 1945}
print(favorito["titulo"])
favorito["anio"] = 1946# se actualiza el año de publicación del libro favorito
print(favorito)

# Sets
autores = [
"Cervantes", "Pardo Bazán", "Cervantes",
"Cortázar", "Laforet", "Pardo Bazán", "Laforet",
]
sin_repetir = set(autores)
print("Autores sin repetir:", sorted(sin_repetir))# se ordena la lista de autores sin repetir y se imprime

# tAREA 3
# Ejercicio integrador: una lista de diccionarios

catalogo = [
{
"titulo": "Don Quijote de la Mancha",
"autor": "Miguel de Cervantes",
"anio": 1605,
"precio": 19.90,
"disponible": True,
},
{
"titulo": "Los pazos de Ulloa",
"autor": "Emilia Pardo Bazán",
"anio": 1886,
"precio": 10.50,
"disponible": False,
},
{
"titulo": "Cien años de soledad",
"autor": "Gabriel García Márquez",
"anio": 1967,
"precio": 21.90,
"disponible": True,
},
{
"titulo": "Nada",
"autor": "Carmen Laforet",
"anio": 1945,
"precio": 16.90,
"disponible": True,
},
]
anteriores = 0
for libro in catalogo:
    print(f"{libro['titulo']} ({libro['anio']}), de {libro['autor']}")
    if libro["anio"] < 1900:
        anteriores += 1
print("Libros anteriores a 1900:", anteriores)


# Tarea 4
# Definir funciones con parametros, valores por defecto y return

print("Precio con IVA calculado con función:", precio_con_iva(precio=precio))
print("Con el 21 % de IVA:", precio_con_iva(precio=precio, iva=21))

encontrados = buscar(catalogo, "años")# se busca un libro en el catálogo    
for libro in  encontrados:# bucle for para recorrer la lista de libros encontrados
    print("Encontrado: ", libro["titulo"])

class Libro: # se define la clase Libro
    def __init__(self, titulo, autor, anio, precio): # se define el constructor de la clase Libro
        self.titulo = titulo # se define el atributo titulo de la clase Libro
        self.autor = autor # se define el atributo autor de la clase Libro
        self.anio =  anio # se define el atributo anio de la clase Libro
        self.precio = precio # se define el atributo precio de la clase Libro
    
    def __str__(self): # se define el método __str__ de la clase Libro
        return f"{self.titulo} ({self.anio})"# se retorna el título y el año de publicación del libro
   
    def ficha(self): # se define el método ficha de la clase Libro
        print(f"{self.titulo}, de {self.autor}: {self.precio} euros")

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, precio, formato):
        super().__init__(titulo=titulo, autor=autor, anio=anio, precio=precio)
        self.formato = formato

libro1 = Libro(titulo="La Tribuna", autor="Emilia Pardo Bazán",
                anio=1883, precio=9.95)

libro1.ficha()
print(libro1)

libro2 = LibroDigital(
    titulo="Rayuela",
    autor="Julio Cortázar",
    anio=1963,
    precio=18.50,
    formato="EPUB",
)
libro2.ficha()
print("Formato:", libro2.formato)

# practica 7
# Pedir un dato a quien ejecuta un programa
precio_texto = input("¿Cuánto cuesta el libro en tu librería, en euros? ")
precio = float(precio_texto) # ahora precio es un número
print("Has escrito un precio de", precio, "euros")