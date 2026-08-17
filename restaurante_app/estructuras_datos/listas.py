# LISTAS
# Una lista guarda varios datos en un solo nombre.
# Es ordenada, mutable e indexada.
#
# Ordenada: conserva el orden en que agregamos los elementos.
# Mutable: se puede modificar despues de crearla.
# Indexada: cada elemento tiene una posicion: 0, 1, 2, ...
#
# Sugerencia para clase:
# Ejecuta este archivo por secciones usando los bloques # %%.

# %% 1. Crear una lista
restaurantes = ["Kfc", "Delicias", "Oro"]

print("Lista inicial:")
print(restaurantes)

# %% 2. Leer datos por indice
# En Python, el primer elemento esta en el indice 0.
print("Primer restaurante:", restaurantes[0])
print("Segundo restaurante:", restaurantes[1])
print("Ultimo restaurante:", restaurantes[-1])

# %% 3. Recorrer una lista
# enumerate permite ver el indice y el valor al mismo tiempo.
for indice, nombre in enumerate(restaurantes):
    print(indice, "=>", nombre)

# %% 4. Agregar datos (CREATE)
restaurantes.append("Elmer")       # agrega al final
restaurantes.insert(1, "Zazu")    # agrega en una posicion especifica

print("Despues de agregar:")
print(restaurantes)

# %% 5. Actualizar datos (UPDATE)
# Como la lista es mutable, podemos cambiar un elemento usando su indice.
restaurantes[2] = " Don Luis"

print("Despues de actualizar:")
print(restaurantes)

# %% 6. Eliminar datos (DELETE)
restaurantes.remove("Zazu")       # elimina por valor
eliminado = restaurantes.pop(0)    # elimina por indice y devuelve el dato

print("Dato eliminado con pop:", eliminado)
print("Lista final:")
print(restaurantes)

# %% 7. Cuando usar listas
# Usa una lista cuando:
# - necesitas mantener el orden de los datos;
# - necesitas acceder por posicion;
# - necesitas agregar, cambiar o eliminar elementos con frecuencia.
#
# Ejemplo real:
# Carrito de compras, lista de estudiantes, tareas pendientes.