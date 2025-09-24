from search import search_prompt
from dotenv import load_dotenv
import os

load_dotenv()

for k in ("OPENAI_API_KEY", "PGVECTOR_URL","PGVECTOR_COLLECTION"):
    if not os.getenv(k):
        raise RuntimeError(f"Environment variable {k} is not set")

def main(): 
    while True:
        user_input = input("User: ")
        result = search_prompt(user_input)

        if not result:
            print("Nenhum resultado encontrado.")
            return

        print(f"IA: {result}")

if __name__ == "__main__":
    main()