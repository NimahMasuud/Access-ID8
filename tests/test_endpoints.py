import requests

BASE_URL = "http://localhost:8000"

DEFAULT_RUBRIC = [
    {
        "criterion": "Problem Clarity",
        "description": "Is the problem clearly defined and real?",
        "weight": 10
    },
    {
        "criterion": "Problem-Solution Fit",
        "description": "Is the solution clear and fits the problem?",
        "weight": 10
    },
    {
        "criterion": "Market Opportunity",
        "description": "How big is the opportunity?",
        "weight": 20
    },
    {
        "criterion": "Unique Selling Point",
        "description": (
            "What makes this idea unique versus "
            "existing competitors offerings?"
        ),
        "weight": 10
    },
    {
        "criterion": "Revenue Model",
        "description": "How will money be made? Is it realistic?",
        "weight": 20
    },
    {
        "criterion": "Scalability Potential",
        "description": "Can it scale?",
        "weight": 10
    },
    {
        "criterion": "Strategic Fit",
        "description": (
            "Does this strengthen Access and not "
            "cannibalize existing products?"
        ),
        "weight": 10
    },
    {
        "criterion": "Requirement Clarity",
        "description": "Is the demand clear and realistic?",
        "weight": 10
    }
]


def test_health():
    response = requests.get(f"{BASE_URL}/health")
    print("\n--- Health Check ---")
    print(response.json())


def test_similarity_check():
    payload = {
        "ideator_id": "user_001",
        "idea_title": "Mobile Wallet for SME Merchants",
        "idea_summary": (
            "A mobile payment solution that helps small "
            "businesses accept digital payments easily"
        ),
        "idea_theme": "Digital & Technology",
        "category": "New Product or Service"
    }
    response = requests.post(
        f"{BASE_URL}/api/ai/similarity-check",
        json=payload
    )
    print("\n--- Similarity Check ---")
    print(response.json())


def test_pre_score():
    payload = {
        "submission_id": "idea_test_001",
        "idea_title": "AI Customer Support Bot",
        "idea_theme": "Customer Experience",
        "idea_category": "New Platform",
        "idea_summary": (
            "An AI chatbot that handles customer queries "
            "24/7 and reduces call centre load"
        ),
        "problem_statement": (
            "Customers wait too long for support and "
            "call centre costs are very high"
        ),
        "solution": (
            "Deploy a GPT-powered chatbot integrated "
            "into the mobile app and website"
        ),
        "target_segment": "Retail banking customers",
        "distribution_channels": [
            "Digital Channels",
            "Partnerships"
        ],
        "go_to_market_strategy": (
            "Launch via mobile app with pilot in Lagos branches"
        ),
        "primary_value_drivers": [
            "Reduce Cost",
            "Improve Customer Experience"
        ],
        "monetisation_strategy": (
            "Cost savings from reduced call centre headcount"
        ),
        "estimated_roi": "120%",
        "obtainable_market_size": "500 Million USD",
        "estimated_budget": "USD 2 Million",
        "time_to_implement": "12 Months",
        "implementation_phases": "3",
        "expected_risks": (
            "Customer adoption resistance and "
            "regulatory approval delays"
        ),
        "rubric": DEFAULT_RUBRIC
    }
    response = requests.post(
        f"{BASE_URL}/api/ai/pre-score",
        json=payload
    )
    print("\n--- Pre Score ---")
    print(response.json())


def test_index_idea():
    payload = {
        "idea_id": "idea_test_999",
        "idea_title": "Blockchain Trade Finance",
        "idea_theme": "Digital & Technology",
        "idea_category": "New Platform",
        "idea_summary": (
            "Use blockchain to streamline trade finance "
            "and reduce document fraud"
        ),
        "problem_statement": (
            "Trade finance processes are slow and "
            "vulnerable to document fraud"
        ),
        "solution": (
            "A blockchain ledger shared between banks "
            "and trade partners for instant verification"
        ),
        "target_segment": "Large corporates and SME exporters",
        "go_to_market_strategy": (
            "Partner with top 10 corporate clients first"
        ),
        "revenue_model": "Transaction fees per trade verified",
        "ideator_name": "Test User",
        "group": "Corporate Banking",
        "status": "qualified",
        "pathway": "ideas_to_venture"
    }
    response = requests.post(
        f"{BASE_URL}/api/ai/index-idea",
        json=payload
    )
    print("\n--- Index Idea ---")
    print(response.json())


if __name__ == "__main__":
    test_health()
    test_similarity_check()
    test_pre_score()
    test_index_idea()