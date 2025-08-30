import random
import classes.question as question
import classes.quizz as quizz

preguntas = [
  ("¿Cuál es la capital de Francia?", "París", ["Berlín", "Madrid", "Lisboa"]),
  ("¿Cuál es la capital de España?", "Madrid", ["Berlín", "París", "Lisboa"]),
  ("¿Cuál es la capital de Alemania?", "Berlín", ["París", "Madrid", "Lisboa"]),
  ("¿Cuál es la capital de Portugal?", "Lisboa", ["Berlín", "París", "Madrid"]),
  ("¿Cuál es la capital de Italia?", "Roma", ["Berlín", "París", "Madrid"]),
  ("¿Cuál es la capital de Reino Unido?", "Londres", ["Berlín", "París", "Madrid"]),
  ("Para la elaboración del vino ¿Qué fruta se usa?", "Uva", ["Manzana", "Limón", "Pera"]),
  ("Para la elaboración de la sidra ¿Qué fruta se usa?", "Manzana", ["Uva", "Limón", "Pera"]),
  ("Para la elaboración del tepache ¿Qué fruta se usa?", "Piña", ["Uva", "Manzana", "Pera"]),
  ("Para la elaboración de la cerveza ¿Cuál es el cereal más usado?", "Cebada", ["Arroz", "Centeno", "Maíz"]),
  ("¿Cuál es el país conocido por el tango?", "Argentina", ["Brasil", "Venezuela", "Chile"]),
  ("¿Cuál es el país famoso por la samba?", "Brasil", ["Argentina", "Cuba", "Chile"]),
  ("¿Cuál es el país famoso por el mariachi?", "México", ["Argentina", "Brasil", "Japon"]),
  ("¿Cuál es el país famoso por el flamenco?", "España", ["Argentina", "Brasil", "México"])
]

def get_questions(num_questions: int):
    preguntas_sample = preguntas.copy()
    random.shuffle(preguntas_sample)
    muestra = preguntas_sample[:num_questions]
    return [question.question(*pregunta) for pregunta in muestra]


def get_quizz(num_questions: int):
    preguntas = get_questions(num_questions)
    return quizz.quizz(preguntas)