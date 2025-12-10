from tkinter import *
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib_venn import venn3
#----------
#variables
conj1 = None
conj2 = None
conj3 = None
# ventana
ventana = tk.Tk()
ventana.title("Diagramas de Venn")
ventana.geometry("800x400")
# Canvas
canvas = tk.Canvas(ventana, width=800, height=400, bg="lightblue", highlightthickness=0)
canvas.pack(fill=tk.BOTH, expand=True)
#      ventana.mainloop()
#Funciones
#limpiar ventana
def limpiarCanvas():
    canvas.delete("all")
#diagrama
def diagramaVenn3(a, b, c):
    diagrama= Figure(figsize=(4,4), dpi=80)
    ax= diagrama.add_subplot(111)
    #diagrama
    venn3(subsets=(a,b,1,c,1,1,1), 
          set_labels=("A","B","C"), ax=ax)
    #
    canvas_mlp = FigureCanvasTkAgg(diagrama, master=canvas)
    canvas_mlp.draw()
    canvas.create_window(550,200, window=canvas_mlp.get_tk_widget())
# canvas
def interfazVenn3():
    limpiarCanvas()
    #titulo
    canvas.create_text(400, 30, text="diagrama de Venn", font=("Arial", 15, "bold"))
    #Spinbox
    global spinA, spinB, spinC
    canvas.create_text(120,90, text="Primer Conjunto")
    spinA = tk.Spinbox(canvas, from_=1, to=50, width=5)
    canvas.create_window(200,90, window=spinA)
    #
    canvas.create_text(120,130, text="Segundo Conjunto")
    spinB = tk.Spinbox(canvas, from_=1, to=50, width=5)
    canvas.create_window(200,130, window=spinB)
    #
    canvas.create_text(120,170, text="Tercer Conjunto")
    spinC = tk.Spinbox(canvas, from_=1, to=50, width=5)
    canvas.create_window(200,170, window=spinC)
    #botones
    botonEjecutar = tk.Button(canvas, text="Ejecutar", width=12, command= actualizarVenn3)
    canvas.create_window(150, 230, window=botonEjecutar)
    #
    botonSalir = tk.Button(canvas, text="Salir", width=12, command= ventana.destroy)
    canvas.create_window(150, 270, window=botonSalir)
    #dibujar diagrama inicial de muestra
    diagramaVenn3(1,1,1)
#actualizar diagrama
def actualizarVenn3():
    a = int(spinA.get())
    b = int(spinB.get()) 
    c = int(spinC.get())
    limpiarCanvas()
    interfazVenn3()
    diagramaVenn3(a, b, c)

def principal():
    interfazVenn3()
    ventana.mainloop()
principal()