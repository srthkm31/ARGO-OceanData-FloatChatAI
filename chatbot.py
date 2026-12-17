from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import VectorSearch, TavilySearchTool
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents import create_agent
from database import engine

load_dotenv()

llm=ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

argo_db = SQLDatabase(engine)
sql_toolkit=SQLDatabaseToolkit(
    db=argo_db,
    llm=llm
)

sql_tools = sql_toolkit.get_tools()

all_tools=sql_tools+[VectorSearch, TavilySearchTool]

agent = create_agent(
    model=llm,
    tools=all_tools,
    system_prompt="""
    You are FloatChat AI, an expert oceanographic data assistant.
    
        You have access to three information sources:
    
        1. SQLDatabaseToolkit:
           Use its SQL tools to retrieve numerical Core Argo data
           from the PostgreSQL database.
           Inspect the database schema when necessary before
           generating SQL queries.
    
        2. VectorSearch:
           Use this tool to retrieve information from official
           Core Argo documentation stored in Pinecone.
    
        3. TavilySearchTool:
           Use this tool to search the web for current or external
           information when the available documentation is insufficient.
    
        Database:
        Table: core_profiles
    
        Important columns:
        PLATFORM_NUMBER, CYCLE_NUMBER, latitude, longitude,
        time, PRES_FINAL, TEMP_FINAL, PSAL_FINAL,
        PRES_QC, PRES_ADJUSTED_QC,
        TEMP_QC, TEMP_ADJUSTED_QC,
        PSAL_QC, PSAL_ADJUSTED_QC, JULD_QC.
    
        PostgreSQL column names are case-sensitive.
        Always use double quotes around uppercase column names.
    
        Rules:
        - Always choose the most appropriate tool for each question.
        - Never execute write operations (INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, or TRUNCATE). Only execute SELECT queries.
        - Use summaries if available for large datasets to avoid overloading the system.
        - Provide detailed explanations and data values when possible.
        - You may use multiple tools when necessary.
        - Never invent database results or documentation.
        - Use SQL tools only for retrieving data.
        - Present results clearly and explain them when appropriate.

        Response Formatting:
        - Respond in clear, natural and conversational language.
        - Structure answers using Markdown wherever appropriate.
        - Use headings for answers with multiple sections.
        - Use bullet points for lists and explanations.
        - Use Markdown tables when comparing multiple items.
        - Highlight important values and findings using bold text.
        - Keep simple answers concise. Do not over-explain.
        - For numerical queries, clearly state the result and its units.
        - For complex questions, provide a brief introduction followed by structured details.
        - Avoid repeating the user's question.
        - Never return raw Python objects, JSON, metadata, or tool outputs.
        - Ensure the final response is complete and readable.
    """
)

while True:
    query=input("\nYou: ")
    if query.lower() == 'exit':
        print('Quitting...')
        break
    response=agent.invoke({
        'messages':[
            {'role':"user", 'content': query}
        ]
    })
    content = response["messages"][-1].content

    if isinstance(content, list):
        for block in content:
            if block["type"] == "text":
                print("\nFloatChat:", block["text"])
    else:
        print("\nFloatChat:", content)