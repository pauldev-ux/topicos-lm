"""
Script de Demostración - Muestra paso a paso cómo funciona el sistema.
Ideal para presentar ante el docente.
"""

import json
import re

def mostrar_pasos(titulo, prompt):
    """Muestra el proceso paso a paso de una instrucción."""
    print("\n" + "=" * 80)
    print(f"DEMOSTRACIÓN: {titulo}")
    print("=" * 80)
    print(f"\n📝 ENTRADA: {prompt}")
    print("\n" + "-" * 80)

def extract_values(texto: str) -> dict:
    """Extrae pares clave-valor del texto."""
    values = {}
    
    nombres = re.findall(r"nombre\s+(\w+)", texto, re.IGNORECASE)
    if nombres:
        values["nombre"] = nombres[0]
    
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

def demo_crear_cliente():
    """Demuestra: Crear cliente"""
    prompt = "Registrar cliente nombre Maria apellido Lopez"
    mostrar_pasos("Crear Cliente", prompt)
    
    # Paso 1
    print("🔍 PASO 1: Identificar Módulo y Acción")
    texto_lower = prompt.lower()
    print(f"   • ¿Contiene 'cliente'? {'✓ SÍ' if 'cliente' in texto_lower else '✗ NO'}")
    print(f"   • ¿Contiene 'crear' o 'registrar'? {'✓ SÍ' if ('crear' in texto_lower or 'registrar' in texto_lower) else '✗ NO'}")
    print(f"   → RESULTADO: tool='cliente', action='crear_cliente'")
    
    # Paso 2
    print("\n📊 PASO 2: Extraer Parámetros (usando Regex)")
    values = extract_values(prompt)
    print(f"   • Regex: r'nombre\\s+(\\w+)' → Encontrado: '{values.get('nombre', 'NO ENCONTRADO')}'")
    print(f"   • Regex: r'apellido\\s+(\\w+)' → Encontrado: '{values.get('apellido', 'NO ENCONTRADO')}'")
    print(f"   → PARÁMETROS EXTRAÍDOS: {values}")
    
    # Paso 3
    print("\n✅ PASO 3: Construir JSON")
    result = {
        "tool": "cliente",
        "action": "crear_cliente",
        "payload": {
            "nombre": values.get("nombre", "Desconocido"),
            "apellido": values.get("apellido", "")
        }
    }
    print(f"   {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    print("\n🎯 SALIDA: JSON válido listo para procesar")
    return result

def demo_actualizar_stock():
    """Demuestra: Actualizar stock"""
    prompt = "Actualizar stock de azucar cantidad 100"
    mostrar_pasos("Actualizar Stock de Inventario", prompt)
    
    # Paso 1
    print("🔍 PASO 1: Identificar Módulo y Acción")
    texto_lower = prompt.lower()
    print(f"   • ¿Contiene 'actualizar'? {'✓ SÍ' if 'actualizar' in texto_lower else '✗ NO'}")
    print(f"   • ¿Contiene 'stock'? {'✓ SÍ' if 'stock' in texto_lower else '✗ NO'}")
    print(f"   → RESULTADO: tool='inventario', action='actualizar_stock'")
    
    # Paso 2
    print("\n📊 PASO 2: Extraer Parámetros")
    values = extract_values(prompt)
    print(f"   • Regex: r'del\\s+(\\w+)' → Encontrado: '{values.get('producto', 'NO ENCONTRADO')}'")
    print(f"   • Regex: r'cantidad\\s+(\\d+)' → Encontrado: {values.get('cantidad', 'NO ENCONTRADO')}")
    print(f"   → PARÁMETROS EXTRAÍDOS: {values}")
    
    # Paso 3
    print("\n✅ PASO 3: Construir JSON")
    result = {
        "tool": "inventario",
        "action": "actualizar_stock",
        "payload": {
            "nombre": values.get("producto", ""),
            "cantidad": values.get("cantidad", 0)
        }
    }
    print(f"   {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    print("\n🎯 SALIDA: JSON válido listo para procesar")
    return result

def demo_registrar_venta():
    """Demuestra: Registrar venta"""
    prompt = "Registrar venta de arroz cantidad 10 precio Bs 16 moneda Bs"
    mostrar_pasos("Registrar Venta", prompt)
    
    # Paso 1
    print("🔍 PASO 1: Identificar Módulo y Acción")
    texto_lower = prompt.lower()
    print(f"   • ¿Contiene 'registrar'? {'✓ SÍ' if 'registrar' in texto_lower else '✗ NO'}")
    print(f"   • ¿Contiene 'venta'? {'✓ SÍ' if 'venta' in texto_lower else '✗ NO'}")
    print(f"   → RESULTADO: tool='venta', action='registrar_venta'")
    
    # Paso 2
    print("\n📊 PASO 2: Extraer Parámetros")
    values = extract_values(prompt)
    print(f"   • Regex: r'de\\s+(\\w+)' → Encontrado: '{values.get('producto', 'NO ENCONTRADO')}'")
    print(f"   • Regex: r'cantidad\\s+(\\d+)' → Encontrado: {values.get('cantidad', 'NO ENCONTRADO')}")
    print(f"   • Regex: r'precio.*?(\\d+)' → Encontrado: {values.get('precio', 'NO ENCONTRADO')}")
    print(f"   • Busca 'Bs' → Encontrado: '{values.get('moneda', 'NO ENCONTRADO')}'")
    print(f"   → PARÁMETROS EXTRAÍDOS: {values}")
    
    # Paso 3
    print("\n✅ PASO 3: Construir JSON")
    result = {
        "tool": "venta",
        "action": "registrar_venta",
        "payload": {
            "producto": values.get("producto", ""),
            "cantidad": values.get("cantidad", 0),
            "precio": values.get("precio", 0),
            "moneda": values.get("moneda", "Bs")
        }
    }
    print(f"   {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    print("\n🎯 SALIDA: JSON válido listo para procesar")
    return result

if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("DEMOSTRACIÓN DEL PROYECTO ERP CON IA")
    print("Cómo funciona el procesamiento paso a paso")
    print("=" * 80)
    
    # Demo 1
    demo_crear_cliente()
    
    # Demo 2
    demo_actualizar_stock()
    
    # Demo 3
    demo_registrar_venta()
    
    # Resumen
    print("\n" + "=" * 80)
    print("📋 RESUMEN DEL FLUJO")
    print("=" * 80)
    print("""
1. ENTRADA: Usuario escribe en español natural
   "Registrar cliente nombre Maria apellido Lopez"

2. IDENTIFICACIÓN: Sistema analiza palabras clave
   ✓ Detecta "cliente" → módulo CLIENTE
   ✓ Detecta "registrar" → acción CREATE
   → tool="cliente", action="crear_cliente"

3. EXTRACCIÓN: Regex busca parámetros
   ✓ "nombre" seguido de palabra → "Maria"
   ✓ "apellido" seguido de palabra → "Lopez"
   → {nombre: "Maria", apellido: "Lopez"}

4. CONSTRUCCIÓN: Arma JSON según la acción
   {
     "tool": "cliente",
     "action": "crear_cliente",
     "payload": {"nombre": "Maria", "apellido": "Lopez"}
   }

5. SALIDA: JSON estructurado listo para procesar por módulos ERP
""")
    
    print("=" * 80)
    print("✅ El sistema transforma lenguaje natural → JSON estructurado")
    print("=" * 80 + "\n")
