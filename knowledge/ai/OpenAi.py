import os
from openai import OpenAI  # 修正导入语句

class OpenAiKnowledge:
    _instance = None
    
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
        
    def __init__(self, key=None):
        if OpenAiKnowledge._instance is not None:
            raise Exception("This class is a singleton!")
        OpenAiKnowledge._instance = self
        
        self.key = key or os.environ.get("OPENAI_API_KEY")
        self.client = OpenAI(
            api_key=self.key or "sk-1a674578db984068b29cb330ab237da7",
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
        )

QWAi = OpenAiKnowledge.get_instance()