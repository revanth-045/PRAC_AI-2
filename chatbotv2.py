from dotenv import load_dotenv
import os
from google import genai
from colorama import Fore, Style,init
import os


init()
load_dotenv()
client=genai.Client(api_key=os.getenv("GENAI_API_KEY"))
print("gemini AI Chatbot")
print("Type 'exit' to quit the chatbot.")

history=[]
while True:
    user_input=input(Fore.GREEN+"User: "+Style.RESET_ALL)
    if user_input.lower()=="clear":

        os.system("clear")
        continue

    if user_input.lower()=="exit" or user_input.lower()=="quit":
        print(" THANK U BYE,✌️ ")
        break
    try:
        history.append({"role":"user","content":user_input})

        prompt="\n".join([f"{item['role']}: {item['content']}" for item in history])

        print(Fore.CYAN + "\nAI : ", end="")

        full_response = ""

        response = client.models.generate_content_stream(
              model="gemini-2.5-flash",
                contents=prompt
        )

        for chunk in response:

            if chunk.text:
                print(chunk.text, end="", flush=True)
                full_response += chunk.text

            print()

            history.append(
                {"role": "assistant", "content": full_response}
            )

    except Exception as e:
        print(Fore.RED+"Error: "+str(e)+Style.RESET_ALL)