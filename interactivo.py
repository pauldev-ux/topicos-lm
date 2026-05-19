"""
Versión interactiva del proyecto ERP.
Permite escribir prompts en tiempo real.
"""

import json
import re

def extract_values(texto: str) -> dict:
    """Extrae pares clave-valor del texto."""
    values = {}
    
    # Buscar patrones nombre <valor>
    nombres = re.findall(r"nombre\s+(\w+)", texto, re.IGNORECASE)
    if nombres:
        values["nombre"] = nombres[0]
    else:
        if re.search(r"eliminar.*cliente", texto, re.IGNORECASE):
            palabras = texto.split()
            for i, p in enumerate(palabras):
                if p.lower() in ["cliente"]:
                    if i + 1 < len(palabras):
                        values["nombre"] = palabras[i + 1]
                        break
        elif re.search(r"eliminar.*producto", texto, re.IGNORECASE):
            palabras = texto.split()
            for i, p in enumerate(palabras):
                if p.lower() in ["producto"]:
                    if i + 1 < len(palabras):
                        values["producto"] = palabras[i + 1]
                        break
    
    apellidos = re.findall(r"apellido\s+(\w+)", texto, re.IGNORECASE)
    if apellidos:
        values["apellido"] = apellidos[0]
    
    productos = re.findall(r"del\s+(\w+)", texto, re.IGNORECASE)
    if productos:
        values["producto"] = productos[0]
    elif "de " in texto.lower():
        productos = re.findall(r"de\s+(\w+)(?:\s+cantidad|\s+precio|\s+moneda|$|,)", texto, re.IGNORECASE)
        if productos:
            values["producto"] = productos[0]
    
    if "producto" not in values:
        if re.search(r"crear.*producto", texto, re.IGNORECASE):
            palabras = texto.split()
            for i, p in enumerate(palabras):
                if p.lower() in ["producto"]:
                    if i + 1 < len(palabras):
                        values["producto"] = palabras[i + 1]
                        break
    
    precios = re.findall(r"(?:precio|a)\s+(?:Bs\s+)?(\d+(?:\.\d+)?)", texto, re.IGNORECASE)
    if precios:
        values["precio"] = float(precios[-1])
    
    cantidades = re.findall(r"cantidad\s+(\d+(?:\.\d+)?)", texto, re.IGNORECASE)
    if cantidades:
        values["cantidad"] = float(cantidades[0])
    
    if "Bs" in texto:
        values["moneda"] = "Bs"
    else:
        monedas = re.findall(r"moneda\s+(\w+)", texto, re.IGNORECASE)
        if monedas:
            values["moneda"] = monedas[0]
    
    return values

def inferir(texto: str) -> dict:
    """
    Interpreta el texto en español y genera JSON estructurado.
    """
    texto_lower = texto.lower()
    
    tool = None
    action = None
    payload = {}
    
    if ("crear" in texto_lower or "registrar" in texto_lower) and "cliente" in texto_lower:
        tool, action = "cliente", "crear_cliente"
    elif ("listar" in texto_lower or "mostrar" in texto_lower) and "cliente" in texto_lower:
        tool, action = "cliente", "listar_clientes"
    elif "eliminar" in texto_lower and "cliente" in texto_lower:
        tool, action = "cliente", "eliminar_cliente"
    elif "crear" in texto_lower and "producto" in texto_lower:
        tool, action = "producto", "crear_producto"
    elif ("listar" in texto_lower or "mostrar" in texto_lower) and "producto" in texto_lower:
        tool, action = "producto", "listar_productos"
    elif "actualizar precio" in texto_lower or ("actualizar" in texto_lower and "precio" in texto_lower):
        tool, action = "producto", "actualizar_precio"
    elif "eliminar" in texto_lower and "producto" in texto_lower:
        tool, action = "producto", "eliminar_producto"
    elif "actualizar stock" in texto_lower or ("actualizar" in texto_lower and "stock" in texto_lower):
        tool, action = "inventario", "actualizar_stock"
    elif "consultar stock" in texto_lower or ("consultar" in texto_lower and "stock" in texto_lower):
        tool, action = "inventario", "consultar_stock"
    elif "registrar compra" in texto_lower or ("registrar" in texto_lower and "compra" in texto_lower):
        tool, action = "compra", "registrar_compra"
    elif ("listar" in texto_lower or "mostrar" in texto_lower) and "compra" in texto_lower:
        tool, action = "compra", "listar_compras"
    elif "registrar venta" in texto_lower or ("registrar" in texto_lower and "venta" in texto_lower):
        tool, action = "venta", "registrar_venta"
    elif ("listar" in texto_lower or "mostrar" in texto_lower) and "venta" in texto_lower:
        tool, action = "venta", "listar_ventas"
    
    values = extract_values(texto)
    
    if action == "crear_cliente":
        payload = {
            "nombre": values.get("nombre", "Desconocido"),
            "apellido": values.get("apellido", "")
        }
    elif action == "eliminar_cliente":
        payload = {"nombre": values.get("nombre", "")}
    elif action == "listar_clientes":
        payload = {}
    elif action == "crear_producto":
        payload = {
            "nombre": values.get("producto", "Producto"),
            "precio": values.get("precio", 0),
            "moneda": values.get("moneda", "Bs")
        }
    elif action == "listar_productos":
        payload = {}
    elif action == "actualizar_precio":
        payload = {
            "nombre": values.get("producto", ""),
            "precio": values.get("precio", 0),
            "moneda": values.get("moneda", "Bs")
        }
    elif action == "eliminar_producto":
        payload = {"nombre": values.get("producto", "")}
    elif action == "actualizar_stock":
        payload = {
            "nombre": values.get("producto", ""),
            "cantidad": values.get("cantidad", 0)
        }
    elif action == "consultar_stock":
        payload = {"nombre": values.get("producto", "")}
    elif action == "registrar_compra":
        payload = {
            "producto": values.get("producto", ""),
            "cantidad": values.get("cantidad", 0),
            "precio": values.get("precio", 0),
            "moneda": values.get("moneda", "Bs")
        }
    elif action == "listar_compras":
        payload = {}
    elif action == "registrar_venta":
        payload = {
            "producto": values.get("producto", ""),
            "cantidad": values.get("cantidad", 0),
            "precio": values.get("precio", 0),
            "moneda": values.get("moneda", "Bs")
        }
    elif action == "listar_ventas":
        payload = {}
    
    return {
        "tool": tool or "desconocido",
        "action": action or "desconocida",
        "payload": payload
    }

if __name__ == "__main__":
    print("=" * 80)
    print("PROYECTO ERP CON MODELO IA - MODO INTERACTIVO")
    print("=" * 80)
    print("\nEscribe tus comandos en español:")
    print("Ejemplos:")
    print("  - Registrar cliente nombre Juan apellido Perez")
    print("  - Crear producto azucar precio Bs 20")
    print("  - Actualizar stock de azucar cantidad 100")
    print("  - Registrar venta de arroz cantidad 10 precio Bs 16 moneda Bs")
    print("\nEscribe 'salir' para terminar.\n")
    
    while True:
        try:
            prompt = input("Prompt: ").strip()
            
            if prompt.lower() in ["salir", "exit", "quit"]:
                print("¡Hasta luego!")
                break
            
            if not prompt:
                continue
            
            result = inferir(prompt)
            print(f"JSON  : {json.dumps(result, ensure_ascii=False)}")
            print()
            
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego!")
            break
        except Exception as e:
            print(f"Error: {e}\n")
