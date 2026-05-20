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
        "description": "What makes this idea unique versus existing competitors offerings?",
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
        "description": "Does this strengthen Access and not cannibalize existing products?",
        "weight": 10
    },
    {
        "criterion": "Requirement Clarity",
        "description": "Is the demand clear and realistic?",
        "weight": 10
    }
]


def run_test(name, func):
    try:
        func()
        print(f"✅ PASSED: {name}")
    except AssertionError as e:
        print(f"❌ FAILED: {name} — {e}")
    except Exception as e:
        print(f"💥 ERROR: {name} — {e}")


def test_health():
    r = requests.get(f"{BASE_URL}/health")
    assert r.status_code == 200
    assert r.json()["status"] == "running"


# =====================================================================
# MATRIX RANGE 1: 80% - 100% Unique (Slightly Similar)
# =====================================================================
def test_range_1_highly_unique():
    """Triggers the 80-100% bucket by sending a totally unrelated concept."""
    payload = {
        "ideator_id": "range_001",
        "idea_title": "Deep Sea Marine Algae Harvesting Submersible Drone Array",
        "idea_summary": "An automated underwater drone fleet designed to sustainably harvest deep-sea kelp beds for alternative bio-fuel processing matrix infrastructure.",
        "idea_theme": "Wild Card",
        "category": "New Venture"
    }
    r = requests.post(f"{BASE_URL}/api/ai/similarity-check", json=payload)
    assert r.status_code == 200
    data = r.json()
    
    print("\n📊 --- RANGE 1 SYSTEM DIAGNOSTICS ---")
    print(f"   💡 Calculated Score: {data['uniqueness_score']}% Unique")
    print(f"   📁 UI Similarity Case: {data['similarity_case']}")
    print(f"   🎯 App Decision Options: {data['decision_options']}")
    
    assert "uniqueness_score" in data
    assert "similarity_case" in data


# =====================================================================
# MATRIX RANGE 2: 60% - 79% Unique (Fairly Similar)
# =====================================================================
def test_range_2_fairly_similar():
    """Triggers the 60-79% bucket by blending a matching theme with unique text."""
    payload = {
        "ideator_id": "range_002",
        "idea_title": "Corporate Office HR Policy Helper Bot",
        "idea_summary": "An automated enterprise internal chat platform built for corporate banking operations teams to check regulatory guide documentation and policy manuals.",
        "idea_theme": "Customer Experience", 
        "category": "Process Improvement"
    }
    r = requests.post(f"{BASE_URL}/api/ai/similarity-check", json=payload)
    assert r.status_code == 200
    data = r.json()
    
    print("\n📊 --- RANGE 2 SYSTEM DIAGNOSTICS ---")
    print(f"   💡 Calculated Score: {data['uniqueness_score']}% Unique")
    print(f"   📁 UI Similarity Case: {data['similarity_case']}")
    print(f"   🎯 App Decision Options: {data['decision_options']}")
    
    assert "uniqueness_score" in data
    assert "similarity_case" in data


# =====================================================================
# MATRIX RANGE 3: Below 60% Unique (Highly Similar)
# =====================================================================
def test_range_3_highly_similar():
    """Triggers the <60% bucket by sending a direct duplicate of your indexed SME wallet."""
    payload = {
        "ideator_id": "range_003",
        "idea_title": "SME Digital Wallet",
        "idea_summary": "A mobile wallet solution for SME merchants to accept digital payments and manage cash flow",
        "idea_theme": "Digital & Technology",
        "category": "New Product or Service"
    }
    r = requests.post(f"{BASE_URL}/api/ai/similarity-check", json=payload)
    assert r.status_code == 200
    data = r.json()
    
    print("\n📊 --- RANGE 3 SYSTEM DIAGNOSTICS ---")
    print(f"   💡 Calculated Score: {data['uniqueness_score']}% Unique")
    print(f"   📁 UI Similarity Case: {data['similarity_case']}")
    print(f"   🎯 App Decision Options: {data['decision_options']}")
    
    assert "uniqueness_score" in data
    assert "similarity_case" in data


def test_similarity_short_input():
    """Very short input - should not crash"""
    payload = {
        "ideator_id": "edge_003",
        "idea_title": "Pay",
        "idea_summary": "Fast pay",
        "idea_theme": "Digital & Technology",
        "category": "New Product or Service"
    }
    r = requests.post(f"{BASE_URL}/api/ai/similarity-check", json=payload)
    assert r.status_code == 200


def test_similarity_pidgin_english():
    """Nigerian Pidgin English input - should not crash"""
    payload = {
        "ideator_id": "edge_004",
        "idea_title": "Owo Digital Wallet",
        "idea_summary": "E go help small business make dem fit collect payment online without wahala",
        "idea_theme": "Financial Inclusion",
        "category": "New Product or Service"
    }
    r = requests.post(f"{BASE_URL}/api/ai/similarity-check", json=payload)
    assert r.status_code == 200


def test_similarity_missing_field():
    """Missing required field - should return 422"""
    payload = {
        "ideator_id": "edge_005",
        "idea_title": "Test Idea"
    }
    r = requests.post(f"{BASE_URL}/api/ai/similarity-check", json=payload)
    assert r.status_code == 422


def test_similarity_special_characters():
    """Special characters in input - should not crash"""
    payload = {
        "ideator_id": "edge_006",
        "idea_title": "AI @ccess P@yment $olution #fintech",
        "idea_summary": "Solution for <payments> & transfers using AI/ML & blockchain",
        "idea_theme": "Digital & Technology",
        "category": "New Product or Service"
    }
    r = requests.post(f"{BASE_URL}/api/ai/similarity-check", json=payload)
    assert r.status_code == 200


def test_scoring_complete_submission():
    """Full submission with all fields - should return complete scores"""
    payload = {
        "submission_id": "edge_score_001",
        "idea_title": "AI Customer Support Bot",
        "idea_theme": "Customer Experience",
        "idea_category": "New Platform",
        "idea_summary": "An AI chatbot that handles customer queries 24/7",
        "problem_statement": "Customers wait too long for support",
        "solution": "GPT-powered chatbot integrated into mobile app",
        "target_segment": "Retail banking customers",
        "distribution_channels": ["Digital Channels"],
        "go_to_market_strategy": "Launch via mobile app",
        "primary_value_drivers": ["Reduce Cost"],
        "monetisation_strategy": "Cost savings",
        "estimated_roi": "120%",
        "obtainable_market_size": "500 Million USD",
        "estimated_budget": "USD 2 Million",
        "time_to_implement": "12 Months",
        "implementation_phases": "3",
        "expected_risks": "Customer adoption resistance",
        "rubric": DEFAULT_RUBRIC
    }
    r = requests.post(f"{BASE_URL}/api/ai/pre-score", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "scores" in data
    assert len(data["scores"]) == 8
    assert "total_score" in data
    assert "draft_feedback" in data


def test_scoring_empty_optional_fields():
    """Submission with empty optional fields - should still score"""
    payload = {
        "submission_id": "edge_score_002",
        "idea_title": "Basic Innovation Idea",
        "idea_theme": "Wild Card",
        "idea_category": "New Venture",
        "idea_summary": "An idea with minimal information provided",
        "problem_statement": "There is a problem that needs solving",
        "solution": "We will build a solution",
        "target_segment": "Bank customers",
        "distribution_channels": [],
        "go_to_market_strategy": "",
        "primary_value_drivers": [],
        "monetisation_strategy": "",
        "estimated_roi": "",
        "obtainable_market_size": "",
        "estimated_budget": "",
        "time_to_implement": "",
        "implementation_phases": "",
        "expected_risks": "",
        "rubric": DEFAULT_RUBRIC
    }
    r = requests.post(f"{BASE_URL}/api/ai/pre-score", json=payload)
    assert r.status_code == 200


def test_scoring_gibberish():
    """Nonsense input - AI should safely execute or handle appropriately"""
    payload = {
        "submission_id": "edge_score_003",
        "idea_title": "asdfghjkl zxcvbnm",
        "idea_theme": "Wild Card",
        "idea_category": "New Venture",
        "idea_summary": "xyz abc 123 qwerty nothing",
        "problem_statement": "blah blah nothing real here",
        "solution": "magic appears from nowhere",
        "target_segment": "nobody",
        "distribution_channels": [],
        "go_to_market_strategy": "",
        "primary_value_drivers": [],
        "monetisation_strategy": "",
        "estimated_roi": "",
        "obtainable_market_size": "",
        "estimated_budget": "",
        "time_to_implement": "",
        "implementation_phases": "",
        "expected_risks": "",
        "rubric": DEFAULT_RUBRIC
    }
    r = requests.post(f"{BASE_URL}/api/ai/pre-score", json=payload)
    assert r.status_code == 200


if __name__ == "__main__":
    print("🚀 Starting Suite Edge Cases Live Integrations...")
    
    run_test("Health Status Check", test_health)
    
    # --- Matrix Evaluation Ranges ---
    run_test("Matrix Verification: Tier 1 (Highly Unique Target)", test_range_1_highly_unique)
    run_test("Matrix Verification: Tier 2 (Partial Theme/Text Overlap)", test_range_2_fairly_similar)
    run_test("Matrix Verification: Tier 3 (Direct Schema Duplicate)", test_range_3_highly_similar)
    
    # --- Boundary Exception & Sanitization Checks ---
    run_test("Similarity: Boundary Short Characters", test_similarity_short_input)
    run_test("Similarity: Language Dialect Resiliency (Pidgin)", test_similarity_pidgin_english)
    run_test("Similarity: Exception Rules Validation Structure (422)", test_similarity_missing_field)
    run_test("Similarity: Sanitization Special Character Bounds", test_similarity_special_characters)
    
    # --- Scoring Assessment Systems ---
    run_test("Scoring Engine: Complete Matrix Mapping Schema", test_scoring_complete_submission)
    run_test("Scoring Engine: Null Optional Param Grace Handlers", test_scoring_empty_optional_fields)
    run_test("Scoring Engine: Generative Junk Defense Grading", test_scoring_gibberish)

    print("\n🏁 Integration testing loops terminated.")
