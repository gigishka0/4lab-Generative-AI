from ollama import chat, generate

# ==== 1. ЧАТ-БОТ ====
messages = [
    {
        'role': 'user',
        'content': 'Які моральні принципи у Декстера Моргана?'
    }
]

response_chat = chat(
    model='llama3',
    messages=messages
)

chat_answer = response_chat['message']['content']


# ==== 2. ГЕНЕРАЦІЯ ТЕКСТУ ====
response_gen = generate(
    model='llama3',
    prompt='Поясни що за кодекс Гарі на який посилається Декстер Морган?'
)

gen_answer = response_gen['response']


# ==== 3. MULTIMODAL ====
image_path = r"C:\Users\pavel\OneDrive\Рабочий стол\minon.jpg"

response_img = chat(
    model='llama3',
    messages=[
        {
            'role': 'user',
            'content': 'Що зображено на цьому зображенні?',
            'images': [image_path],
        }
    ],
)

img_answer = response_img['message']['content']


# ==== ЗБЕРЕЖЕННЯ У ФАЙЛ ====
with open(r"C:\Users\pavel\OneDrive\Рабочий стол\llama3_all.txt", "w", encoding="utf-8") as f:
    f.write("=== ЧАТ-БОТ ===\n")
    f.write("Користувач:\n" + messages[0]['content'] + "\n")
    f.write("Модель:\n" + chat_answer + "\n\n")

    f.write("=== ГЕНЕРАЦІЯ ТЕКСТУ ===\n")
    f.write("Запит:\nПоясни що за кодекс Гарі на який посилається Декстер Морган?\n")
    f.write("Модель:\n" + gen_answer + "\n\n")

    f.write("=== MULTIMODAL ===\n")
    f.write("Запит:\nЩо зображено на цьому зображенні?\n")
    f.write("Модель:\n" + img_answer + "\n")

print("DONE")