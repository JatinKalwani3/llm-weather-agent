# LLM Weather Agent

## 1. Project Overview

LLM Weather Agent is a Python-based AI application that provides real-time weather information for any specified city.

It uses a Large Language Model (LLM) through the OpenRouter API to understand user questions and decide when to retrieve weather information.

The application fetches live weather data using the OpenWeather API and generates natural-language responses.

This project implements AI agent tool calling directly in Python without using the LangChain framework.

Users can interact with the agent through a web interface built using HTML, CSS, JavaScript, and FastAPI.

## 2. Features

- Understands natural-language weather questions.
- Retrieves real-time weather information for any specified city.
- Uses LLM-based tool calling to decide when to fetch weather data.
- Displays temperature in Celsius.
- Displays weather conditions, humidity, and wind speed in km/h.
- Asks the user for a city if no city is provided.
- Handles invalid city names and API errors.
- Provides a web interface with Submit and Clear buttons.
- Implements AI agent functionality without LangChain.

## 3. Prerequisites

Before running the project, make sure you have the following:

| Requirement | Description |
|---|---|
| Python 3.12 or later | Programming language |
| pip | Python package installer |
| VS Code | Recommended code editor |
| OpenRouter API Key | To access the LLM |
| OpenWeather API Key | To retrieve live weather information |
| Internet connection | Required for API communication |

### API Keys

You need API keys from the following platforms:

- **OpenRouter:** https://openrouter.ai/
- **OpenWeather:** https://openweathermap.org/api

Both API keys are required to run the application.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend web framework |
| OpenRouter API | Access to Large Language Models |
| OpenWeather API | Real-time weather information |
| OpenAI Python SDK | Communication with OpenRouter |
| HTML | Web page structure |
| CSS | Web page styling |
| JavaScript | Frontend interactions |
| python-dotenv | Loading environment variables |
| Uvicorn | Running the FastAPI application |

## 5. APIs Used

### OpenRouter API

OpenRouter provides access to Large Language Models.

It is used to:
- Understand user questions.
- Identify the city mentioned in the question.
- Decide whether to call the weather tool.
- Generate natural-language responses.

### OpenWeather API

OpenWeather provides real-time weather information.

It is used to retrieve:
- City and country
- Temperature
- Weather conditions
- Humidity
- Wind speed

## 6. Project Structure

```text
llm-weather-agent/
│
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── agent.py
│   └── weather.py
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_agent.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### File Description

- `app.py` – Creates the FastAPI application and handles frontend requests.
- `agent.py` – Implements LLM integration and tool-calling logic.
- `weather.py` – Fetches weather information from OpenWeather.
- `index.html` – Provides the frontend interface.
- `test_agent.py` – Tests the AI agent through Python.
- `.env` – Stores API keys.
- `.env.example` – Provides an environment variable template.
- `.gitignore` – Excludes sensitive and unnecessary files.
- `requirements.txt` – Contains project dependencies.
- `README.md` – Documents the project.

## 7. Application Workflow

1. The user enters a weather-related question in the web interface.
2. The frontend sends the question to the FastAPI backend.
3. The backend passes the question to the AI agent.
4. The agent sends the question and available tool definition to the LLM through OpenRouter.
5. The LLM understands the question and decides whether to call the weather tool.
6. If a city is provided, the Python weather function calls the OpenWeather API.
7. OpenWeather returns the current weather information.
8. The weather data is sent back to the LLM.
9. The LLM generates a natural-language response.
10. The backend sends the response to the frontend.
11. The frontend displays the result to the user.

## 8. Application Flowchart

```mermaid
flowchart TD
    A[User enters weather question] --> B[Frontend]
    B --> C[FastAPI Backend]
    C --> D[AI Agent]
    D --> E[OpenRouter LLM]
    E --> F{City provided?}
    F -->|No| G[Ask user for city]
    F -->|Yes| H[LLM requests weather tool]
    H --> I[Python Weather Function]
    I --> J[OpenWeather API]
    J --> K[Return weather data]
    K --> L[Send data back to LLM]
    L --> M[Generate final response]
    M --> N[Display response]
    G --> N
```

## 9. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd llm-weather-agent
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the root project directory.

Add your API keys:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

Replace the placeholders with your actual API keys.

**Important:** Never upload your `.env` file to GitHub.

## 10. Run the Application

Make sure your virtual environment is activated.

Start the FastAPI server:

```bash
python -m uvicorn app.app:app --reload
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000
```

Enter a question such as:

```text
Tell me the current weather in Jaipur
```

The AI agent will retrieve and display the current weather information.

## 11. Run the Test

To test the AI agent directly from the terminal:

```bash
python -m tests.test_agent
```

Example question:

```text
Tell me the current weather in Jaipur
```

## 12. Error Handling

The application handles common scenarios:

- **Missing city:** The agent asks the user to provide a city.
- **Invalid city:** Returns an appropriate error message.
- **Missing API key:** Reports that the required API key is missing.
- **API connection failure:** Returns a connection error.

## 13. How Does It Work Without LangChain?

This project does not use LangChain.

Instead, it implements tool calling directly using the OpenAI Python SDK connected to OpenRouter.

The Python code:
- Defines the weather tool and its parameters.
- Sends the tool definition to the LLM.
- Receives and reads the LLM's tool-call request.
- Executes the corresponding Python function.
- Sends the tool result back to the LLM.
- Receives the final response from the LLM.

This provides a practical understanding of how an LLM-powered AI agent works internally.

## 14. Security

- Never upload your `.env` file to GitHub.
- Keep API keys private.
- Use `.gitignore` to exclude sensitive files.
- Do not share API keys in screenshots or public repositories.

---

## Project Information

- **Project Name:** LLM Weather Agent
- **Programming Language:** Python
- **LLM Provider:** OpenRouter
- **Weather Provider:** OpenWeather
- **Backend Framework:** FastAPI
- **Architecture:** LLM-based agent with custom Python tool calling
- **Framework:** Implemented without LangChain