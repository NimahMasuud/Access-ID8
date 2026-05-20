import os
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

load_dotenv()

search_client = SearchClient(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME"),
    credential=AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
)


def search_similar_ideas(embedding: list, top_k: int = 10) -> list:
    vector_query = VectorizedQuery(
        vector=embedding,
        k_nearest_neighbors=top_k,
        fields="embedding_stage1"
    )
    results = search_client.search(
        search_text=None,
        vector_queries=[vector_query],
        select=[
            "idea_id",
            "idea_title",
            "ideator_name",
            "group",
            "problem_statement",
            "solution",
            "idea_theme",
            "target_segment"
        ]
    )
    return list(results)


def search_within_pool(embedding: list, idea_ids: list) -> list:
    id_filter = " or ".join(
        [f"idea_id eq '{i}'" for i in idea_ids]
    )
    vector_query = VectorizedQuery(
        vector=embedding,
        k_nearest_neighbors=len(idea_ids),
        fields="embedding_stage2"
    )
    results = search_client.search(
        search_text=None,
        vector_queries=[vector_query],
        filter=id_filter,
        select=[
            "idea_id",
            "idea_title",
            "ideator_name",
            "group",
            "problem_statement",
            "solution",
            "idea_theme",
            "target_segment"
        ]
    )
    return list(results)


def index_idea(document: dict) -> bool:
    result = search_client.upload_documents(documents=[document])
    return result[0].succeeded