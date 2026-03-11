\# LLM Prompt Router



\## Overview



LLM Prompt Router is a backend application that classifies user queries and routes them to the appropriate prompt template before sending them to a Large Language Model (LLM).



The system uses \*\*FastAPI\*\* to expose an API and \*\*Google Gemini API\*\* to generate responses.



The main goal of this project is to demonstrate how user prompts can be \*\*classified and dynamically routed\*\* to improve response quality and organization.



---



\## Architecture



User Request → FastAPI API → Intent Classifier → Prompt Router → Gemini API → Response



---



\## Features



\* Intent classification for user queries

\* Prompt routing based on intent

\* Integration with Gemini LLM

\* Logging of requests and responses

\* REST API using FastAPI

\* Simple and modular architecture



---



\## Supported Intents



The system classifies prompts into the following categories:



\* \*\*code\*\* – Programming questions

\* \*\*data\*\* – Data analysis and statistics

\* \*\*writing\*\* – Content generation or editing

\* \*\*career\*\* – Career guidance

\* \*\*unclear\*\* – When the intent cannot be determined



---



\## Project Structure



```

llm-prompt-router

│

├── app

│   ├── main.py          # FastAPI entry point

│   ├── classifier.py    # Intent classification

│   ├── router.py        # Prompt routing logic

│   ├── prompts.py       # Prompt templates

│   └── logger.py        # Request logging

│

├── route\_log.jsonl      # Log file

├── requirements.txt

├── Dockerfile

└── README.md

```



---



\## Installation



Clone the repository:



```

git clone https://github.com/your-username/llm-prompt-router.git

cd llm-prompt-router

```



Install dependencies:



```

pip install -r requirements.txt

```



Set environment variable:



```

GEMINI\_API\_KEY=your\_api\_key

```



---



\## Running the Server



Start the FastAPI server:



```

uvicorn app.main:app --reload

```



API will run at:



```

http://127.0.0.1:8000

```



Swagger documentation:



```

http://127.0.0.1:8000/docs

```



---



\## Example Request



POST `/chat`



```

{

&nbsp; "message": "How do I sort a list in Python?"

}

```



Example Response



```

{

&nbsp; "intent": "code",

&nbsp; "confidence": 0.9,

&nbsp; "response": "Explanation about sorting in Python..."

}

```



---



\## Technologies Used



\* Python

\* FastAPI

\* Google Gemini API

\* JSON logging

\* Uvicorn



---



\## Future Improvements



\* Improve intent classification accuracy

\* Add more prompt categories

\* Implement caching

\* Add authentication

\* Deploy to cloud



---



\## Author



Satti Suma

B.Tech CSE (Data Science)

Graduating 2027



