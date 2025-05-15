import os
from langchain_community.chat_models import ChatOpenAI
from langchain.chains import ConversationChain

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def get_llm_response(prompt):
    llm = ChatOpenAI(model_name="gpt-4o-mini", api_key=OPENAI_API_KEY)

    conversation = ConversationChain(
        llm=llm
    )

    return conversation.run(prompt)