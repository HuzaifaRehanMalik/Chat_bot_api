from agents import OpenAIChatCompletionsModel, AsyncOpenAI, RunConfig
from dotenv import load_dotenv
import os
load_dotenv()

gemini_api_key = os.environ["GEMINI_API_KEY"]

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
external_model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)
config = RunConfig(
    model= external_model,
    model_provider= external_client,
    tracing_disabled= True
)
