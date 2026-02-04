import requests
import customtkinter as ctk

# ---------------- CONFIGURACIÓN UI ----------------
ctk.set_appearance_mode("dark")  # dark / light
ctk.set_default_color_theme("blue")

# ---------------- LÓGICA API ----------------
def obtener_usuarios():
    url = "https://jsonplaceholder.typicode.com/users"
    respuesta = requests.get(url)

    if respuesta.status_code == 200:
        return respuesta.json()
    return []

usuarios = obtener_usuarios()

# ---------------- FUNCIONES ----------------
def mostrar_usuarios(lista):
    textbox.configure(state="normal")
    textbox.delete("1.0", "end")

    for u in lista:
        textbox.insert(
            "end",
            f"{u['name']}  |  {u['email']}\n"
        )

    textbox.configure(state="disabled")


def buscar():
    nombre = entry_nombre.get().lower()
    apellido = entry_apellido.get().lower()
    email = entry_email.get().lower()

    filtrados = []

    for u in usuarios:
        nombre_completo = u["name"].lower()
        correo = u["email"].lower()

        if (
            nombre in nombre_completo and
            apellido in nombre_completo and
            email in correo
        ):
            filtrados.append(u)

    mostrar_usuarios(filtrados)


def limpiar():
    entry_nombre.delete(0, "end")
    entry_apellido.delete(0, "end")
    entry_email.delete(0, "end")
    mostrar_usuarios(usuarios)

# ---------------- INTERFAZ ----------------
app = ctk.CTk()
app.title("Buscador de Usuarios - API REST")
app.geometry("650x500")

# Título
titulo = ctk.CTkLabel(
    app,
    text="Buscador de Usuarios",
    font=ctk.CTkFont(size=22, weight="bold")
)
titulo.pack(pady=10)

# Frame de búsqueda
frame_busqueda = ctk.CTkFrame(app)
frame_busqueda.pack(fill="x", padx=20, pady=10)

entry_nombre = ctk.CTkEntry(frame_busqueda, placeholder_text="Nombre")
entry_nombre.grid(row=0, column=0, padx=10, pady=10)

entry_apellido = ctk.CTkEntry(frame_busqueda, placeholder_text="Apellido")
entry_apellido.grid(row=0, column=1, padx=10, pady=10)

entry_email = ctk.CTkEntry(frame_busqueda, placeholder_text="Email")
entry_email.grid(row=0, column=2, padx=10, pady=10)

btn_buscar = ctk.CTkButton(frame_busqueda, text="Buscar", command=buscar)
btn_buscar.grid(row=1, column=0, padx=10, pady=10)

btn_limpiar = ctk.CTkButton(
    frame_busqueda,
    text="Limpiar",
    fg_color="gray",
    command=limpiar
)
btn_limpiar.grid(row=1, column=1, padx=10, pady=10)

# Listado
textbox = ctk.CTkTextbox(app, height=250)
textbox.pack(fill="both", expand=True, padx=20, pady=10)
textbox.configure(state="disabled")

# Mostrar todos al iniciar
mostrar_usuarios(usuarios)

app.mainloop()
