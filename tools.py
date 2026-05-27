from langchain_core.tools import tool
import requests
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Duck Duck Go Search

from langchain_community.tools import DuckDuckGoSearchRun

search_tool = DuckDuckGoSearchRun()

results = search_tool.invoke("Formula 1 News")

# 2. Weather Data

@tool
def get_weather_data(city: str) ->str:
    """
    This function fetches the current weather data for a given city
    """
    url = f"http://api.weatherstack.com/current?access_key=fcaa74fdcee12695428c8c027a3cb9ec&query={city}"

    response = requests.get(url)

    return response.json()

# 3. Currency Convertor

from pydantic import BaseModel

class CurrencyInput(BaseModel):
    base_currency:str
    target_currency:str
    amount:float

@tool(args_schema=CurrencyInput)
def convert_currency(base_currency: str, target_currency: str, amount: float) -> str:
    """
    Converts an amount from base_currency to target_currency.
    First fetches the conversion rate, then multiplies.
    """
    url = f'https://v6.exchangerate-api.com/v6/3ff3481a6d6989b90e3bc8a7/pair/{base_currency}/{target_currency}'
    response = requests.get(url)
    data = response.json()
    rate = data["conversion_rate"]
    return f"1 {base_currency} = {rate} {target_currency}. {amount} {base_currency} = {amount * rate} {target_currency}"

# 4. Wikipedia Search

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

wikipedia = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper()
)

# 5. Calculator

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

from langchain_core.tools import Tool
from langchain_classic.chains import LLMMathChain 

llm_math = LLMMathChain.from_llm(llm)

calculator = Tool(
    name="Calculator",
    func=llm_math.run,
    description="Useful for math calculations"
)