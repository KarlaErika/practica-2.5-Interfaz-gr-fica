import tkinter as tk
from tkinter import messagebox

# Funciones de operaciones
def obtener_valores():
    try:
        num1 = float(entrada.get())
        return num1
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número válido.")
        return None

def operar(operador):
    try:
        expr = entrada.get()
        if operador == '=':
            resultado = eval(expr)
            resultado_var.set(str(resultado))
        elif operador == 'C':
            entrada.delete(0, tk.END)
            resultado_var.set("")
        else:
            entrada.insert(tk.END, operador)
    except ZeroDivisionError:
        messagebox.showerror("Error", "No puedes dividir entre cero.")
        resultado_var.set("Error")
    except Exception:
        messagebox.showerror("Operación inválida.")
        resultado_var.set("Error")

# Ventana principal
ventana = tk.Tk()
ventana.title("Calculadora Tkinter")
ventana.geometry("350x400")
ventana.configure(bg="lightblue")

resultado_var = tk.StringVar()
entrada = tk.Entry(ventana, font=("Arial", 18), width=22, borderwidth=2, relief="solid")
entrada.place(x=20, y=20)

tk.Label(ventana, text="Resultado:", bg="lightblue", font=("Arial", 12, "bold")).place(x=20, y=60)
tk.Label(ventana, textvariable=resultado_var, font=("Arial", 14), bg="white", width=22, relief="sunken").place(x=20, y=85)

# Botones de calculadora
botones = [
    ('7', 20, 130), ('8', 90, 130), ('9', 160, 130), ('/', 230, 130),
    ('4', 20, 180), ('5', 90, 180), ('6', 160, 180), ('*', 230, 180),
    ('1', 20, 230), ('2', 90, 230), ('3', 160, 230), ('-', 230, 230),
    ('0', 20, 280), ('.', 90, 280), ('=', 160, 280), ('+', 230, 280),
    ('C', 90, 330)
]

for (text, x, y) in botones:
    tk.Button(ventana, text=text, width=5, height=2, font=("Arial", 12), command=lambda t=text: operar(t)).place(x=x, y=y)

ventana.mainloop()
