from ollama import chat, generate
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')


messages = [
    {
        'role': 'user',
        'content': 'Які моральні принципи у Декстера Моргана?'
    }
]

response_chat = chat(
    model='gemma3',
    messages=messages
)

chat_answer = response_chat['message']['content']



prompt = 'Поясни що за кодекс Гарі на який посилається Декстер Морган?'

response_gen = generate(
    model='gemma3',
    prompt=prompt
)

gen_answer = response_gen['response']



img = Path(r"D:\minon.jpg").read_bytes()

response_img = chat(
    model='gemma3',
    messages=[
        {
            'role': 'user',
            'content': 'Describe what you see in this image in English',
            'images': [img],
        }
    ],
)

img_answer = response_img['message']['content']



with open(r"C:\Users\pavel\OneDrive\Рабочий стол\gemma3_all_result.txt", "w", encoding="utf-8") as f:
    f.write("=== GEMMA3: ЧАТ-БОТ ===\n")
    f.write("Користувач:\n" + messages[0]['content'] + "\n")
    f.write("Модель:\n" + chat_answer + "\n\n")

    f.write("=== GEMMA3: ГЕНЕРАЦІЯ ТЕКСТУ ===\n")
    f.write("Запит:\n" + prompt + "\n")
    f.write("Модель:\n" + gen_answer + "\n\n")

    f.write("=== GEMMA3: MULTIMODAL ===\n")
    f.write("Запит:\nDescribe what you see in this image in English\n")
    f.write("Модель:\n" + img_answer + "\n")

print("DONE")