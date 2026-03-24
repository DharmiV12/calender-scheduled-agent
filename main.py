from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from agents import run_agent
from logger import logger

load_dotenv()

app = FastAPI()

@app.post('/query/')
def query_input(query: str):

    try:

        logger.info("Query input method called...\n")

        print("Query input method called...\n")

        print(f"Query: {query}\n")

        response = run_agent(query)

        logger.info("Agnet gave response successfully\n")

        return {"Response": response}
    
    except Exception as e:
        print(f"Facing error to get response of query, Error: {str(e)}\n")
        logger.exception("Facing error to get response of query")
        return HTTPException(status_code=500, detail=f"Erro:{str(e)}")


@app.get('/health')
async def health():
    return JSONResponse({'status': 'ok'})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)