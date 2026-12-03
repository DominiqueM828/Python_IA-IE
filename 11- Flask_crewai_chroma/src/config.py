import os #Importa a biblioteca do sistema operacional
from dotenv import load_dotenv 
from crewai import LLM #Faz a conexão coom a IA
from langchain_openai import AzureOpenAIEmbeddings 
#Se conecta o Embedding da IA

load_dotenv() #Carrega as variáveis de ambiente do arquivo .env

#Configura o modelo LLM da Azure para o uso com o Crewai
azure_llm = LLM(
    model = f"azure/{os.getenv('AZURE_OPENAI_CHAT_DEPLOYMENT_NAME')}",
    api_key = os.getenv('AZURE_OPENAI_API_KEY'),
    base_url= os.getenv('AZURE_OPENAI_ENDPOINT'),
    api_version= os.getenv('AZURE_OPENAI_API_VERSION')
    )

#Configura o modelo de Embeddings da Azure OPENAI para o uso com a Crewai
azure_embeddings = AzureOpenAIEmbeddings(
    azure_deployment=os.getenv('AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT_NAME'),
    azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'),
    api_key=os.getenv('AZURE_OPENAI_API_KEY'),
    openai_api_version=os.getenv('AZURE_OPENAI_API_VERSION')
)

print("Conexão com AZURE OPENAI configurada com sucesso!")