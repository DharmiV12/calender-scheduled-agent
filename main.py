from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
from agents import run_agent
import logging

load_dotenv()

app = FastAPI()

logging.basicConfig(
        filename='claender.log', 
        filemode='a', 
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

@app.post('/query/')
def query_input(query: str):

    try:

        logging.info("Query input method called...")

        print("Query input method called...\n")

        print(f"Query: {query}\n")

        response = run_agent(query)

        logging.info("Agnet gave response successfully")

        return {"Response": response}
    
    except Exception as e:
        print(f"Facing error to get response of query, Error: {str(e)}\n")
        return HTTPException(status_code=500, detail=f"Erro:{str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)