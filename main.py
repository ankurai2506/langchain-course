# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate
# from langchain_openai import ChatOpenAI
#
#
#
# load_dotenv()
#
#
# def main():
#     print("Hello from langchain-course!")
#     information = """
#     Jehangir Ratanji Dadabhoy Tata (29 July 1904 – 29 November 1993) was a French born Indian industrialist, philanthropist, aviator and former chairman of Tata Group.
#
#     Born into the Tata family of India, he was the son of noted businessman Ratanji Dadabhoy Tata and his wife Suzanne Brière.
#     He is best known for being the founder of several industries under the Tata Group, including Tata Consultancy Services, Tata Motors, Titan Industries, Tata Salt, Voltas and Air India.
#     In 1982, he was awarded the French Legion of Honour and in 1955 and 1992, he received two of India's highest civilian awards: the Padma Vibhushan and the Bharat Ratna.
#     These honours were bestowed on him for his contributions to Indian industry.[1]
#
#     """
#
#     summary_template = """
#     given the information {information} about the person I want you to create:
#     1. a short summary
#     2. two interesting facts
#     """
#
#     summary_prompt_template = PromptTemplate(
#         input_variables=["information"], template=summary_template
#     )
#
#     llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
#     chain = summary_prompt_template | llm
#     response = chain.invoke(input={"information": information})
#
#     print(response.content )
#
# if __name__ == "__main__":
#     main()



from dotenv import load_dotenv

load_dotenv()

from langchain import hub
from langchain.agents import AgentExecutor
from langchain.agents.react.agent import create_react_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-4")
react_prompt = hub.pull("hwchase17/react")
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=react_prompt,
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
chain = agent_executor

def main():
    print("Hello langchain")
    result = chain.invoke(
        input={"input": "search for 3 job postings for an AI engineer using langchain in Amsterdam and list their results"},
    )
if __name__ == "__main__":
    main()

