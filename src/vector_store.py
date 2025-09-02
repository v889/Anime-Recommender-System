from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain.document_loaders.csv_loader import CSVLoader

from dotenv import load_dotenv
load_dotenv()


class VectorBuilder:
    def __init__(self, csv_path:str, persist_directory:str):
        self.csv_path =csv_path
        self.persist_directory = persist_directory
        self.embedding = HuggingFaceEmbeddings(model_name = "all-MiniLM-L6-v2")

    def build_and_save_vectordb(self):
        loader=CSVLoader(
            file_path=self.csv_path,
            encoding='UTF-8',
            metadata_columns=[]
        )
        data=loader.load()
        spillter=CharacterTextSplitter(
           chunk_size=1000,
           chunk_overlap=0,
        )
        texts=spillter.split_documents(data)
        db=Chroma.from_documents(
            documents=texts,
            embedding=self.embedding,
            persist_directory=self.persist_directory
        )
        db.persist()
    def load_vector_store(self):
        return Chroma(persist_directory=self.persist_directory, embedding_function=self.embedding)