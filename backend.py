from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

def demo_chatbot():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        temperature=0,
        google_api_key="AIzaSyCUa02uw83K9aB0kvB_3dfwQwp5pm3PVFc"
    )

# Create memory with LLM embedded
def demo_memory():
    llm = demo_chatbot()
    memory = ConversationBufferMemory(llm=llm, max_token_limit=500)
    return memory

# Use passed-in memory (already with LLM) and return updated response
def demo_conversation(input_text, memory):
    llm_chain_data = demo_chatbot()
    conversation_chain = ConversationChain(llm=llm_chain_data, memory=memory, verbose=True)
    chat_reply = conversation_chain.predict(input=input_text)
    return chat_reply, memory  # returning updated memory explicitly

