from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()


def main() -> None:
    print("Hello from langchain-course!")
    information = """
    teste de template e llm
    """
    sumary_template= """
    dadas as informações {information}:
    1 - resuma o que são as informações
    2 - conte uma piada de toc-toc
    """
    
    sumary_prompt_template = PromptTemplate(input_variables=["information"], template=sumary_template)

    # llm = ChatOpenAI(temperature=0, model="gpt-5")
    llm = ChatOllama(model="gemma3:270m", temperature=0, base_url="http://localhost:11434")

    chain = sumary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)
 
if __name__ == "__main__":
    main()
