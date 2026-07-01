from dotenv import load_dotenv
from langchain_groq import ChatGroq
from speech_to_text import listen
from text_to_speech import speak

# Load environment variables
load_dotenv()

# Initialize LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.6
)

# System Prompt
SYSTEM_PROMPT = """
You are a helpful AI voice assistant.

Keep answers short and conversational.
Avoid long lists.
Avoid reading code.
If the user asks for detailed explanations, keep them under 5 sentences unless they explicitly request more.
"""


def main():
    print("AI Voice Chatbot Started")
    print("Say 'exit' to stop the chatbot.")

    speak("Hello! I am your AI voice chatbot. How can I help you today?")

    while True:
        user_input = listen()

        if user_input is None:
            continue

        if user_input.lower() == "exit":
            print("Goodbye! Have a nice day.")
            speak("Goodbye! Have a nice day.")
            break

        try:
            prompt = f"""
{SYSTEM_PROMPT}

User: {user_input}
"""

            response = llm.invoke(prompt)

            # Clean response before speaking
            bot_response = response.content.replace("*", "").replace("`", "")

            print(f"\nBot: {bot_response}")

            speak(bot_response)

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()