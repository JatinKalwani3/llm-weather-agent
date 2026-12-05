
from app.agent import ask_weather_agent


def test_weather_agent():

    question = "Tell me the current weather in Jaipur"

    print("\nUser Question:", question)

    response = ask_weather_agent(question)

    print("\nAI Agent Response:")
    print(response)


if __name__ == "__main__":
    test_weather_agent()
