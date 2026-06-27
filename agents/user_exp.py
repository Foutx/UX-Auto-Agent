import os

from langchain_openai import ChatOpenAI

from langchain_core.messages import SystemMessage, HumanMessage


class UserExp():

    def __init__(self, prompt: str, openai_api_key: str = os.getenv("API_KEY"), 
                 model_name: str = 'gpt-5', 
                 openai_api_base: str = "https://apinet.cloud/v1",
                 temperature: float = 0.3,
                 timeout: int = 120):

        self.llm = ChatOpenAI(
            model=model_name,
            openai_api_key=openai_api_key,
            openai_api_base=openai_api_base,
            temperature=temperature,
            timeout=timeout,
        )

        self.prompt = prompt

    def get_feedback(self, describe: str):

        response = self.llm.invoke([SystemMessage(content=self.prompt),
                                    HumanMessage(content=f"Вот описание продукта: \n {describe}")])

        return response.content