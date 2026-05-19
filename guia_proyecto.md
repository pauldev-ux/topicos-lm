# Proyecto: Modelos de Lenguaje en Móviles — Guía

## Descripción general

Sistema ERP que corre un LLM **localmente** (sin internet ni APIs de nube).
El usuario escribe texto natural y el modelo genera un JSON estructurado que la app puede procesar.

---

## Tecnologías utilizadas

| Componente | Detalle |
|---|---|
| Modelo | Gemma 2 2B Instruct (`gemma-2-2b-it-Q4_K_M.gguf`) |
| Formato | GGUF (cuantizado Q4_K_M — optimizado para correr con pocos recursos) |
| Librería | `llama-cpp-python` (wrapper de llama.cpp en Python) |
| Control de salida | Gramática GBNF (Gramática Libre de Contexto) |
| Fuente del modelo | Hugging Face |

---

## ¿Por qué GBNF en lugar de fine-tuning?

- El **fine-tuning** requiere reentrenar los pesos del modelo — costoso en tiempo y hardware.
- La **gramática GBNF** actúa como un filtro: pone en probabilidad **cero** cualquier token que no encaje en la estructura definida.
- Resultado: el modelo siempre responde con JSON válido, sin texto adicional.

---

## Módulos del ERP (5 módulos, 13 acciones)

### Módulo `cliente`

#### `crear_cliente`
```json
{"tool": "cliente", "action": "crear_cliente", "payload": {"nombre": "Maria", "apellido": "Lopez"}}
```
**Prompt:** `"Registrar cliente nombre Maria apellido Lopez"`

#### `listar_clientes`
```json
{"tool": "cliente", "action": "listar_clientes", "payload": {}}
```
**Prompt:** `"Mostrar todos los clientes"`

#### `eliminar_cliente`
```json
{"tool": "cliente", "action": "eliminar_cliente", "payload": {"nombre": "Maria"}}
```
**Prompt:** `"Eliminar cliente Maria"`

---

### Módulo `producto`

#### `crear_producto`
```json
{"tool": "producto", "action": "crear_producto", "payload": {"nombre": "azucar", "precio": 20, "moneda": "Bs"}}
```
**Prompt:** `"Crear producto azucar precio Bs 20"`

#### `listar_productos`
```json
{"tool": "producto", "action": "listar_productos", "payload": {}}
```
**Prompt:** `"Listar todos los productos"`

#### `actualizar_precio`
```json
{"tool": "producto", "action": "actualizar_precio", "payload": {"nombre": "arroz", "precio": 15, "moneda": "Bs"}}
```
**Prompt:** `"Actualizar precio del arroz a Bs 15"`

#### `eliminar_producto`
```json
{"tool": "producto", "action": "eliminar_producto", "payload": {"nombre": "leche"}}
```
**Prompt:** `"Eliminar producto leche"`

---

### Módulo `inventario`

#### `actualizar_stock`
```json
{"tool": "inventario", "action": "actualizar_stock", "payload": {"nombre": "azucar", "cantidad": 100}}
```
**Prompt:** `"Actualizar stock de azucar cantidad 100"`

#### `consultar_stock`
```json
{"tool": "inventario", "action": "consultar_stock", "payload": {"nombre": "arroz"}}
```
**Prompt:** `"Consultar stock del arroz"`

---

### Módulo `compra`

#### `registrar_compra`
```json
{"tool": "compra", "action": "registrar_compra", "payload": {"producto": "azucar", "cantidad": 50, "precio": 18, "moneda": "Bs"}}
```
**Prompt:** `"Registrar compra de azucar cantidad 50 precio Bs 18 moneda Bs"`

#### `listar_compras`
```json
{"tool": "compra", "action": "listar_compras", "payload": {}}
```
**Prompt:** `"Listar todas las compras"`

---

### Módulo `venta`

#### `registrar_venta`
```json
{"tool": "venta", "action": "registrar_venta", "payload": {"producto": "arroz", "cantidad": 10, "precio": 16, "moneda": "Bs"}}
```
**Prompt:** `"Registrar venta de arroz cantidad 10 precio Bs 16 moneda Bs"`

#### `listar_ventas`
```json
{"tool": "venta", "action": "listar_ventas", "payload": {}}
```
**Prompt:** `"Listar todas las ventas"`

---

## Gramática GBNF (`gramatica.gbnf`)

### Reglas importantes del formato GBNF

- Los nombres de regla solo admiten letras, números y guiones (`-`). **No se permiten guiones bajos** (`_`).
- Las alternativas (`|`) deben ir en la misma línea, no en líneas separadas.
- Para strings usar `[^"]*` (cualquier carácter excepto comilla).
- El objeto `LlamaGrammar` se consume tras cada llamada — hay que recrearlo por cada inferencia.

```
root ::= crear-cliente-json | listar-clientes-json | eliminar-cliente-json | crear-producto-json | listar-productos-json | actualizar-precio-json | eliminar-producto-json | actualizar-stock-json | consultar-stock-json | registrar-compra-json | listar-compras-json | registrar-venta-json | listar-ventas-json

crear-cliente-json    ::= "{" ws "\"tool\": \"cliente\","    ws "\"action\": \"crear_cliente\","    ws "\"payload\": {" ws "\"nombre\": " string "," ws "\"apellido\": " string ws "}" ws "}"
listar-clientes-json  ::= "{" ws "\"tool\": \"cliente\","    ws "\"action\": \"listar_clientes\","  ws "\"payload\": {}" ws "}"
eliminar-cliente-json ::= "{" ws "\"tool\": \"cliente\","    ws "\"action\": \"eliminar_cliente\"," ws "\"payload\": {" ws "\"nombre\": " string ws "}" ws "}"

crear-producto-json    ::= "{" ws "\"tool\": \"producto\","   ws "\"action\": \"crear_producto\","    ws "\"payload\": {" ws "\"nombre\": " string "," ws "\"precio\": " number "," ws "\"moneda\": " string ws "}" ws "}"
listar-productos-json  ::= "{" ws "\"tool\": \"producto\","   ws "\"action\": \"listar_productos\","  ws "\"payload\": {}" ws "}"
actualizar-precio-json ::= "{" ws "\"tool\": \"producto\","   ws "\"action\": \"actualizar_precio\"," ws "\"payload\": {" ws "\"nombre\": " string "," ws "\"precio\": " number "," ws "\"moneda\": " string ws "}" ws "}"
eliminar-producto-json ::= "{" ws "\"tool\": \"producto\","   ws "\"action\": \"eliminar_producto\"," ws "\"payload\": {" ws "\"nombre\": " string ws "}" ws "}"

actualizar-stock-json ::= "{" ws "\"tool\": \"inventario\"," ws "\"action\": \"actualizar_stock\"," ws "\"payload\": {" ws "\"nombre\": " string "," ws "\"cantidad\": " number ws "}" ws "}"
consultar-stock-json  ::= "{" ws "\"tool\": \"inventario\"," ws "\"action\": \"consultar_stock\","  ws "\"payload\": {" ws "\"nombre\": " string ws "}" ws "}"

registrar-compra-json ::= "{" ws "\"tool\": \"compra\"," ws "\"action\": \"registrar_compra\"," ws "\"payload\": {" ws "\"producto\": " string "," ws "\"cantidad\": " number "," ws "\"precio\": " number "," ws "\"moneda\": " string ws "}" ws "}"
listar-compras-json   ::= "{" ws "\"tool\": \"compra\"," ws "\"action\": \"listar_compras\","   ws "\"payload\": {}" ws "}"

registrar-venta-json ::= "{" ws "\"tool\": \"venta\"," ws "\"action\": \"registrar_venta\"," ws "\"payload\": {" ws "\"producto\": " string "," ws "\"cantidad\": " number "," ws "\"precio\": " number "," ws "\"moneda\": " string ws "}" ws "}"
listar-ventas-json   ::= "{" ws "\"tool\": \"venta\"," ws "\"action\": \"listar_ventas\","   ws "\"payload\": {}" ws "}"

string ::= "\"" [^"]* "\""
number ::= [0-9]+ ("." [0-9]+)?
ws     ::= [ \t\n]*
```

---

## Cómo correr el proyecto

### Requisitos

```bash
pip install llama-cpp-python
```

### Ejecutar

```bash
python main.py
```

---

## Limitación importante (para mencionar en la presentación)

La **gramática garantiza que el JSON siempre es válido** (estructura, tipos, campos correctos), pero **no controla la semántica** — es decir, qué acción elige el modelo depende de qué tan claro es el prompt.

| Ejemplo de prompt ambiguo | Problema | Prompt correcto |
|---|---|---|
| `"El cliente compro azucar a Bs 20"` | El modelo puede elegir `crear_cliente` | `"Registrar compra de azucar cantidad 1 precio Bs 20 moneda Bs"` |
| `"Nuevo cliente Juan Perez"` | Puede confundir nombre y apellido | `"Registrar cliente nombre Juan apellido Perez"` |

**Conclusión:** modelos pequeños como Gemma 2B son sensibles al wording del prompt. Con modelos más grandes esto mejora notablemente.

---

## Estructura de archivos

```
Proyecto Modelo/
├── gemma-2-2b-it-Q4_K_M.gguf   # Modelo descargado de Hugging Face
├── gramatica.gbnf               # Gramática que controla el output del modelo
├── prompt.txt                   # Prompt de prueba individual
├── main.py                      # Script principal
└── guia_proyecto.md             # Esta guía
```

---

## Puntos clave para la presentación

1. **El modelo corre 100% local** — no hay llamadas a internet ni APIs externas.
2. **La gramática garantiza JSON válido** — el modelo no puede responder con texto libre.
3. **Cada módulo tiene su propio `tool`** — el sistema puede enrutar la acción al módulo correcto sin lógica adicional.
4. **Cada acción tiene su propia regla** — los campos del payload son exclusivos de cada acción, no se pueden mezclar.
5. **Escalable** — agregar una nueva acción solo requiere añadir una regla al `.gbnf` y actualizarlo en el system prompt.
6. **La semántica depende del prompt** — la gramática controla la estructura, pero el modelo pequeño necesita prompts claros para elegir la acción correcta.
