
import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from app.weather import get_weather

# Load API keys
load_dotenv()

# Connect to OpenRouter
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# LLM model
MODEL = "openrouter/free"


# Define weather tool
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather information for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city"
                    }
                },
                "required": ["city"]
            }
        }
    }
]


def ask_weather_agent(question: str):

    # Send user question to LLM
    messages = [
        {
            "role": "system",
            "content": (
                "You are a weather assistant. "
                "Understand the user's weather question. "
                "If the user asks for current weather, "
                "use the get_weather tool with the correct city. "
                "Never invent weather information. "
                "If no city is provided, ask the user for a city. "
                "Always display temperature in Celsius. "
                "Always display wind speed in km/h."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    try:
        # Ask LLM to decide whether to call the weather tool
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        assistant_message = response.choices[0].message

        # Check whether LLM requested a tool call
        if assistant_message.tool_calls:

            messages.append(
                assistant_message.model_dump(exclude_none=True)
            )

            for tool_call in assistant_message.tool_calls:

                if tool_call.function.name == "get_weather":

                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    city = arguments["city"]

                    # Execute Python weather function
                    weather_data = get_weather(city)

                    # Send weather result back to LLM
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(weather_data)
                    })

            # Ask LLM to generate final response
            final_response = client.chat.completions.create(
                model=MODEL,
                messages=messages
            )

            return final_response.choices[0].message.content

        # Return normal LLM response if no tool is requested
        return assistant_message.content

    except Exception as e:
        return f"Unable to process your request: {str(e)}"
