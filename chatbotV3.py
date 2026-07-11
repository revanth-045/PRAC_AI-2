from dotenv import load_dotenv
from google import genai
from colorama import Fore, Style, init
from rich.console import Console
import os

# -----------------------------
# Initialize Libraries
# -----------------------------
init(autoreset=True)
console = Console()

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

# api_key = os.getenv("GEMINI_API_KEY")

# client = genai.Client(api_key=api_key)
client=genai.Client(api_key=os.getenv("GENAI_API_KEY"))
# -----------------------------
# Store Conversation History
# -----------------------------
history = []

# -----------------------------
# Header
# -----------------------------
console.print("=" * 60, style="cyan")
console.print("[bold cyan]🤖 GEMINI AI TERMINAL CHATBOT[/bold cyan]")
console.print("[green]Commands:[/green]")
console.print("help   -> Show commands")
console.print("clear  -> Clear terminal")
console.print("exit   -> Quit chatbot")
console.print("=" * 60, style="cyan")


# =============================
# Main Loop
# =============================

while True:

    user_input = input(Fore.GREEN + "\n👤 You : " + Style.RESET_ALL)

    # -------------------------
    # Exit
    # -------------------------
    if user_input.lower() in ["exit", "quit"]:

        console.print("\n👋 Thanks for chatting!", style="yellow")
        break

    # -------------------------
    # Help
    # -------------------------
    if user_input.lower() == "help":

        console.print("\nAvailable Commands", style="bold blue")
        console.print("------------------")
        console.print("help  -> Show commands")
        console.print("clear -> Clear terminal")
        console.print("exit  -> Quit chatbot")
        continue

    # -------------------------
    # Clear Screen
    # -------------------------
    if user_input.lower() == "clear":

        os.system("clear")
        continue

    try:

        # -------------------------
        # Save User Message
        # -------------------------
        history.append({
            "role": "user",
            "content": user_input
        })

        # -------------------------
        # Build Prompt
        # -------------------------
        prompt = "\n".join(
            f"{item['role']}: {item['content']}"
            for item in history
        )

        console.print("\n🤖 AI is thinking...\n", style="yellow")

        full_response = ""

        # -------------------------
        # Streaming Response
        # -------------------------
        response = client.models.generate_content_stream(
            model="gemini-2.5-flash",
            contents=prompt
        )

        print(Fore.CYAN + "🤖 AI : ", end="")

        for chunk in response:

            if chunk.text:

                print(chunk.text, end="", flush=True)

                full_response += chunk.text

        print()

        # -------------------------
        # Save AI Response
        # -------------------------
        history.append({
            "role": "assistant",
            "content": full_response
        })

    except Exception as e:

        console.print(
            f"\n❌ Error : {e}",
            style="bold red"
        )