from llama_cpp import Llama, LlamaGrammar

llm = Llama(model_path="gemma-2-2b-it-Q4_K_M.gguf", verbose=False)

with open("gramatica.gbnf", "r", encoding="utf-8") as f:
    GRAMMAR_STR = f.read()

SYSTEM = (
    "Eres un asistente de un sistema ERP. "
    "Modulos disponibles: cliente, producto, inventario, compra, venta. "
    "Acciones disponibles: "
    "crear_cliente, listar_clientes, eliminar_cliente, "
    "crear_producto, listar_productos, actualizar_precio, eliminar_producto, "
    "actualizar_stock, consultar_stock, "
    "registrar_compra, listar_compras, "
    "registrar_venta, listar_ventas. "
    "Responde SOLO con un JSON valido, sin texto adicional."
)

PROMPTS_DE_PRUEBA = [
    "Registrar cliente nombre Maria apellido Lopez",
    "Mostrar todos los clientes",
    "Eliminar cliente Maria",
    "Crear producto azucar precio Bs 20",
    "Listar todos los productos",
    "Actualizar precio del arroz a Bs 15",
    "Eliminar producto leche",
    "Actualizar stock de azucar cantidad 100",
    "Consultar stock del arroz",
    "Registrar compra de azucar cantidad 50 precio Bs 18 moneda Bs",
    "Listar todas las compras",
    "Registrar venta de arroz cantidad 10 precio Bs 16 moneda Bs",
    "Listar todas las ventas",
]

def inferir(texto: str) -> str:
    grammar = LlamaGrammar.from_string(GRAMMAR_STR)
    prompt = (
        f"<start_of_turn>user\n{SYSTEM}\n\nTexto: {texto}<end_of_turn>\n"
        f"<start_of_turn>model\n"
    )
    response = llm(prompt, grammar=grammar, max_tokens=200, temperature=0.0)
    return response["choices"][0]["text"]

if __name__ == "__main__":
    for texto in PROMPTS_DE_PRUEBA:
        print(f"\nPrompt : {texto}")
        print(f"JSON   : {inferir(texto)}")
