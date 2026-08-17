# DICCIONARIOS
# Un diccionario guarda datos en pares clave: valor.
# Es mutable y permite acceder directamente por una clave.
#
# clave: nombre del dato, por ejemplo "correo".
# valor: contenido asociado a esa clave, por ejemplo "ana@uea.edu.ec".
#
# Sugerencia para clase:
# Ejecuta este archivo por secciones usando los bloques # %%.

# %% 1. Crear un diccionario
restaurante = {
    "nombre": "Kfc",
    "edad": 93,
    "correo": "Kfc@uea.edu.ec"
}

print("Diccionario inicial:")
print(restaurante)

# %% 2. Leer datos por clave (READ)
print("Nombre:", restaurante["nombre"])
print("Correo:", restaurante["correo"])

# get permite leer de forma segura si la clave podria no existir.
print("Telefono:", restaurante.get("telefono", "No registrado"))

# %% 3. Agregar datos (CREATE)
restaurante["comida rapida"] = "gratis"
restaurante["locales"] = 24000

print("Despues de agregar:")
print(restaurante)

# %% 4. Actualizar datos (UPDATE)
restaurante["edad"] = 93
restaurante["correo"] = "kfc.actualizado@uea.edu.ec"

print("Despues de actualizar:")
print(restaurante)

# %% 5. Recorrer un diccionario
# items() devuelve clave y valor en cada vuelta.
for clave, valor in restaurante.items():
    print(clave, "=>", valor)

# %% 6. Eliminar datos (DELETE)
correo_eliminado = restaurante.pop("correo")

print("Correo eliminado:", correo_eliminado)
print("Diccionario final:")
print(restaurante)

# %% 7. Cuando usar diccionarios
# Usa un diccionario cuando:
# - cada dato tiene un nombre o identificador claro;
# - necesitas buscar rapidamente por una clave;
# - quieres representar un objeto con sus propiedades.
#
# Ejemplo real:
# Perfil de usuario, producto con precio, estudiante con notas.