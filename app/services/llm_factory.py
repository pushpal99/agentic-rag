from langchain_groq import ChatGroq

class LLMFactory:
    @staticmethod
    def groq():
        return ChatGroq(
            model="llama-3.3-70b-versatile"
        )