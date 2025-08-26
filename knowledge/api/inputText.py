from fastapi import APIRouter, Query
from embeddings.index import saveToDatabase,get_similar_documents


router = APIRouter()

@router.get("/input_text")
async def input_text(str: str = Query(..., description="输入文本进行处理")):
    try:
        ids = saveToDatabase(str)
        return {"message": "Text processed successfully","result":ids}
    except Exception as e:
        # print(f"Error processing text: {e}")
        return {"error": e}


@router.get('/question/chunks')
async def question_chunks(query_text: str = Query(..., description="查询文本")):
    try:
        results = get_similar_documents(query_text=query_text)
        return {"message": "Query executed successfully", "results": results}
    except Exception as e:
        # print(f"Error executing query: {e}")
        return {"error": str(e)}