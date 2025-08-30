import tkinter as tk
from db.preguntas import get_quizz
import classes.quizz as quizz_class
import classes.question as question_class

quizz : quizz_class.quizz
index : int = 0
botones_opciones : list[tk.Button] = []
root: tk.Tk
pregunta : question_class.question | None = None

def start_game():
    global aceptar_button, cancelar_button, iniciar_label, quizz
    aceptar_button.config(text="Iniciar", command=mostrar_pregunta)
    cancelar_button.destroy()
    quizz = get_quizz(5)
    mensaje = f"Jugaras un quiz de {len(quizz.questions)} preguntas."
    iniciar_label.config(text=mensaje)
    print("Iniciando el juego...")

def mostrar_pregunta():
    global quizz, index, botones_opciones, pregunta
    aceptar_button.destroy()
    if pregunta is None:
        pregunta = quizz.get_next_question()
    
    iniciar_label.config(text=pregunta.question)
    opciones = pregunta.get_options()
    for i, opcion in enumerate(opciones):
        boton = tk.Button(root, text=opcion, command=lambda i=i: verificar_respuesta(i))
        boton.pack()
        botones_opciones.append(boton)

def verificar_respuesta(opcion: int):
    global quizz, index, botones_opciones, pregunta
    respuesta = botones_opciones[opcion].cget("text")
    nueva_pregunta, resultado = quizz.submit_answer(respuesta)

    for boton in botones_opciones:
        boton.destroy()
    
    botones_opciones.clear()

    resultado_texto = "¡Respuesta Correcta!"
    if not resultado:
        resultado_texto = f"Respuesta Incorrecta. La respuesta correcta era: {pregunta.answer}"
    iniciar_label.config(text=resultado_texto)
    
    global aceptar_button
    aceptar_button = tk.Button(root, text="Ok", font=("Arial", 12), bg="green", fg="white", padx=10, pady=5)
    aceptar_button.config(command=mostrar_pregunta if nueva_pregunta is not None else mostrar_resultado)
    aceptar_button.pack()

    pregunta = nueva_pregunta

def mostrar_resultado():
    global quizz
    resultado_texto = f"Juego terminado. Tu puntuación final es: {quizz.score} de {len(quizz.questions)}\n"
    iniciar_label.config(text=resultado_texto)
    
    global aceptar_button, cancelar_button
    aceptar_button.config(command=lambda m="¿Quieres jugar de nuevo?": limpiar(m))

def limpiar(mensaje: str):
    global aceptar_button, cancelar_button, iniciar_label, quizz
    aceptar_button.destroy()
    cancelar_button.destroy()
    iniciar_label.destroy()
    quizz = None
    inicio(mensaje)

def inicio(mensaje: str = "¿Quieres jugar?"):
    print("Inicio del juego")
    global iniciar_label, root
    iniciar_label = tk.Label(root, text=mensaje, font=("Arial", 12), fg="black", padx=10, pady=5)
    iniciar_label.pack()

    global aceptar_button
    aceptar_button = tk.Button(root, text="Si", font=("Arial", 12), bg="green", fg="white", padx=10, pady=5)
    aceptar_button.config(command=start_game)
    aceptar_button.pack()

    global cancelar_button
    cancelar_button = tk.Button(root, text="No", font=("Arial", 12), bg="red", fg="white", padx=10, pady=5)
    cancelar_button.config(command=root.quit)
    cancelar_button.pack()


def show_gui():
    global root
    root = tk.Tk()
    label = tk.Label(root, text="Hello, Py_Quizz!")
    label.pack()

    root.geometry("400x200+300+300")
    root.resizable(False, False)
    root.title("Py_Quizz")

    inicio()
    root.mainloop()

