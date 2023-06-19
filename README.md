# PDF-Reader

# AI PDF Reader

This is a Python script that utilizes Streamlit to create an AI-powered PDF reader. It allows you to upload PDF documents, have a conversation with the AI, and retrieve information from the documents.

## Dependencies

Make sure you have the following dependencies installed:

- streamlit
- dotenv
- PyPDF2
- langchain
- htmlTemplates

You can install them using pip:

```
pip install streamlit
pip install python-dotenv
pip install PyPDF2
pip install langchain
```

## Usage

1. Import the required modules:

```python
import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from langchain.text_splitter import CharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings, HuggingFaceInstructEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain
from langchain.llms import huggingface_hub
from htmlTemplates import css, bot_template, user_template
```

2. Define the functions:

```python
def get_pdf_text(pdf_docs):
    # Function to extract text from PDF documents
    pass

def get_text_chunk(text):
    # Function to split text into chunks
    pass

def get_vectorstore(text_chunks):
    # Function to create a vector store from text chunks
    pass
    
def get_conversation_chain(vectorstore):
    # Function to create a conversation chain
    pass

def handle_userinput(user_question):
    # Function to handle user input and generate AI response
    pass

def main():
    # Main function to run the Streamlit application
    pass
```

3. Implement the functions:

```python
def get_pdf_text(pdf_docs):
    text =""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunk(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    return chunks

def get_vectorstore(text_chunks):
    # embeddings = OpenAIEmbeddings()
    embeddings = HuggingFaceInstructEmbeddings(model_name="hkunlp/instructor-xl")
    vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vectorstore
    
def get_conversation_chain(vectorstore):
    llm = ChatOpenAI()
    #llm = huggingface_hub(repo_id="google/flan-t5-xxl", model_kwargs={"temperature":0.5, "max_length":512})
    memory = ConversationBufferMemory(memory_key='chat_history', return_messages=True)
    conversation_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(),
        memory=memory
    )
    return conversation_chain

def handle_userinput(user_question):
    response = st.session_state.conversation({'question': user_question})
    st.session_state.chat_history = response['chat_history']
    
    for i, message in enumerate(st.session_state.chat_history):
        if i % 2 == 0:
            st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
        else:
            st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)

def main():
    load_dotenv()
    st.set_page_config(page_title="AI PDF Reader
