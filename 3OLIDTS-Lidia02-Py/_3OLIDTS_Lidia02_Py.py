import tkinter as tk

# Funciones de los botones
def aceptar():
    nombre = tbNombre.get()
    print(f"Nombre ingresado: {nombre}")

def cancelar():
    ventana.destroy()

# Crear ventana
ventana = tk.Tk()
ventana.title("Práctica 02 Python")
ventana.geometry("520x480")
ventana.configure(bg="#f5f5f5")  # Fondo claro

# Etiqueta
lbNombre = tk.Label(ventana, text="Ingrese Nombre:", font=("Arial", 12), bg="#f5f5f5")
lbNombre.place(x=120, y=100)

# Caja de texto
tbNombre = tk.Entry(ventana, font=("Arial", 12))
tbNombre.place(x=120, y=160, width=200)

# Botones con color
btnAceptar = tk.Button(ventana, text="Aceptar", font=("Arial", 11, "bold"),
                       bg="pink", fg="black", command=aceptar)
btnAceptar.place(x=140, y=200, width=80)

btnCancelar = tk.Button(ventana, text="Cancelar", font=("Arial", 11, "bold"),
                        bg="pink", fg="black", command=cancelar)
btnCancelar.place(x=240, y=200, width=80)

ventana.mainloop()


