from flask import Flask, render_template, jsonify, request, session
from src.helper import download_hugging_face_embeddings
from langchain_pinecone import PineconeVectorStore
from langchain_openai import ChatOpenAI
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from src.prompt import *
import os
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.schema import HumanMessage, AIMessage


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "KUZZHKJWKJHKJH&&%&%RRR26262")

load_dotenv()

PINECONE_API_KEY = os.environ.get('PINECONE_API_KEY')
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')

os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

embeddings = download_hugging_face_embeddings()

index_name = "medical-chatbot"
docsearch = PineconeVectorStore.from_existing_index(
    index_name=index_name,
    embedding=embeddings
)

retriever = docsearch.as_retriever(search_type="similarity", search_kwargs={"k": 3})
chatModel = ChatOpenAI(model="gpt-4o")


def get_session_memory():
    """Create memory from session chat history"""
    if "chat_history" not in session:
        session["chat_history"] = []
    
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )
    
    # Load chat history from session into memory
    for msg in session["chat_history"]:
        if msg["type"] == "human":
            memory.chat_memory.add_message(HumanMessage(content=msg["content"]))
        elif msg["type"] == "ai":
            memory.chat_memory.add_message(AIMessage(content=msg["content"]))
    
    return memory


def save_to_session(human_msg, ai_msg):
    """Save conversation to session"""
    if "chat_history" not in session:
        session["chat_history"] = []
    
    session["chat_history"].append({"type": "human", "content": human_msg})
    session["chat_history"].append({"type": "ai", "content": ai_msg})
    session.modified = True


@app.route("/")
def index():
    return render_template('template.html')


@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form["msg"]
    print(f"User input: {msg}")
    
    # Get memory for this session
    memory = get_session_memory()
    
    # Create chain with current memory
    rag_chain = ConversationalRetrievalChain.from_llm(
        llm=chatModel,
        retriever=retriever,
        memory=memory,
        chain_type="stuff",
        return_source_documents=False
    )
    
    # Get response
    response = rag_chain.invoke({"question": msg})
    answer = response["answer"]
    
    print(f"Response: {answer}")
    
    # Save to session
    save_to_session(msg, answer)
    
    return str(answer)


@app.route("/clear", methods=["POST"])
def clear_history():
    """Clear chat history for current session"""
    session["chat_history"] = []
    session.modified = True
    return jsonify({"status": "success", "message": "Chat history cleared"})


@app.route("/history", methods=["GET"])
def get_history():
    """Get chat history for current session"""
    history = session.get("chat_history", [])
    return jsonify({"history": history})


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080, debug=True)