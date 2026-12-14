import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from weather_service import get_current_weather, get_5day_forecast

load_dotenv()
# ----------------------------------------  TOOLS ---------------------------------------
# In LangChain, tools are regular Python functions wrapped with the @tool decorator that give your AI agent the ability to fetch live data or
# perform actions instead of guessing from its training memory.

# ---------------------------------------  LANGCHAIN -------------------------------------
# LangChain is an open-source framework for building applications powered by Large Language Models (LLMs)—it connects an AI model 
# (like GPT, Gemini, or Claude) to your own Python functions, external APIs, and data sources so the AI can take real actions rather than just chat.

@tool
def fetch_current_weather_tool(city: str) -> str:
    """Get the current temperature, humidity, wind, and weather conditions for a city."""
    data = get_current_weather(city)
    return str(data)


@tool
def fetch_forecast_tool(city: str) -> str:
    """Get the 5-day weather forecast and rain probability for a city."""
    data = get_5day_forecast(city)
    return str(data)


def ask_weather_agent(user_query: str, default_city: str) -> str:
    # llm = ChatGoogleGenerativeAI(model="gemini-4-hydrogen", max_retries=1)
    llm = ChatGroq(model="openai/gpt-oss-120b")
    tools = [fetch_current_weather_tool, fetch_forecast_tool]

    # setting agent's rules
    prompt = (
        "You are a helpful Weather & Lifestyle Assistant. "
        "Only answer questions related to weather, forecasts, climate, clothing, travel, or outdoor activities. "
        f"If the user does not specify a city, assume they mean {default_city}. "
        "Always fetch live weather or forecast data using your tools before answering. "
        "Give practical advice on clothing, travel, or outdoor activities like trekking."
    )

    agent = create_agent(model=llm, tools=tools, system_prompt=prompt) # Connects the three building blocks into a decision-making brain—the agent knows how to read the prompt, look at the user's question, and decide which tool to call
    
    try:
        result = agent.invoke({"messages": [{"role": "user", "content": user_query}]})
        content = result["messages"][-1].content
        if isinstance(content, list):
            return "".join(
                block["text"] for block in content if isinstance(block, dict) and "text" in block
            )
        return content
    except Exception as e:
        return f"The AI service is temporarily busy. Please try again in a few seconds. (Details: {e})"


