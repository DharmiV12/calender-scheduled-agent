from langchain_groq import ChatGroq
from langchain.agents import create_agent
from tools import tools
from dotenv import load_dotenv
from fastapi import HTTPException
from logger import logger

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-120b")

prompt = """
        You are a helpul assistant.

        You have below tool:
            - create event
            - get events
            - check availability
            - update event  

        - Based on query first decide which tool, you have to use
        - Perform acions based on tool description
        
        Response:
            - Give response with tool output and what tool return based on that give LLM response.
            - In response don't give day like - monday, sunday

        """

agent = create_agent(model=model, system_prompt=prompt, tools=tools)

def run_agent(query: str):

    try:

        logger.info("Run agent function called...")

        print(f"Run agent function called..., To run the agent\n")

        response = agent.invoke({"messages": [{"role": "user", "content": query}]})

        print(f"Response: {response}\n")

        result = response["messages"][-1].content

        print(f"Result is: {result}")

        logger.info("Run agent function gave response successfully")

        return result
    
    except Exception as e:
        print(f"Facing error in run the agnet, Error: {str(e)}\n")
        logger.exception("Facing error in run the agnet")
        return HTTPException(status_code=500, detail=f"Erro:{str(e)}")