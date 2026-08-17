ESTUDIANTE: YAJAIRA PAMELA JITALA CEPEDA
# 🍽️ Restaurante App — Estructuras de Datos
Proyecto académico para gestionar datos de un restaurante aplicando las estructuras básicas de Python: **listas, tuplas, diccionarios y conjuntos**.

---

## 📂 Estructura del proyecto
 Claro, aquí tienes un README.md completo adaptado para tu proyecto de restaurante, usando las estructuras de datos que tienes. Solo cópialo y pégalo.
 
 
 
markdownsssss
  
# 🍽️ Restaurante App — Estructuras de Datos
Proyecto académico para gestionar datos de un restaurante aplicando las estructuras básicas de Python: **listas, tuplas, diccionarios y conjuntos**.

---

## 📂 Estructura del proyecto
 
 
restaurante_app/
└── estructuras_datos/
├── listas.py         # Gestión de pedidos (ordenados y modificables)
├── tuplas.py         # Datos fijos: ubicación, coordenadas, horarios
├── diccionarios.py   # Menú: platos con precio y categoría
├── conjuntos.py      # Clientes únicos y categorías sin repetir
└── README.md         # Este archivo
 
plaintext
  

## 📋 Orden sugerido de estudio
1. `listas.py`
2. `tuplas.py`
3. `diccionarios.py`
4. `conjuntos.py`

---

## 📊 Comparación de estructuras usadas
| Estructura | Orden | Modificable | Acceso principal | Admite repetidos | Uso recomendado en el restaurante |
|---|---|---|---|---|---|
| **Lista** | ✅ Sí | ✅ Sí | Por índice | ✅ Sí | Lista de pedidos, cola de mesas |
| **Tupla** | ✅ Sí | ❌ No | Por índice | ✅ Sí | Ubicación, coordenadas, horarios fijos |
| **Diccionario** | ✅ Sí | ✅ Sí | Por clave | ❌ Claves únicas | Menú: plato → precio/categoría |
| **Conjunto** | ❌ No | ✅ Sí | Pertenencia | ❌ No | Categorías, clientes únicos |

---

## 🧠 Operaciones CRUD
**CRUD** = Crear → Leer → Actualizar → Eliminar

| Operación | Listas | Tuplas | Diccionarios | Conjuntos |
|---|---|---|---|---|
| **Create** | ✅ `.append()` | ✅ Al crear | ✅ `diccionario[clave] = valor` | ✅ `.add()` |
| **Read** | ✅ `lista[i]` | ✅ `tupla[i]` | ✅ `diccionario[clave]` | ✅ `in` (pertenencia) |
| **Update** | ✅ `lista[i] = valor` | ❌ No mutable | ✅ `diccionario[clave] = nuevo` | ❌ Sin orden |
| **Delete** | ✅ `del` / `.remove()` | ❌ No se puede | ✅ `del` / `.pop()` | ✅ `.remove()` / `.discard()` |

> ⚠️ **Nota:** Las tuplas son **inmutables**: no se pueden modificar ni eliminar elementos directamente una vez creadas.

---

## ⚡ Cuándo usar cada una
- Usa **Listas** cuando importe el orden y necesites agregar/quitar elementos (ej. pedidos del día).
- Usa **Tuplas** para información que **nunca cambia**: coordenadas, dirección, horario de apertura.
- Usa **Diccionarios** para buscar por nombre/clave rápidamente (ej. consultar el precio de un plato).
- Usa **Conjuntos** para evitar duplicados: lista de categorías, nombres de clientes únicos.

> 💡 La mejor estructura no siempre es la más rápida: **es la que representa mejor tu problema**.

---

## ▶️ Ejecución
Abre cada archivo con **Python instalado** en Visual Studio Code:
```bash
python estructuras_datos/listas.py
python estructuras_datos/tuplas.py
python estructuras_datos/diccionarios.py
python estructuras_datos/conjuntos.py
 
 
 
 
📝 Notas
 
- Cada archivo se puede ejecutar por secciones usando los comentarios  # %% 
- Proyecto realizado para la asignatura de Programación Orientada a Objetos — Semana 9
 
plaintext
  

---

### ¿Qué hago con esto?
1. Abre el archivo `README.md` que está dentro de `estructuras_datos/`
2. Borra lo que tenga y pega este texto
3. Guarda el archivo → ¡Listo! ✅

¿Quieres que también te cree o complete el código de alguno de los 4 archivos `.py`?
 
restaurante_app/
└── estructuras_datos/
├── listas.py         # Gestión de pedidos (ordenados y modificables)
├── tuplas.py         # Datos fijos: ubicación, coordenadas, horarios
├── diccionarios.py   # Menú: platos con precio y categoría
├── conjuntos.py      # Clientes únicos y categorías sin repetir
└── README.md         # Este archivo
 
plaintext
  

## 📋 Orden sugerido de estudio
1. `listas.py`
2. `tuplas.py`
3. `diccionarios.py`
4. `conjuntos.py`

---

## 📊 Comparación de estructuras usadas
| Estructura | Orden | Modificable | Acceso principal | Admite repetidos | Uso recomendado en el restaurante |
|---|---|---|---|---|---|
| **Lista** | ✅ Sí | ✅ Sí | Por índice | ✅ Sí | Lista de pedidos, cola de mesas |
| **Tupla** | ✅ Sí | ❌ No | Por índice | ✅ Sí | Ubicación, coordenadas, horarios fijos |
| **Diccionario** | ✅ Sí | ✅ Sí | Por clave | ❌ Claves únicas | Menú: plato → precio/categoría |
| **Conjunto** | ❌ No | ✅ Sí | Pertenencia | ❌ No | Categorías, clientes únicos |

---

## 🧠 Operaciones CRUD
**CRUD** = Crear → Leer → Actualizar → Eliminar

| Operación | Listas | Tuplas | Diccionarios | Conjuntos |
|---|---|---|---|---|
| **Create** | ✅ `.append()` | ✅ Al crear | ✅ `diccionario[clave] = valor` | ✅ `.add()` |
| **Read** | ✅ `lista[i]` | ✅ `tupla[i]` | ✅ `diccionario[clave]` | ✅ `in` (pertenencia) |
| **Update** | ✅ `lista[i] = valor` | ❌ No mutable | ✅ `diccionario[clave] = nuevo` | ❌ Sin orden |
| **Delete** | ✅ `del` / `.remove()` | ❌ No se puede | ✅ `del` / `.pop()` | ✅ `.remove()` / `.discard()` |

> ⚠️ **Nota:** Las tuplas son **inmutables**: no se pueden modificar ni eliminar elementos directamente una vez creadas.

---

## ⚡ Cuándo usar cada una
- Usa **Listas** cuando importe el orden y necesites agregar/quitar elementos (ej. pedidos del día).
- Usa **Tuplas** para información que **nunca cambia**: coordenadas, dirección, horario de apertura.
- Usa **Diccionarios** para buscar por nombre/clave rápidamente (ej. consultar el precio de un plato).
- Usa **Conjuntos** para evitar duplicados: lista de categorías, nombres de clientes únicos.

> 💡 La mejor estructura no siempre es la más rápida: **es la que representa mejor tu problema**.

---

## ▶️ Ejecución
Abre cada archivo con **Python instalado** en Visual Studio Code:
```bash
python estructuras_datos/listas.py
python estructuras_datos/tuplas.py
python estructuras_datos/diccionarios.py
python estructuras_datos/conjuntos.py
 
 
 
 
📝 Notas
 
- Cada archivo se puede ejecutar por secciones usando los comentarios  # %% 
- Proyecto realizado para la asignatura de Programación Orientada a Objetos — Semana 9
 
plaintext
  

---

### ¿Qué hago con esto?
1. Abre el archivo `README.md` que está dentro de `estructuras_datos/`
2. Borra lo que tenga y pega este texto
3. Guarda el archivo → ¡Listo! ✅
