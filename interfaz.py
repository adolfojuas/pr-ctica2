import tkinter as tk
from tkinter import messagebox
import requests

API_URL = "http://localhost:5000"

root = tk.Tk()
root.title("Frontend Interactivo - Algoritmos")
root.geometry("950x700")

frame_menu = tk.Frame(root)
frame_menu.pack(expand=True, pady=20)

frame_input = tk.Frame(root)

def limpiar_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

def mostrar_menu():
    frame_input.pack_forget()
    frame_menu.pack(expand=True, pady=20)

def mostrar_input():
    frame_menu.pack_forget()
    frame_input.pack(expand=True)


# Validación de números

def validar_numero(P):
    """Permite números decimales, enteros y vacío (para borrar)."""
    if P == "" or P == "-" or P == ".":
        return True
    try:
        float(P)
        return True
    except ValueError:
        messagebox.showerror("Entrada inválida", "Solo se permiten números.")
        return False

vcmd = (root.register(validar_numero), "%P")


# Determinante

def ui_determinante():
    limpiar_frame(frame_input)
    mostrar_input()

    tk.Label(frame_input, text="Tamaño de la matriz (2-5):", font=("Arial", 12)).pack(pady=10)
    size_var = tk.IntVar(value=2)
    tk.Entry(frame_input, textvariable=size_var, width=10, font=("Arial", 12), justify="center",
             validate="key", validatecommand=vcmd).pack(pady=5)

    def crear_cuadricula():
        n = size_var.get()
        if n < 2 or n > 5:
            tk.Label(frame_input, text="Error: tamaño debe ser entre 2 y 5", fg="red").pack()
            return

        limpiar_frame(frame_input)
        tk.Label(frame_input, text=f"Ingrese matriz {n}x{n}", font=("Arial", 12)).pack(pady=10)

        entries = []
        grid_frame = tk.Frame(frame_input)
        grid_frame.pack(pady=10)

        for i in range(n):
            fila = []
            for j in range(n):
                e = tk.Entry(grid_frame, width=8, font=("Arial", 12), justify="center",
                             validate="key", validatecommand=vcmd)
                e.grid(row=i, column=j, padx=5, pady=5)
                fila.append(e)
            entries.append(fila)

        resultado_label = tk.Label(frame_input, text="Respuesta: ", font=("Arial", 12, "bold"))
        resultado_label.pack(pady=10)

        def calcular():
            try:
                matriz = [[float(entries[i][j].get()) for j in range(n)] for i in range(n)]
                resp = requests.post(f"{API_URL}/determinante", json={"matriz": matriz})
                data = resp.json()
                if "error" in data:
                    resultado_label.config(text=f"Respuesta: Error - {data['error']}")
                else:
                    resultado_label.config(text=f"Respuesta: Determinante = {data['determinante']}")
            except Exception as e:
                resultado_label.config(text=f"Respuesta: Error - {str(e)}")

        tk.Button(frame_input, text="Calcular Determinante", command=calcular).pack(pady=10)
        tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)

    tk.Button(frame_input, text="Crear matriz", command=crear_cuadricula).pack(pady=10)
    tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)


# Autovalores

def ui_autovalores():
    limpiar_frame(frame_input)
    mostrar_input()

    tk.Label(frame_input, text="Tamaño de la matriz cuadrada:", font=("Arial", 12)).pack(pady=10)
    size_var = tk.IntVar(value=2)
    tk.Entry(frame_input, textvariable=size_var, width=10, font=("Arial", 12), justify="center",
             validate="key", validatecommand=vcmd).pack(pady=5)

    def crear_cuadricula():
        n = size_var.get()
        if n < 2:
            tk.Label(frame_input, text="Error: matriz debe ser al menos 2x2", fg="red").pack()
            return

        limpiar_frame(frame_input)
        tk.Label(frame_input, text=f"Ingrese matriz {n}x{n}", font=("Arial", 12)).pack(pady=10)

        entries = []
        grid_frame = tk.Frame(frame_input)
        grid_frame.pack(pady=10)

        for i in range(n):
            fila = []
            for j in range(n):
                e = tk.Entry(grid_frame, width=8, font=("Arial", 12), justify="center",
                             validate="key", validatecommand=vcmd)
                e.grid(row=i, column=j, padx=5, pady=5)
                fila.append(e)
            entries.append(fila)

        resultado_label = tk.Label(frame_input, text="Respuesta: ", font=("Arial", 12, "bold"))
        resultado_label.pack(pady=10)

        def calcular():
            try:
                matriz = [[float(entries[i][j].get()) for j in range(n)] for i in range(n)]
                resp = requests.post(f"{API_URL}/autovalores", json={"matriz": matriz})
                data = resp.json()
                if "error" in data:
                    resultado_label.config(text=f"Respuesta: Error - {data['error']}")
                else:
                    vals = ", ".join(map(str, data["autovalores"]))
                    resultado_label.config(text=f"Respuesta: Autovalores = {vals}")
            except Exception as e:
                resultado_label.config(text=f"Respuesta: Error - {str(e)}")

        tk.Button(frame_input, text="Calcular Autovalores", command=calcular).pack(pady=10)
        tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)

    tk.Button(frame_input, text="Crear matriz", command=crear_cuadricula).pack(pady=10)
    tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)



# Conjuntos (Unión)

def ui_union_conjuntos():
    limpiar_frame(frame_input)
    mostrar_input()

    tk.Label(frame_input, text="Para cada conjunto ingreses los elementos separados por comas:", font=("Arial", 12)).pack(pady=10)
    a_var = tk.StringVar()
    b_var = tk.StringVar()
    tk.Entry(frame_input, textvariable=a_var, width=40, font=("Arial", 12)).pack(pady=5)
    tk.Entry(frame_input, textvariable=b_var, width=40, font=("Arial", 12)).pack(pady=5)

    resultado_label = tk.Label(frame_input, text="Respuesta: ", font=("Arial", 12, "bold"))
    resultado_label.pack(pady=10)

    def calcular():
        try: 
            A = [x.strip() for x in a_var.get().split(",") if x.strip()]
            B = [x.strip() for x in b_var.get().split(",") if x.strip()]
            for i, val in enumerate(A):
                if val.replace(".", "", 1).isdigit():
                    A[i] = float(val) if "." in val else int(val)
            for i, val in enumerate(B):
                if val.replace(".", "", 1).isdigit():
                    B[i] = float(val) if "." in val else int(val)

            resp = requests.post(f"{API_URL}/union", json={"A": A, "B": B})
            data = resp.json()
            if "error" in data:
                resultado_label.config(text=f"Respuesta: Error - {data['error']}")
            else:
                resultado_label.config(text=f"Respuesta: Unión = {data['union']}")
        except Exception as e:
            resultado_label.config(text=f"Respuesta: Error - {str(e)}")

    tk.Button(frame_input, text="Calcular Unión", command=calcular).pack(pady=10)
    tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)


# Conjuntos (Intersección)

def ui_interseccion_conjuntos():
    limpiar_frame(frame_input)
    mostrar_input()

    tk.Label(frame_input, text="Para cada conjunto ingreses los elementos separados por comas:", font=("Arial", 12)).pack(pady=10)
    a_var = tk.StringVar()
    b_var = tk.StringVar()
    tk.Entry(frame_input, textvariable=a_var, width=40, font=("Arial", 12)).pack(pady=5)
    tk.Entry(frame_input, textvariable=b_var, width=40, font=("Arial", 12)).pack(pady=5)

    resultado_label = tk.Label(frame_input, text="Respuesta: ", font=("Arial", 12, "bold"))
    resultado_label.pack(pady=10)

    def calcular():
        try:
            # Aceptar números y strings
            A = [x.strip() for x in a_var.get().split(",") if x.strip()]
            B = [x.strip() for x in b_var.get().split(",") if x.strip()]
            # Intentar convertir a número si es posible
            for i, val in enumerate(A):
                if val.replace(".", "", 1).isdigit():
                    A[i] = float(val) if "." in val else int(val)
            for i, val in enumerate(B):
                if val.replace(".", "", 1).isdigit():
                    B[i] = float(val) if "." in val else int(val)

            resp = requests.post(f"{API_URL}/interseccion", json={"A": A, "B": B})
            data = resp.json()
            if "error" in data:
                resultado_label.config(text=f"Respuesta: Error - {data['error']}")
            else:
                resultado_label.config(text=f"Respuesta: Intersección = {data['interseccion']}")
        except Exception as e:
            resultado_label.config(text=f"Respuesta: Error - {str(e)}")

    tk.Button(frame_input, text="Calcular Intersección", command=calcular).pack(pady=10)
    tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)



# MCD / MCM / Múltiplos

def ui_mcd():
    limpiar_frame(frame_input)
    mostrar_input()

    tk.Label(frame_input, text="Ingrese dos números:", font=("Arial", 12)).pack(pady=10)
    a_var = tk.StringVar()
    b_var = tk.StringVar()
    tk.Entry(frame_input, textvariable=a_var, width=15, font=("Arial", 12), justify="center",
             validate="key", validatecommand=vcmd).pack(pady=5)
    tk.Entry(frame_input, textvariable=b_var, width=15, font=("Arial", 12), justify="center",
             validate="key", validatecommand=vcmd).pack(pady=5)

    resultado_label = tk.Label(frame_input, text="Respuesta: ", font=("Arial", 12, "bold"))
    resultado_label.pack(pady=10)

    def calcular():
        try:
            a = int(a_var.get())
            b = int(b_var.get())
            resp = requests.post(f"{API_URL}/mcd", json={"a": a, "b": b})
            data = resp.json()
            resultado_label.config(text=f"Respuesta: MCD = {data['mcd']}")
        except Exception as e:
            resultado_label.config(text=f"Respuesta: Error - {str(e)}")

    tk.Button(frame_input, text="Calcular MCD", command=calcular).pack(pady=10)
    tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)

def ui_mcm():
    limpiar_frame(frame_input)
    mostrar_input()

    tk.Label(frame_input, text="Ingrese dos números:", font=("Arial", 12)).pack(pady=10)
    a_var = tk.StringVar()
    b_var = tk.StringVar()
    tk.Entry(frame_input, textvariable=a_var, width=15, font=("Arial", 12), justify="center",
             validate="key", validatecommand=vcmd).pack(pady=5)
    tk.Entry(frame_input, textvariable=b_var, width=15, font=("Arial", 12), justify="center",
             validate="key", validatecommand=vcmd).pack(pady=5)

    resultado_label = tk.Label(frame_input, text="Respuesta: ", font=("Arial", 12, "bold"))
    resultado_label.pack(pady=10)

    def calcular():
        try:
            a = int(a_var.get())
            b = int(b_var.get())
            resp = requests.post(f"{API_URL}/mcm", json={"a": a, "b": b})
            data = resp.json()
            resultado_label.config(text=f"Respuesta: MCM = {data['mcm']}")
        except Exception as e:
            resultado_label.config(text=f"Respuesta: Error - {str(e)}")

    tk.Button(frame_input, text="Calcular MCM", command=calcular).pack(pady=10)
    tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)

def ui_multiplo(algoritmo, nombre):
    limpiar_frame(frame_input)
    mostrar_input()

    tk.Label(frame_input, text=f"Ingrese número para verificar múltiplo de {nombre}:", font=("Arial", 12)).pack(pady=10)
    num_var = tk.StringVar()
    tk.Entry(frame_input, textvariable=num_var, width=20, font=("Arial", 12), justify="center",
             validate="key", validatecommand=vcmd).pack(pady=5)

    resultado_label = tk.Label(frame_input, text="Respuesta: ", font=("Arial", 12, "bold"))
    resultado_label.pack(pady=10)

    def calcular():
        try:
            n = int(num_var.get())
            resp = requests.post(f"{API_URL}/{algoritmo}", json={"n": n})
            data = resp.json()
            # El API devuelve True/False
            res = "Sí" if data[list(data.keys())[0]] else "No"
            resultado_label.config(text=f"Respuesta: {n} {res} es múltiplo de {nombre}")
        except Exception as e:
            resultado_label.config(text=f"Respuesta: Error - {str(e)}")

    tk.Button(frame_input, text=f"Verificar múltiplo de {nombre}", command=calcular).pack(pady=10)
    tk.Button(frame_input, text="Regresar al menú", command=mostrar_menu).pack(pady=5)

# ---------------------
# Menú principal
# ---------------------
tk.Label(frame_menu, text="Selecciona un Algoritmo", font=("Arial", 14, "bold")).pack(pady=10)

btns = [
    ("Determinante", ui_determinante),
    ("Autovalores", ui_autovalores),
    ("Conjuntos (Unión)", ui_union_conjuntos),
    ("Conjuntos (Intersección)", ui_interseccion_conjuntos),
    ("MCD", ui_mcd),
    ("MCM", ui_mcm),
    ("Múltiplo de 9", lambda: ui_multiplo("multiplo9", 9)),
    ("Múltiplo de 7", lambda: ui_multiplo("multiplo7", 7)),
    ("Múltiplo de 11", lambda: ui_multiplo("multiplo11", 11)),
    ("Múltiplo de 17", lambda: ui_multiplo("multiplo17", 17)),
]

for text, cmd in btns:
    tk.Button(frame_menu, text=text, width=30, height=2, command=cmd).pack(pady=5)


root.mainloop()

