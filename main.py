import asyncio
from typing import TypedDict

from langchain_openai import AzureChatOpenAI
from langfuse import get_client
from langfuse.langchain import CallbackHandler
from langgraph.constants import START
from langgraph.graph.state import StateGraph

langfuse = get_client()

handler = CallbackHandler()


class GraphState(TypedDict):
    input: str
    response: str


async def llm(
    state: GraphState,
):
    prompt = langfuse.get_prompt("test_prompt")

    llm = AzureChatOpenAI(model="gpt-4.1")
    response = await llm.ainvoke(prompt.get_langchain_prompt())

    return {"response": response.content}


builder = StateGraph(GraphState)
builder.add_node(llm)
builder.add_edge(START, "llm")
graph = builder.compile().with_config(config={"callbacks": [handler]})


async def main():
    result = await graph.ainvoke(
        {"input": "This is a test input"},
        config={
            "metadata": {
                "langfuse_tags": ["llm_graph"],
                "langfuse_user_id": "42",
                "id_test_meda": 1,
            },
        },
    )
    print(result)


if __name__ == "__main__":
    langfuse.auth_check()
    asyncio.run(main())
