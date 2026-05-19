# Proyecto con Modelo IA — ERP Local con LLM

Sistema ERP que usa un modelo de lenguaje corriendo **100% localmente** (sin internet ni APIs de nube).
El usuario escribe texto natural y el modelo genera un JSON estructurado listo para ser procesado por cada módulo.

---

## Tecnologías

| Componente | Detalle |
|---|---|
| Modelo | Gemma 2 2B Instruct (`gemma-2-2b-it-Q4_K_M.gguf`) |
| Formato | GGUF cuantizado Q4_K_M — optimizado para hardware con pocos recursos |
| Librería | `llama-cpp-python` |
| Control de salida | Gramática GBNF (garantiza JSON válido siempre) |
| Fuente del modelo | [Hugging Face](https://huggingface.co/google/gemma-2-2b-it) |

---

## Módulos del ERP

El sistema cuenta con **5 módulos** y **13 acciones** en total:

| Módulo | Acciones |
|---|---|
| `cliente` | `crear_cliente`, `listar_clientes`, `eliminar_cliente` |
| `producto` | `crear_producto`, `listar_productos`, `actualizar_precio`, `eliminar_producto` |
| `inventario` | `actualizar_stock`, `consultar_stock` |
| `compra` | `registrar_compra`, `listar_compras` |
| `venta` | `registrar_venta`, `listar_ventas` |

---

## ¿Cómo funciona?

1. El usuario escribe una instrucción en texto natural.
2. El modelo interpreta la instrucción y elige el módulo y la acción correcta.
3. La gramática GBNF fuerza que la salida sea siempre un JSON válido con la estructura exacta.

**Ejemplo:**

```
Prompt : Registrar cliente nombre Maria apellido Lopez
JSON   : {"tool": "cliente", "action": "crear_cliente", "payload": {"nombre": "Maria", "apellido": "Lopez"}}

Prompt : Actualizar stock de azucar cantidad 100
JSON   : {"tool": "inventario", "action": "actualizar_stock", "payload": {"nombre": "azucar", "cantidad": 100}}

Prompt : Registrar venta de arroz cantidad 10 precio Bs 16 moneda Bs
JSON   : {"tool": "venta", "action": "registrar_venta", "payload": {"producto": "arroz", "cantidad": 10, "precio": 16, "moneda": "Bs"}}
```

---

## Estructura del proyecto

```
ProyectoconmodeloIA/
├── main.py              # Script principal
├── gramatica.gbnf       # Gramática que controla el output del modelo
├── guia_proyecto.md     # Documentación detallada
├── prompt.txt           # Prompt de prueba individual
└── README.md
```

> El modelo `gemma-2-2b-it-Q4_K_M.gguf` no está incluido en el repositorio por su tamaño.
> Descargarlo desde Hugging Face y colocarlo en la raíz del proyecto.

---

## Instalación y uso

```bash
pip install llama-cpp-python
python main.py
```

---

## ¿Por qué GBNF en lugar de fine-tuning?

- El **fine-tuning** requiere reentrenar los pesos del modelo — costoso en tiempo y hardware.
- La **gramática GBNF** pone en probabilidad **cero** cualquier token que no encaje en la estructura definida.
- Resultado: JSON válido garantizado, sin importar el modelo ni el prompt.
