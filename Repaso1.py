autor_buscado = input("Introduce el nombre del autor que deseas buscar: ")
libros = [
    {
        "titulo": "La Ladrona de libros",
        "autor": "Markus Zusak"
    },
    {
        "titulo": "El asesino del Crucifijo",
        "autor": "Chris Carter"
    },
    {
        "titulo": "El Psicoanalista",
        "autor": "John Katzenbach"
    },
    {
        "titulo": "Jaque al Psicoanalista",
        "autor": "John Katzenbach"
    }

]

def libros_de(catalogo, autor):
    titulos = []
    for libro in catalogo:
        if autor.lower() in libro["autor"].lower():
            titulos.append(libro["titulo"])
    return titulos
resultado = libros_de(libros, autor_buscado)

for titulo in resultado:
    print(titulo)

print("Libros de", autor_buscado, ":", len(resultado))