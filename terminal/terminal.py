import terminal.asciiart as art
import terminal.common as common
import db.preguntas as preguntas

def play_game():
    print(art.bienvenido)
    print(art.image)
    is_playing = common.get_user_bool("¿Quieres jugar?", "S", "N")
    while is_playing:
        numero_pregunta = 1
        print("¡Comenzando el juego!")
        quizz = preguntas.get_quizz(5)
        pregunta = quizz.get_next_question()

        while pregunta is not None:
            print(f"\nPregunta {numero_pregunta}:\n")
            user_answer = common.get_user_answer(pregunta)
            proxima_pregunta, result = quizz.submit_answer(user_answer)
            if result:
                print("¡Respuesta correcta!")
            else:
                print(f"Respuesta incorrecta. La respuesta correcta era: {pregunta.answer}")
            numero_pregunta += 1
            pregunta = proxima_pregunta
        
        print(f"\nJuego terminado. Tu puntuación final es: {quizz.score} de {len(quizz.questions)}")

        is_playing = common.get_user_bool("¿Quieres jugar de nuevo?", "S", "N")