import classes.question as question
def get_user_str(message:str) -> str:
    return input(f"{message}:\n").strip()

def get_user_bool(message:str, verdadero:str, falso:str) -> bool:
    while True:
        user_input = get_user_str(f"{message} ({verdadero}/{falso})").lower()
        if user_input == verdadero.lower():
            return True
        elif user_input == falso.lower():
            return False
        print("Opción no válida. Por favor, elige una opción válida.")

def get_user_int(message:str, min_value:int, max_value:int) -> int:
    while True:
        try:
            user_input = int(get_user_str(message))
            if min_value <= user_input <= max_value:
                return user_input
            else:
                print(f"Por favor, elige un número entre {min_value} y {max_value}.")
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número.")

def print_question(question: question.question):
    print(f"\nPregunta:\n{question.question}")
    for i, option in enumerate(question.get_options()):
        print(f"{i + 1}. {option}")

def get_user_answer(question: question.question) -> str:
    print(f"{question.question}\n")
    options = question.get_options()
    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")

    selected_option = get_user_int("Selecciona una opción (número)", 1, len(options)) - 1
    return options[selected_option]
