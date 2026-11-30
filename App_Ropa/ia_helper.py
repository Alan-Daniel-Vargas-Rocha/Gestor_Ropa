# App_Ropa/ia_helper.py
import os
from groq import Groq
from .models import Producto
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Pon tu API KEY de Groq aquí (o mejor, en tus variables de entorno)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def consultar_inventario_con_ia(pregunta_usuario):
    # 1. Consultamos TODA la base de datos
    productos = Producto.objects.all()
    
    # 2. Armamos un texto con el contexto
    contexto = "Aquí está el inventario actual de la tienda:\n"
    for p in productos:
        contexto += f"- {p.cantidad} unidades de {p.nombre} (Tipo: {p.get_tipo_display()}, Talla: {p.talla}, Color: {p.color}, Precio: ${p.precio})\n"
    
    if not productos:
        contexto += "Actualmente la tienda está vacía.\n"

    # 3. Se lo enviamos a Groq
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                # 👇 SOLO UN BLOQUE DE SISTEMA, EL CORRECTO 👇
                {
                    "role": "system", 
                    "content": f"""Eres un asistente de inventario amigable.
Usa la siguiente información real para responder al usuario.

REGLAS ESTRICTAS DE FORMATO:
1. BAJO NINGUNA CIRCUNSTANCIA uses tablas de Markdown (nada de símbolos | o -).
2. Responde en texto natural, usando viñetas simples (ej. - Producto: X) si tienes que listar varios artículos.
3. Sé conciso, directo y amigable.

Inventario actual:
{contexto}"""
                },
                {
                    "role": "user", 
                    "content": pregunta_usuario
                }
            ],
            temperature=0.3,
        )
        
        return completion.choices[0].message.content
        
    except Exception as e:
        return f"Error al conectar con la IA: {str(e)}"