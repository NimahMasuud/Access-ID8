import os
from azure.cosmos import CosmosClient, PartitionKey, exceptions
from dotenv import load_dotenv

load_dotenv()

COSMOS_ENDPOINT = os.getenv("COSMOS_ENDPOINT")
COSMOS_KEY = os.getenv("COSMOS_KEY")
COSMOS_DATABASE = os.getenv("COSMOS_DATABASE")
COSMOS_CONTAINER = os.getenv("COSMOS_CONTAINER")

client = CosmosClient(COSMOS_ENDPOINT, credential=COSMOS_KEY)
database = client.get_database_client(COSMOS_DATABASE)
container = database.get_container_client(COSMOS_CONTAINER)


def save_idea(idea: dict) -> bool:
    try:
        container.upsert_item(idea)
        return True
    except exceptions.CosmosHttpResponseError as e:
        print(f"Cosmos DB error: {e}")
        return False


def get_idea_by_id(idea_id: str) -> dict:
    try:
        return container.read_item(
            item=idea_id,
            partition_key=idea_id
        )
    except exceptions.CosmosResourceNotFoundError:
        return None


def get_all_ideas() -> list:
    try:
        items = list(container.read_all_items())
        return items
    except exceptions.CosmosHttpResponseError as e:
        print(f"Cosmos DB error: {e}")
        return []


def delete_idea(idea_id: str) -> bool:
    try:
        container.delete_item(
            item=idea_id,
            partition_key=idea_id
        )
        return True
    except exceptions.CosmosResourceNotFoundError:
        return False