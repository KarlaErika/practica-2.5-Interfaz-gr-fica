import tkinter as tk

def sumar():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        resultado.set(str(num1 + num2))
    except ValueError:
        resultado.set("Error")

def restar():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        resultado.set(str(num1 - num2))
    except ValueError:
        resultado.set("Error")

def multiplicar():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        resultado.set(str(num1 * num2))
    except ValueError:
        resultado.set("Error")

def dividir():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        if num2 != 0:
            resultado.set(str(num1 / num2))
        else:
            resultado.set("División por cero")
    except ValueError:
        resultado.set("Error")

# Ventana principal
ventana = tk.Tk()
ventana.title("Mi primera calculadora")
ventana.geometry("400x200")
ventana.configure(bg="light blue")

# Variables
resultado = tk.StringVar()

# Widgets
tk.Label(ventana, text="Primer número", bg="pink").place(x=10, y=20)
entrada1 = tk.Entry(ventana, bg="white")
entrada1.place(x=130, y=20)

tk.Label(ventana, text="Segundo número", bg="pink").place(x=10, y=50)
entrada2 = tk.Entry(ventana, bg="white")
entrada2.place(x=130, y=50)

tk.Button(ventana, text="Sumar", command=sumar).place(x=280, y=20)
tk.Button(ventana, text="Restar", command=restar).place(x=280, y=60)
tk.Button(ventana, text="Multiplicar", command=multiplicar).place(x=280, y=100)
tk.Button(ventana, text="Dividir", command=dividir).place(x=280, y=140)

tk.Label(ventana, text="Resultado", bg="cyan").place(x=10, y=90)
tk.Entry(ventana, textvariable=resultado, bg="white").place(x=130, y=90)

ventana.mainloop()
