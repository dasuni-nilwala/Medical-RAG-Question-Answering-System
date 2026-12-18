\# Medical RAG Question Answering System



\## Course

Algorithms and Lab



\## Project Overview

The Medical RAG Question Answering System is an AI-based application that uses Retrieval-Augmented Generation (RAG) to answer medical-related questions.



The system retrieves relevant information from a collection of medical documents and uses a language model to generate context-based responses.



\## Technologies Used

\- Python

\- Streamlit

\- Retrieval-Augmented Generation (RAG)

\- ChromaDB

\- Sentence Transformers

\- Ollama

\- Llama 3.2



\## Models

\- Embedding Model: all-MiniLM-L6-v2

\- Language Model: llama3.2



\## Main Features

\- Interactive question-answering interface.

\- Medical information retrieval.

\- Context-based answer generation.

\- Medical document processing.

\- Vector database storage.



\## Project Structure



```text

medical\_rag\_system/

│

├── app.py

├── src/

│   ├── ingest.py

│   └── rag.py

│

├── data/

│   └── medical\_docs/

│       ├── common\_cold.txt

│       ├── diabetes.txt

│       └── hypertension.txt

│

├── .gitignore

└── README.md

```



\## How to Run



1\. Install Python and the required dependencies.

2\. Install Ollama.

3\. Download the Llama 3.2 model using Ollama.

4\. Run the application:



```bash

streamlit run app.py

```



\## Disclaimer

This project is developed for educational purposes. It is not a substitute for professional medical advice, diagnosis, or treatment.
## Application Screenshots

### Medical RAG Assistant Interface

![Application Interface](screenshots/app_interface.png)

### Medical Question Answering

![Diabetes Question and Answer](screenshots/diabetes_question.png)
