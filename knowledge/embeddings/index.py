import chromadb
from langchain.text_splitter import RecursiveCharacterTextSplitter
from ai.OpenAi import QWAi
import hashlib
import os
from http import HTTPStatus
import dashscope

PERSISTENCE_DIRECTORY = os.path.join(os.path.dirname(__file__), "../chroma_db")

def get_chroma_client():
    os.makedirs(PERSISTENCE_DIRECTORY, exist_ok=True) 
    return chromadb.PersistentClient(path=PERSISTENCE_DIRECTORY)


def saveToDatabase(text):
    chunks = documentSplit(text)
    for chunk in chunks:
        embedding = completion(chunk)
        embedding2Database(embedding, chunk)
    

def completion(input_text):
    return QWAi.client.embeddings.create(
        model="text-embedding-v4",
        input=input_text,
        dimensions=1024,
        encoding_format="float"
    )

def embedding2Database(embedding,text):
    client = get_chroma_client()
    try:
        collection = client.get_collection("knowledge_embeddings")
    except:
        collection = client.create_collection("knowledge_embeddings")
    embedding_vector = list(embedding.data[0].embedding)
    doc_id = hashlib.md5(text.encode()).hexdigest()
    
    collection.add(
        ids=[doc_id],
        embeddings=[embedding_vector],
        metadatas=[{"text": text}],
        documents=[text]
    )
    return doc_id
    
    
def documentSplit(text, chunk_size=300, chunk_overlap=200):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len
    )
    return text_splitter.split_text(text)

def saveToDatabase(text):
    chunks = documentSplit(text)
    saved_ids = []
    index = 0
    
    for chunk in chunks:
        index += 1
        print(f"{index}", chunk)
        embedding = completion(chunk)
        doc_id = embedding2Database(embedding, chunk)
        saved_ids.append(doc_id)
    return saved_ids



def re_rank_documents(query_text,documents):
    """
    使用重排模型 对接口进行重排
    """
    resp = dashscope.TextReRank.call(
        model="gte-rerank-v2",
        query=query_text,
        documents = documents,
        top_n=10,
        return_documents=True
    )
    if resp.status_code == HTTPStatus.OK:
        return resp.output.results
    else:
        raise Exception(f"Re-ranking failed: {resp.status_code} - {resp.error_message}")


def generate_content(documents,question):
    """
    生成内容
    """
    print("documents>>",documents)
    chunks = [doc['document']['text'] for doc in documents]
    newline = '\n'
    prompt = f"""

    用户问题: {question}

    相关片段:
    {newline.join(chunks)}

    请基于上述内容作答，不要编造信息。"""
    
    messages = [
        {"role": "system", "content": "你是一位知识助手，擅长回答用户的问题。"},
        {"role": "user", "content": prompt}
    ]
    try:
        # 使用大模型生成响应
        responses = QWAi.client.chat.completions.create(
            model="qwen-plus",
            messages = messages,
            temperature=0.01,
            top_p=0.95,
            stream=False,
        )
        
        return responses.choices[0].message.content
    except Exception as e:
        print(f"大模型生成过程中发生错误: {e}")
        return None
    
    




def get_similar_documents(query_text, limit=4):
    """
    获取与查询文本相似的文档
    
    Args:
        query_text: 查询文本
        limit: 返回的最大结果数
    
    Returns:
        相似文档的列表
    """
    client = get_chroma_client()
    try:
        collection = client.get_collection("knowledge_embeddings")
        
        # 生成查询文本的嵌入向量
        query_embedding = completion(query_text)
        query_vector = query_embedding.data[0].embedding
        
        # 使用向量搜索相似内容
        results = collection.query(
            query_embeddings=[query_vector],
            n_results=limit,
            include=["documents", "metadatas", "distances"]
        )
        
        
        documents = re_rank_documents(query_text, results['documents'][0])
        generateContent = generate_content(documents,query_text)
        return generateContent
    except Exception as e:
        return {"error": f"Failed to query database: {str(e)}"}




