from langchain.tools import tool
from retriever import retriever
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()

TavilySearchTool=TavilySearch(
    max_results=5,
    topic="general",
    search_depth="basic",
    name="TavilySearchTool",
    description=(
        "Search the web for current or external information "
        "about Argo ocean data when the available documentation "
        "does not contain sufficient information."
    )
)

@tool
def VectorSearch(query: str) -> str :
    """Search the Core Argo documentation stored in the vector database.

    Args:
        query: Question about Argo documentation, measurement parameters,
               data formats, quality control procedures or profile structure.
    """
    results=retriever.invoke(query)
    return "\n\n".join([doc.page_content for doc in results])