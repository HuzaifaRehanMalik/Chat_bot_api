from fastapi import FastAPI
from agents import Agent, Runner
from agents_config import config
from dotenv import load_dotenv
from model import chatRequest
from openai.types.responses import ResponseTextDeltaEvent
from fastapi.responses import StreamingResponse

# chat bot api load
load_dotenv()
# fastapi configrationof app
app = FastAPI()
# Agent main chat bot 
My_agent = Agent(
    name="My_coding_buddy",
    instructions="You are an expert coder who helps me code"
)
# agent post method 
@app.post("/")
async def chatbot(request: chatRequest):

    async def chatbotReply():
        try:
            result = Runner.run_streamed(
                My_agent,
                input=request.message,
                run_config=config
            )

            async for event in result.stream_events():
                if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                    yield event.data.delta or ""

        except ValueError as e:
            yield f"Error: {str(e)}"

        except Exception:
            yield "Internal Server Error"

    return StreamingResponse(chatbotReply(), media_type="text/plain")

# a get method to test if api is working 
@app.get("/")
async def checkApi():
    return{'Message':"API working"}