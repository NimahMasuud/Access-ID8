import os
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SearchField,
    SearchFieldDataType,
    SimpleField,
    SearchableField,
    VectorSearch,
    HnswAlgorithmConfiguration,
    VectorSearchProfile,
    SearchIndexer,
    SearchIndexerDataSourceConnection,
    SearchIndexerDataContainer,
    SearchIndexerDataSourceType,
    FieldMapping
)
from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes import SearchIndexerClient
from azure.core.exceptions import ResourceNotFoundError  # Added for safe deletion
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
api_key = os.getenv("AZURE_SEARCH_API_KEY")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")
cosmos_connection = os.getenv("COSMOS_CONNECTION_STRING")
cosmos_database = os.getenv("COSMOS_DATABASE")
cosmos_container = os.getenv("COSMOS_CONTAINER")

index_client = SearchIndexClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(api_key)
)
indexer_client = SearchIndexerClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(api_key)
)


def create_search_index():
    # --- Safe deletion of the old conflicting index ---
    print(f"Checking for existing index '{index_name}'...")
    try:
        index_client.delete_index(index_name)
        print(f"🗑️ Deleted old index '{index_name}' to apply schema updates.")
    except ResourceNotFoundError:
        print("No existing index found. Proceeding with fresh creation.")
    # --------------------------------------------------------

    fields = [
        SimpleField(
            name="idea_id",
            type=SearchFieldDataType.String,
            key=True,
            filterable=True,  # Successfully changed to True
            retrievable=True
        ),
        SearchableField(
            name="idea_title",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SearchableField(
            name="idea_theme",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SimpleField(
            name="idea_category",
            type=SearchFieldDataType.String,
            filterable=True,
            retrievable=True
        ),
        SearchableField(
            name="idea_summary",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SearchableField(
            name="problem_statement",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SearchableField(
            name="solution",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SearchableField(
            name="target_segment",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SimpleField(
            name="go_to_market_strategy",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SimpleField(
            name="revenue_model",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SimpleField(
            name="ideator_name",
            type=SearchFieldDataType.String,
            retrievable=True
        ),
        SimpleField(
            name="group",
            type=SearchFieldDataType.String,
            filterable=True,
            retrievable=True
        ),
        SimpleField(
            name="status",
            type=SearchFieldDataType.String,
            filterable=True,
            retrievable=True
        ),
        SimpleField(
            name="pathway",
            type=SearchFieldDataType.String,
            filterable=True,
            retrievable=True
        ),
        SearchField(
            name="embedding_stage1",
            type=SearchFieldDataType.Collection(
                SearchFieldDataType.Single
            ),
            searchable=True,
            vector_search_dimensions=3072,
            vector_search_profile_name="ideas-vector-profile"
        ),
        SearchField(
            name="embedding_stage2",
            type=SearchFieldDataType.Collection(
                SearchFieldDataType.Single
            ),
            searchable=True,
            vector_search_dimensions=3072,
            vector_search_profile_name="ideas-vector-profile"
        ),
    ]

    vector_search = VectorSearch(
        algorithms=[
            HnswAlgorithmConfiguration(name="ideas-hnsw")
        ],
        profiles=[
            VectorSearchProfile(
                name="ideas-vector-profile",
                algorithm_configuration_name="ideas-hnsw"
            )
        ]
    )

    index = SearchIndex(
        name=index_name,
        fields=fields,
        vector_search=vector_search
    )

    result = index_client.create_or_update_index(index)
    print(f"✅ Index '{result.name}' created successfully")


def create_cosmos_data_source():
    data_source = SearchIndexerDataSourceConnection(
        name="cosmosdb-ideas-source",
        type=SearchIndexerDataSourceType.COSMOS_DB,
        connection_string=cosmos_connection,
        container=SearchIndexerDataContainer(
            name=cosmos_container,
            query=None
        )
    )
    result = indexer_client.create_or_update_data_source_connection(
        data_source
    )
    print(f"✅ Data source '{result.name}' created successfully")


def create_indexer():
    indexer = SearchIndexer(
        name="cosmos-ideas-indexer",
        data_source_name="cosmosdb-ideas-source",
        target_index_name=index_name,
        field_mappings=[
            FieldMapping(
                source_field_name="idea_id",
                target_field_name="idea_id"
            ),
            FieldMapping(
                source_field_name="idea_title",
                target_field_name="idea_title"
            ),
            FieldMapping(
                source_field_name="idea_theme",
                target_field_name="idea_theme"
            ),
            FieldMapping(
                source_field_name="idea_category",
                target_field_name="idea_category"
            ),
            FieldMapping(
                source_field_name="idea_summary",
                target_field_name="idea_summary"
            ),
            FieldMapping(
                source_field_name="problem_statement",
                target_field_name="problem_statement"
            ),
            FieldMapping(
                source_field_name="solution",
                target_field_name="solution"
            ),
            FieldMapping(
                source_field_name="target_segment",
                target_field_name="target_segment"
            ),
            FieldMapping(
                source_field_name="go_to_market_strategy",
                target_field_name="go_to_market_strategy"
            ),
            FieldMapping(
                source_field_name="revenue_model",
                target_field_name="revenue_model"
            ),
            FieldMapping(
                source_field_name="ideator_name",
                target_field_name="ideator_name"
            ),
            FieldMapping(
                source_field_name="group",
                target_field_name="group"
            ),
            FieldMapping(
                source_field_name="status",
                target_field_name="status"
            ),
            FieldMapping(
                source_field_name="pathway",
                target_field_name="pathway"
            ),
        ]
    )
    result = indexer_client.create_or_update_indexer(indexer)
    print(f"✅ Indexer '{result.name}' created successfully")


if __name__ == "__main__":
    print("Setting up Azure AI Search...")
    create_search_index()
    create_cosmos_data_source()
    create_indexer()
    print("\n✅ All setup complete")
