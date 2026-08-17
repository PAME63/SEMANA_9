# TUPLAS
# Una tupla guarda varios datos en un solo nombre.
# Es ordenada, indexada e inmutable.
#
# Inmutable significa que no se puede modificar despues de crearla.
# Esto ayuda cuando queremos proteger datos que no deberian cambiar.
#
# Sugerencia para clase:
# Ejecuta este archivo por secciones usando los bloques # %%.

# %% 1. Crear una tupla
coordenada = (-0.8566, -78.5249)  # latitud, longitud

print("Tupla inicial:")
print(coordenada)

# %% 2. Leer datos por indice (READ)
print("Latitud:", coordenada[0])
print("Longitud:", coordenada[1])

# %% 3. Desempaquetar una tupla
# Desempaquetar significa asignar cada posicion a una variable.
latitud, longitud = coordenada

print("Latitud desempaquetada:", latitud)
print("Longitud desempaquetada:", longitud)

# %% 4. Intentar actualizar una tupla
# Esta linea daria error porque las tuplas son inmutables.
# Descomenta para mostrar el TypeError en clase.
#
# coordenada[0] = 0

# Si necesitas cambiar un valor, normalmente creas una nueva tupla.
coordenada_actualizada = (0.1807, -76.6413)

print("Nueva coordenada:")
print(coordenada_actualizada)

# %% 5. "Eliminar" en tuplas
# No se elimina un elemento interno directamente.
# Si ya no necesitas la tupla completa, puedes eliminar la variable.
temporal = ("dato 1", "dato 2")
print("Tupla temporal:", temporal)

del temporal
# print(temporal)  # Descomenta para ver NameError porque ya no existe.

# %% 6. Cuando usar tuplas
# Usa una tupla cuando:
# - los datos tienen un orden fijo;
# - no deberian cambiar durante el programa;
# - quieres representar una agrupacion pequena y estable.
#
# Ejemplo real:
# Coordenadas, fecha de nacimiento, dimensiones de una pantalla.
