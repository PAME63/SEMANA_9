# CONJUNTOS
# Un conjunto, set en Python, guarda elementos unicos.
# Es mutable, no tiene orden fijo y no usa indices.
#
# Elementos unicos: no permite repetidos.
# No indexado: no se accede con posiciones como conjunto[0].
#
# Sugerencia para clase:
# Ejecuta este archivo por secciones usando los bloques # %%.

# %% 1. Crear un conjunto desde una lista
correos = [
    "a@uea.edu.ec",
    "b@uea.edu.ec",
    "a@uea.edu.ec",  # duplicado
    "c@uea.edu.ec"
]

correos_unicos = set(correos)

print("Lista original:")
print(correos)

print("Conjunto sin duplicados:")
print(correos_unicos)

# %% 2. Verificar existencia (READ)
# Esta busqueda suele ser muy rapida en conjuntos.
print("Existe b@uea.edu.ec?", "b@uea.edu.ec" in correos_unicos)
print("Existe x@uea.edu.ec?", "x@uea.edu.ec" in correos_unicos)

# %% 3. Agregar datos (CREATE)
correos_unicos.add("d@uea.edu.ec")

print("Despues de agregar:")
print(correos_unicos)

# %% 4. Actualizar datos (UPDATE)
# En un conjunto no se actualiza por indice porque no tiene posiciones.
# Para cambiar un dato: eliminamos el anterior y agregamos el nuevo.
correos_unicos.remove("d@uea.edu.ec")
correos_unicos.add("dilan@uea.edu.ec")

print("Despues de simular una actualizacion:")
print(correos_unicos)

# %% 5. Eliminar datos (DELETE)
correos_unicos.discard("a@uea.edu.ec")  # no falla si el elemento no existe

print("Despues de eliminar:")
print(correos_unicos)

# %% 6. Operaciones de conjuntos
grupo_a = {"Kfc", "Delicias", "Oro"}
grupo_b = {"Delicias", "Zazu"}

print("Union:", grupo_a | grupo_b)
print("Interseccion:", grupo_a & grupo_b)
print("Diferencia:", grupo_a - grupo_b)

# %% 7. Cuando usar conjuntos
# Usa un conjunto cuando:
# - necesitas evitar datos repetidos;
# - necesitas comprobar si un elemento existe;
# - necesitas comparar grupos de datos.
#
# Ejemplo real:
# Correos unicos, etiquetas, permisos, estudiantes inscritos en grupos.