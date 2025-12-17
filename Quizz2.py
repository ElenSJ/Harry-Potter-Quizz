import random
from Quizz import quiz
print("Vamos a poner a prueba tu conocimiento de Harry Potter \U0001FA84 \U00002728 \U0001F52E")
respuesta= input("¿Estás preparado? Presiona S para sí o N para no: ").strip().upper()
if respuesta == "S":
        print("🪄✨ Comenzamos, ¡Lumos! 🔮")
elif respuesta == "N":
        print("⏳ Tómate tu tiempo... la magia te espera 🌙")
else:
        print(" \U0001F480 \U0001F480  \U0001F480 AVADA KEDABRA \U0001F480  \U0001F480  \U0001F480")

def preguntar_10_aleatorias(quiz):
        n = min(10, len(quiz))
        seleccion = random.sample(quiz, n)
        correctas = 0

        for i, q in enumerate(seleccion, start=1):
                print(f"Pregunta {i}: {q['pregunta']}")

                # Mostrar opciones numeradas 0..N-1
                for idx, opt in enumerate(q['opciones']):
                        print(f"  {idx}. {opt}")

                # Pedir respuesta del usuario
                try:
                        respuesta = int(input("Tu respuesta (número): "))
                except ValueError:
                        respuesta = -1  # valor inválido

                # --- Resolver la respuesta correcta a partir de tu esquema ---
                # 1) Si viene como letra (A/B/C/D), convertir a índice 0..N-1
                letra = q.get('correcta_letra')
                texto_correcto = q.get('correcta_texto')

                # Mapa de letras a índice
                mapa_letras = {'A': 0, 'B': 1, 'C': 2, 'D': 3}

                if letra is not None:
                        letra = letra.strip().upper()
                        indice_correcto = mapa_letras.get(letra)
                else:
                        indice_correcto = None

                # Si no se proporcionó la letra, intentar deducir el índice a partir del texto
                if indice_correcto is None and texto_correcto is not None:
                        try:
                                indice_correcto = q['opciones'].index(texto_correcto)
                        except ValueError:
                                # El texto no coincide exactamente con ninguna opción
                                indice_correcto = None

                # Calcular el texto correcto de forma segura
                if indice_correcto is not None and 0 <= indice_correcto < len(q['opciones']):
                        texto_correcto_final = q['opciones'][indice_correcto]
                elif texto_correcto is not None:
                        texto_correcto_final = texto_correcto
                else:
                        texto_correcto_final = "(no definido)"

                # --- Comprobación de la respuesta del usuario ---
                es_correcta = (indice_correcto is not None and respuesta == indice_correcto)

                if es_correcta:
                        print("✅ Correcto\n")
                        correctas += 1
                else:
                        print(f"❌ Incorrecto. Respuesta correcta: {texto_correcto_final}\n")

        print(f"Has acertado {correctas} de {n}.\U0001FA84 \U00002728 \U0001F52E ")


if __name__ == "__main__":
        preguntar_10_aleatorias(quiz)

Exit = input ("Presiona Enter para salir del quizz")