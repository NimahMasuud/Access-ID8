import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

DEFAULT_RUBRIC = [
    {"criterion": "Problem Clarity", "description": "Is the problem clearly defined and real?", "weight": 10},
    {"criterion": "Problem-Solution Fit", "description": "Is the solution clear and fits the problem?", "weight": 10},
    {"criterion": "Market Opportunity", "description": "How big is the opportunity?", "weight": 20},
    {"criterion": "Unique Selling Point", "description": "What makes this idea unique versus existing competitors offerings?", "weight": 10},
    {"criterion": "Revenue Model", "description": "How will money be made? Is it realistic?", "weight": 20},
    {"criterion": "Scalability Potential", "description": "Can it scale?", "weight": 10},
    {"criterion": "Strategic Fit", "description": "Does this strengthen Access and not cannibalize existing products?", "weight": 10},
    {"criterion": "Requirement Clarity", "description": "Is the demand clear and realistic?", "weight": 10}
]

THEMES = [
    "Digital & Technology", "Customer Experience",
    "Financial Inclusion", "Risk & Capital",
    "Data Analytics", "Ecosystem Initiatives",
    "Regulatory", "Customer Acquisition", "Wild Card"
]

CATEGORIES = [
    "New Product or Service", "New Platform",
    "New Venture", "Process Improvement", "Product Enhancement"
]

st.set_page_config(
    page_title="Access iD8 AI Services",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Access iD8 AI Services")
st.caption("AI-powered services for the Access iD8 Innovation Platform")

try:
    health = requests.get(f"{BASE_URL}/health", timeout=3)
    if health.status_code == 200:
        st.success("✅ AI Service is running")
    else:
        st.error("❌ AI Service is not running. Start uvicorn first.")
except Exception:
    st.error("❌ Cannot reach AI Service. Make sure uvicorn is running.")

tab1, tab2, tab3 = st.tabs([
    "🔍 Similarity Check",
    "📊 AI Pre-Score",
    "✍️ Generate Description"
])

# ─────────────────────────────────────────
# TAB 1 — SIMILARITY CHECK
# ─────────────────────────────────────────
with tab1:
    st.header("Similarity Check")
    st.caption(
        "Triggered after ideator fills Title, Summary, "
        "Theme and Category. Returns uniqueness percentage "
        "and recommendation."
    )

    col1, col2 = st.columns(2)
    with col1:
        sim_title = st.text_input(
            "Idea Title",
            value="Mobile Payment Solution for Market Traders",
            key="sim_title"
        )
        sim_theme = st.selectbox(
            "Ideation Theme", THEMES, key="sim_theme"
        )
        sim_category = st.selectbox(
            "Idea Category", CATEGORIES, key="sim_category"
        )
    with col2:
        sim_summary = st.text_area(
            "Idea Summary",
            value=(
                "A mobile app that allows Lagos market traders "
                "to accept payments using QR codes and mobile transfers"
            ),
            key="sim_summary",
            height=160
        )

    if st.button("Run Similarity Check", type="primary"):
        payload = {
            "ideator_id": "test_user_001",
            "idea_title": sim_title,
            "idea_summary": sim_summary,
            "idea_theme": sim_theme,
            "category": sim_category
        }
        with st.spinner("Analyzing your idea..."):
            r = requests.post(
                f"{BASE_URL}/api/ai/similarity-check",
                json=payload
            )

        if r.status_code == 200:
            data = r.json()
            score = data["uniqueness_score"]

            st.divider()

            if score >= 80:
                st.markdown(f"""
                <div style='text-align:center; padding:30px;
                background:#f0fdf4; border-radius:16px;
                border:2px solid #22c55e; margin-bottom:20px'>
                    <div style='font-size:50px'>✅</div>
                    <div style='font-size:40px; font-weight:bold;
                    color:#16a34a'>{score}% Unique</div>
                    <div style='font-size:16px; color:#15803d;
                    margin-top:8px'>
                        Slightly similar: no significant overlap
                        with existing ideas
                    </div>
                </div>
                """, unsafe_allow_html=True)
                st.success(" **Proceed to submit idea**")

            elif score >= 60:
                st.markdown(f"""
                <div style='text-align:center; padding:30px;
                background:#fffbeb; border-radius:16px;
                border:2px solid #f59e0b; margin-bottom:20px'>
                    <div style='font-size:50px'>⚠️</div>
                    <div style='font-size:40px; font-weight:bold;
                    color:#d97706'>{score}% Unique</div>
                    <div style='font-size:16px; color:#92400e;
                    margin-top:8px'>
                        Fairly similar: partial overlap with
                        one or more existing ideas
                    </div>
                </div>
                """, unsafe_allow_html=True)
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.warning(" **Refine**")
                with col_b:
                    st.info(" **Collaborate**")
                with col_c:
                    st.info(
                        "🔍 **Check for differentiation opportunities**"
                    )

            else:
                st.markdown(f"""
                <div style='text-align:center; padding:30px;
                background:#fef2f2; border-radius:16px;
                border:2px solid #ef4444; margin-bottom:20px'>
                    <div style='font-size:50px'>❌</div>
                    <div style='font-size:40px; font-weight:bold;
                    color:#dc2626'>{score}% Unique</div>
                    <div style='font-size:16px; color:#991b1b;
                    margin-top:8px'>
                        Highly similar: substantial overlap
                        with an existing idea
                    </div>
                </div>
                """, unsafe_allow_html=True)
                col_a, col_b = st.columns(2)
                with col_a:
                    st.error(" **Collaborate**")
                with col_b:
                    st.error(" **Advise to submit a new idea**")

            if data["matches"]:
                st.divider()
                st.subheader(
                    f"Matched Ideas ({len(data['matches'])} found)"
                )
                for match in data["matches"]:
                    with st.expander(
                        f"{match['title']} — "
                        f"{match['similarity_percentage']}% similar"
                    ):
                        c1, c2, c3 = st.columns(3)
                        with c1:
                            st.write(
                                f"**Ideator:** {match['ideator_name']}"
                            )
                        with c2:
                            st.write(f"**Group:** {match['group']}")
                        with c3:
                            st.write(
                                f"**Uniqueness:** "
                                f"{match['uniqueness_percentage']}%"
                            )
            else:
                st.info("No similar ideas found in the index.")

        else:
            st.error(f"❌ Error: {r.text}")
# ─────────────────────────────────────────
# TAB 2 — AI PRE-SCORE
# ─────────────────────────────────────────
with tab2:
    st.header("AI Pre-Score")
    st.caption(
        "Automatically scores a submitted idea against the rubric. "
        "Node Assessor sees this before starting their own assessment."
    )

    col1, col2 = st.columns(2)
    with col1:
        score_id = st.text_input(
            "Submission ID", value="idea_score_001"
        )
        score_title = st.text_input(
            "Idea Title",
            value="AI Customer Support Bot",
            key="score_title"
        )
        score_theme = st.selectbox(
            "Theme", THEMES, key="score_theme"
        )
        score_category = st.selectbox(
            "Category", CATEGORIES, key="score_category"
        )
        score_summary = st.text_area(
            "Summary",
            value="An AI chatbot that handles customer queries 24/7",
            key="score_summary"
        )
        score_problem = st.text_area(
            "Problem Statement",
            value=(
                "Customers wait too long for support "
                "and call centre costs are high"
            ),
            key="score_problem"
        )
        score_solution = st.text_area(
            "Solution",
            value=(
                "GPT-powered chatbot integrated "
                "into mobile app and website"
            ),
            key="score_solution"
        )
    with col2:
        score_segment = st.text_input(
            "Target Segment",
            value="Retail banking customers",
            key="score_segment"
        )
        score_gtm = st.text_input(
            "Go To Market",
            value="Launch via mobile app pilot in Lagos",
            key="score_gtm"
        )
        score_monetisation = st.text_area(
            "Monetisation Strategy",
            value="Cost savings from reduced call centre headcount",
            key="score_monetisation"
        )
        score_roi = st.text_input(
            "Estimated ROI", value="120%", key="score_roi"
        )
        score_market = st.text_input(
            "Market Size",
            value="500 Million USD",
            key="score_market"
        )
        score_budget = st.text_input(
            "Budget", value="USD 2 Million", key="score_budget"
        )
        score_time = st.text_input(
            "Time to Implement",
            value="12 Months",
            key="score_time"
        )
        score_risks = st.text_area(
            "Expected Risks",
            value=(
                "Customer adoption resistance "
                "and regulatory delays"
            ),
            key="score_risks"
        )

    if st.button("Run AI Pre-Score", type="primary"):
        payload = {
            "submission_id": score_id,
            "idea_title": score_title,
            "idea_theme": score_theme,
            "idea_category": score_category,
            "idea_summary": score_summary,
            "problem_statement": score_problem,
            "solution": score_solution,
            "target_segment": score_segment,
            "distribution_channels": ["Digital Channels"],
            "go_to_market_strategy": score_gtm,
            "primary_value_drivers": [
                "Reduce Cost",
                "Improve Customer Experience"
            ],
            "monetisation_strategy": score_monetisation,
            "estimated_roi": score_roi,
            "obtainable_market_size": score_market,
            "estimated_budget": score_budget,
            "time_to_implement": score_time,
            "implementation_phases": "3",
            "expected_risks": score_risks,
            "rubric": DEFAULT_RUBRIC
        }
        with st.spinner("Scoring submission..."):
            r = requests.post(
                f"{BASE_URL}/api/ai/pre-score",
                json=payload
            )

        if r.status_code == 200:
            data = r.json()
            pct = data["ai_score_percentage"]

            st.divider()

            col_left, col_right = st.columns([2, 1])

            with col_right:
                st.markdown("### Assessment Overview")
                if pct >= 66:
                    st.markdown(f"""
                    <div style='padding:20px; background:#f0fdf4;
                    border-radius:12px; border:1px solid #22c55e;
                    text-align:center; margin-bottom:16px'>
                        <div style='color:#6b7280; font-size:14px'>
                            AI Score
                        </div>
                        <div style='font-size:48px; font-weight:bold;
                        color:#16a34a'>{pct}%</div>
                        <div style='background:#dcfce7; color:#15803d;
                        padding:4px 12px; border-radius:20px;
                        font-size:13px; display:inline-block;
                        margin-top:8px'>
                            Qualified — Eligible for approval
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style='padding:20px; background:#fef2f2;
                    border-radius:12px; border:1px solid #ef4444;
                    text-align:center; margin-bottom:16px'>
                        <div style='color:#6b7280; font-size:14px'>
                            AI Score
                        </div>
                        <div style='font-size:48px; font-weight:bold;
                        color:#dc2626'>{pct}%</div>
                        <div style='background:#fee2e2; color:#b91c1c;
                        padding:4px 12px; border-radius:20px;
                        font-size:13px; display:inline-block;
                        margin-top:8px'>
                            Does not qualify — Below 66% threshold
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown("""
                <div style='padding:12px; background:#f9fafb;
                border-radius:8px; border:1px solid #e5e7eb;
                margin-bottom:12px'>
                    <div style='color:#6b7280; font-size:12px'>
                        Status
                    </div>
                    <div style='background:#fef3c7; color:#92400e;
                    padding:4px 10px; border-radius:20px;
                    font-size:13px; display:inline-block;
                    margin-top:4px'>Pending Assessment</div>
                </div>
                """, unsafe_allow_html=True)

                st.button(
                    "▶ Start Assessment",
                    use_container_width=True,
                    type="primary"
                )
                st.button(
                    "✨ Use AI Assessment",
                    use_container_width=True
                )

            with col_left:
                st.markdown("### 🤖 AI Pre-Assessment")
                st.caption(
                    "Scores are based on the rubric criteria. "
                    "Node Assessor can use these scores or "
                    "enter their own."
                )
                st.divider()

                for s in data["scores"]:
                    ca, cb = st.columns([5, 1])
                    with ca:
                        st.markdown(f"**{s['criterion']}**")
                        st.caption(s["rationale"])
                    with cb:
                        score_val = int(s["score"])
                        weight_val = int(s["weight"])
                        if score_val >= weight_val * 0.66:
                            color = "#16a34a"
                        elif score_val >= weight_val * 0.4:
                            color = "#d97706"
                        else:
                            color = "#dc2626"
                        st.markdown(f"""
                        <div style='text-align:right;
                        font-size:20px; font-weight:bold;
                        color:{color}; padding-top:8px'>
                            {score_val}/{weight_val}
                        </div>
                        """, unsafe_allow_html=True)
                    st.divider()

            st.subheader("📝 Draft Feedback")
            st.info(data["draft_feedback"])

        else:
            st.error(f"❌ Error: {r.text}")

# ─────────────────────────────────────────
# TAB 3 — GENERATE DESCRIPTION
# ─────────────────────────────────────────
with tab3:
    st.header("Generate Description")
    st.caption(
        "When Admin creates a template question, "
        "AI generates a helpful description automatically."
    )

    gen_title = st.text_input(
        "Question Title",
        value="Problem Statement",
        key="gen_title"
    )
    gen_context = st.text_input(
        "Template Context",
        value="Innovation idea submission form for Access Bank employees",
        key="gen_context"
    )

    if st.button("Generate Description", type="primary"):
        payload = {
            "question_title": gen_title,
            "template_context": gen_context
        }
        with st.spinner("Generating description..."):
            r = requests.post(
                f"{BASE_URL}/api/ai/generate-description",
                json=payload
            )
        if r.status_code == 200:
            data = r.json()
            st.success("✅ Description Generated")
            st.markdown(f"**Question:** {data['question_title']}")
            st.info(data["suggested_description"])
        else:
            st.error(f"❌ Error: {r.text}")