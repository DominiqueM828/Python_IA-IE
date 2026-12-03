import os
import shutil #Para manipulação de arquivos e diretórios
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplinter
from langchain_chroma import Chroma 
from src.config import azure_embeddings
from langchain_core.tools import tool 

PASTA_PDFS = "pdfs"
DIRETORIO_DB = "chroma_db"

def processar_pdfs():
    #Verifica se a pasta de pdfs existe
    os.makedirs(PASTA_PDFS, exist_ok=True)

    if os.path.exists(DIRETORIO_DB):
        try: 
            shutil.rmtree(DIRETORIO_DB)
            print(f"Banco antigo em {DIRETORIO_DB} resetado para re-indexação.")
        except Exception as e:
            print(f"Aviso ao limpar o diretório: {e}")

    #Buscar todos os PDFs na pasta pdfs
    arquivos_pdf = [
        os.path.join(PASTA_PDFS, f) for f in os.listdir(PASTA_PDFS) if f.lower().endswith('.pdf')
        ]

    if not arquivos_pdf:
        print(f"Nenhum arquivo PDF restou na pasta. O banco vetorial está limpo.")
        return None

    textos_paginas = []
    metadados = []

    for caminho_pdf in arquivos_pdf:
        nome_arquivo = os.path.basename(caminho_pdf)
        print(f"Processando {nome_arquivo}...")
        leitor = PdfReader(caminho_pdf)
        for pagina in leitor.pages:
            texto_pagina = pagina.extract_text()
            if texto_pagina:
                texto_pagina.append(texto_pagina)
                metadados.append({"arquivo": nome_arquivo}) 

    if not textos_paginas:
        print("Nenhum texto válido foi extraído dos PDFs.")
        return None

    #Fatiamento do texto em chuncks 
    text_spliter = RecursiveCharacterTextSplinter(
        #Informações obrigatórias 
        chunk_size = 1000, #Tamanho de cada fatia por quantidade de caracteres.
        chunk_overlap = 200,#"Volta um passo para trás". Retorna uma quantidadde de caracteres e faz uma sobreposição do blocos. 'Interpolação'.
        length_function = len #Contagem. Conta o tamanho/quantidade de caracteres. 
    )
    docs = text_spliter.create_documents(textos_paginas, metadados=metadados) #Armazenamento das chuncks
    print(f"Total de {len(docs)} chuncks gerados.")

    #Criando os novos Embeddings (texto para números vetorias) e salvando no Banco vetorial.
    print("Gerando novos Embeddings no ChromaDB...")
    vectorestore = Chroma.from_documents(
        documents = docs,
        embedding = azure_embeddings,
        persist_directory = DIRETORIO_DB
    )
    print("Banco vetorial sincronizado com sucesso!")
    return vectorestore

    @tool("Consultar Base de Conhecimento PDF")
def consultar_base_conhecimento(query: str) -> str:
    """Útil para consultar informações presentes nos documentos PDF cadastrados."""
    if not os.path.exists(DIRETORIO_DB):
        return "Nenhum documento cadastrado na base de conhecimento no momento."

    vectorstore = Chroma(
        persist_directory=DIRETORIO_DB,
        embedding_function=azure_embeddings
    )

    resultados = vectorstore.similarity_search(query, k=3)

    if not resultados:
        return "Nenhuma informação relevante foi encontrada na base de conhecimento."

    return "\n\n---\n\n".join([doc.page_content for doc in resultados])


if __name__ == "__main__":
    processar_pdf()