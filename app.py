from google import genai
from google.genai import types
import time
import os
from dotenv import load_dotenv

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=GOOGLE_API_KEY)

file_search_store = client.file_search_stores.create(
    config={"display_name": "documentos-leis"}
)
print(f"Created store: {file_search_store.name}")
pdf_files = [
    "manual14133_de_licitacao_pregao_eletronico.pdf",
    "manual14133_dispensa_de_licitacao_eletronica_com_disputa.pdf"
]
#pdf_files = ["manual14133_de_licitacao_pregao_eletronico.pdf", "manual14133_dispensa_de_licitacao_eletronica_com_disputa.pdf"]

for pdf_file in pdf_files:
    operation = client.file_search_stores.upload_to_file_search_store(
        file=pdf_file,
        file_search_store_name=file_search_store.name,
        config={"display_name": pdf_file.replace(".pdf", "")},
    )

    # Wait for indexing to complete
    while not operation.done:
        time.sleep(3)
        operation = client.operations.get(operation)

    print(f"{pdf_file} indexed")
    query2 = "o que é um ETP?"

system_prompt = "Você é um especialista em na lei geral de licitações 14.133/2021."

response2 = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[
        types.Part(text=system_prompt),
        types.Part(text=query2)
    ],
    config=types.GenerateContentConfig(
        tools=[
            types.Tool(
                file_search=types.FileSearch(
                    file_search_store_names=[file_search_store.name]
                )
            )
        ]
    ),
)

print(response2.text)
print(f"File name: {file_search_store}")