
import streamlit as st
import pandas as pd
from datetime import datetime

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Waste Segregation AI Agent",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f3f8f4 0%, #e8f3ec 100%);
    color: #183229;
}

[data-testid="stAppViewContainer"] {
    background: transparent;
}

[data-testid="stHeader"] {
    background: rgba(243, 248, 244, 0.88);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #e0eee4 0%, #d2e6d8 100%);
    border-right: 1px solid #c5dccb;
}

[data-testid="stSidebar"] * {
    color: #183d2b;
}

.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp p, .stApp li, .stApp label,
.stApp [data-testid="stMarkdownContainer"] {
    color: #183229;
}

.main-title {
    background: linear-gradient(120deg, #10452d 0%, #167a49 55%, #27a365 100%);
    padding: 34px 28px;
    border: 1px solid rgba(255, 255, 255, 0.28);
    border-radius: 20px;
    text-align: center;
    color: #ffffff;
    margin-bottom: 28px;
    box-shadow: 0 12px 30px rgba(20, 92, 53, 0.18);
}

.main-title h1, .main-title p {
    color: #ffffff !important;
}

.main-title h1 {
    font-size: 35px;
    margin-bottom: 8px;
}

.main-title p {
    font-size: 16px;
    margin-bottom: 0;
}

.category-card, [data-testid="stMetric"],
[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #d4e5d9;
    border-radius: 14px;
    box-shadow: 0 4px 14px rgba(28, 73, 47, 0.06);
}

[data-testid="stMetric"] {
    padding: 16px 18px;
}

[data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
    color: #174b31 !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: #174b31 !important;
    font-weight: 600;
}

.result-card {
    background: #ffffff;
    border: 1px solid #d6e7dc;
    border-left: 6px solid #16834d;
    padding: 24px;
    border-radius: 14px;
    margin-top: 16px;
    color: #183229;
    box-shadow: 0 8px 22px rgba(28, 73, 47, 0.08);
}

.result-card p, .result-card h3 {
    color: #183229;
}

.recommendation {
    background: #e2f4e8;
    border: 1px solid #c3e5ce;
    padding: 16px;
    border-radius: 10px;
    color: #14532d;
    line-height: 1.6;
}

.stTextInput input, .stSelectbox [data-baseweb="select"],
.stTextArea textarea {
    background-color: #ffffff !important;
    color: #183229 !important;
    border-color: #b9d3c1 !important;
}

.stTextInput input::placeholder, .stTextArea textarea::placeholder {
    color: #687b70 !important;
    opacity: 1;
}

.stCheckbox label, .stRadio label, .stSelectbox label,
.stTextInput label {
    color: #183229 !important;
}

.stButton button, [data-testid="stDownloadButton"] button {
    background: linear-gradient(110deg, #176b3e, #219653);
    color: #ffffff !important;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
    transition: transform 150ms ease, box-shadow 150ms ease;
}

.stButton button:hover, [data-testid="stDownloadButton"] button:hover {
    background: linear-gradient(110deg, #105631, #187d43);
    color: #ffffff !important;
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(20, 92, 53, 0.2);
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: #c9ddcf;
}

.section-title {
    color: #176b38;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None

# --------------------------------------------------
# WASTE KNOWLEDGE BASE
# --------------------------------------------------

waste_categories = {
    "Biodegradable": {
        "description": "Waste that decomposes naturally.",
        "examples": [
            "banana peel", "vegetable waste", "food waste",
            "fruit peel", "tea leaves", "coffee grounds",
            "eggshell", "dry leaves", "garden waste"
        ],
        "color": "#219653",
        "disposal": "Place in the wet waste bin. Compost it where facilities are available."
    },

    "Recyclable": {
        "description": "Waste that can be processed and reused.",
        "examples": [
            "paper", "cardboard", "newspaper",
            "plastic bottle", "glass bottle", "metal can",
            "aluminium can", "jar"
        ],
        "color": "#2874A6",
        "disposal": "Keep the item clean and dry and send it for recycling according to local collection rules."
    },

    "E-Waste": {
        "description": "Discarded electrical and electronic items.",
        "examples": [
            "mobile phone", "charger", "battery",
            "laptop", "keyboard", "mouse",
            "cable", "earphone", "computer"
        ],
        "color": "#884EA0",
        "disposal": "Do not put it in ordinary household waste. Give it to an authorised e-waste collection centre."
    },

    "Hazardous": {
        "description": "Waste that may contain harmful substances.",
        "examples": [
            "paint", "pesticide", "chemical",
            "acid", "toxic waste", "insecticide",
            "cleaning chemical", "solvent"
        ],
        "color": "#D4AC0D",
        "disposal": "Handle carefully. Do not mix with normal waste. Give it to an authorised hazardous waste collection facility."
    },

    "General": {
        "description": "Residual waste that cannot normally be recycled.",
        "examples": [
            "chip packet", "wrapper", "dust",
            "dirty tissue", "thermocol", "contaminated packaging"
        ],
        "color": "#7F8C8D",
        "disposal": "Place in the appropriate general waste bin according to local waste collection rules."
    }
}

# --------------------------------------------------
# AI AGENT CLASSIFICATION FUNCTION
# --------------------------------------------------

def intelligent_agent(item, material, condition,
                      battery, chemical, sharp):

    item = item.lower().strip()

    scores = {
        "Biodegradable": 0,
        "Recyclable": 0,
        "E-Waste": 0,
        "Hazardous": 0,
        "General": 0
    }

    # Rule 1: Match waste item examples

    for category, details in waste_categories.items():
        for example in details["examples"]:
            if example in item:
                scores[category] += 5
                break

    # Rule 2: Material-based classification

    material_rules = {
        "Organic / food": "Biodegradable",
        "Paper": "Recyclable",
        "Plastic": "Recyclable",
        "Glass": "Recyclable",
        "Metal": "Recyclable",
        "Electronic": "E-Waste",
        "Chemical": "Hazardous",
        "Other": "General"
    }

    selected_category = material_rules.get(material, "General")
    scores[selected_category] += 3

    # Rule 3: Clean recyclable items

    if condition == "Clean and dry" and selected_category == "Recyclable":
        scores["Recyclable"] += 2

    # Rule 4: Contaminated waste

    if condition == "Dirty or contaminated":
        scores["General"] += 2

    # Rule 5: Battery detection

    if battery:
        scores["E-Waste"] += 10

    # Rule 6: Toxic substance detection

    if chemical:
        scores["Hazardous"] += 12

    # Rule 7: Sharp or broken items

    if sharp:
        scores["Hazardous"] += 4

    # Priority rules

    if chemical:
        result = "Hazardous"

    elif battery:
        result = "E-Waste"

    else:
        result = max(scores, key=scores.get)

    # Evidence score

    total_score = sum(scores.values())

    if total_score > 0:
        confidence = round(
            (scores[result] / total_score) * 100
        )
    else:
        confidence = 0

    return result, confidence, scores


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("♻️ Navigation")

page = st.sidebar.radio(
    "Select a page",
    [
        "Home",
        "Classify Waste",
        "Dashboard",
        "About Project"
    ]
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

def display_header():

    st.markdown("""
    <div class="main-title">
        <h1>♻️ Smart Waste Segregation AI Agent</h1>
        <p>
        An Intelligent System for Waste Classification
        and Disposal Recommendations
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    display_header()

    st.title("Welcome to Smart Waste AI Agent")

    st.write(
        "This application uses artificial intelligence "
        "techniques to classify waste and recommend "
        "the correct disposal method."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Waste Categories", "5")

    with col2:
        st.metric("AI Technique", "Rule Based")

    with col3:
        st.metric("Platform", "Python")

    st.divider()

    st.subheader("Available Waste Categories")

    st.write(
        "Click the arrow beside each category to view "
        "examples and disposal recommendations."
    )

    cols = st.columns(3)

    for index, (category, details) in enumerate(
        waste_categories.items()
    ):

        with cols[index % 3]:

            with st.expander("♻️ " + category):

                st.markdown(
                    f"<h3 style='color:{details['color']}'>"
                    f"{category}</h3>",
                    unsafe_allow_html=True
                )

                st.write(details["description"])

                st.write("**Examples:**")

                for example in details["examples"]:
                    st.write("• " + example)

                st.write("**Disposal Recommendation:**")

                st.success(details["disposal"])

    st.divider()

    st.subheader("How Our AI Agent Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "**1. Perception**\n\n"
            "Collects information about the waste item."
        )

    with col2:
        st.info(
            "**2. Reasoning**\n\n"
            "Analyses the item using predefined rules."
        )

    with col3:
        st.info(
            "**3. Decision**\n\n"
            "Selects a category and recommends disposal."
        )

    st.divider()

    st.caption(
        "BTAM531 | Artificial Intelligence | CIA-3"
    )


# --------------------------------------------------
# CLASSIFY WASTE PAGE
# --------------------------------------------------

elif page == "Classify Waste":

    st.title("🔍 Intelligent Waste Classification")

    st.write(
        "Enter the details of your waste item to get "
        "an intelligent classification."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        item = st.text_input(
            "Enter Waste Item Name",
            placeholder="Example: Banana peel"
        )

        material = st.selectbox(
            "Select Material",
            [
                "Organic / food",
                "Paper",
                "Plastic",
                "Glass",
                "Metal",
                "Electronic",
                "Chemical",
                "Other"
            ]
        )

        condition = st.selectbox(
            "Select Item Condition",
            [
                "Clean and dry",
                "Dirty or contaminated",
                "Broken"
            ]
        )

    with col2:

        st.subheader("Safety Information")

        battery = st.checkbox(
            "Contains battery or electronic component"
        )

        chemical = st.checkbox(
            "Contains chemical or toxic substances"
        )

        sharp = st.checkbox(
            "Sharp or broken item"
        )

    st.write("")

    if st.button(
        "♻️ Analyse Waste",
        use_container_width=True,
        type="primary"
    ):

        if not item.strip():

            st.warning("Please enter a waste item name.")

        else:

            category, confidence, scores = intelligent_agent(
                item,
                material,
                condition,
                battery,
                chemical,
                sharp
            )

            result = {
                "Date and Time": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "Waste Item": item,
                "Category": category,
                "Evidence Score": confidence
            }

            st.session_state.history.append(result)
            st.session_state.last_result = result

            st.success("Waste analysis completed successfully!")

    # DISPLAY CLASSIFICATION RESULT

    if st.session_state.last_result is not None:

        result = st.session_state.last_result

        category = result["Category"]

        details = waste_categories[category]

        st.divider()

        st.subheader("♻️ AI Agent Decision")

        st.markdown(
            f"""
            <div class="result-card">

                <h2 style="color:{details['color']};">
                    ♻️ {category} Waste
                </h2>

                <h3>Evidence Score: {result['Evidence Score']}%</h3>

                <p>
                    <b>Waste Item:</b>
                    {result['Waste Item']}
                </p>

                <p>
                    <b>Description:</b>
                    {details['description']}
                </p>

                <p><b>Disposal Recommendation:</b></p>

                <div class="recommendation">
                    {details['disposal']}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

elif page == "Dashboard":

    st.title("📊 Waste Management Dashboard")

    st.write(
        "View your waste classification history "
        "and category statistics."
    )

    st.divider()

    history = st.session_state.history

    if history:

        df = pd.DataFrame(history)

        total_items = len(df)

        total_categories = df["Category"].nunique()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Analysed Items",
                total_items
            )

        with col2:
            st.metric(
                "Categories Identified",
                total_categories
            )

        st.divider()

        st.subheader("Classification History")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Waste Category Statistics")

        category_counts = (
            df["Category"]
            .value_counts()
        )

        st.bar_chart(category_counts)

        st.divider()

        st.subheader("Download Classification History")

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download History as CSV",
            data=csv,
            file_name="waste_classification_history.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No classification history available. "
            "Go to Classify Waste and analyse some items."
        )


# --------------------------------------------------
# ABOUT PROJECT PAGE
# --------------------------------------------------

elif page == "About Project":

    display_header()

    st.title("📘 About Our Project")

    st.write(
        "Smart Waste Segregation AI Agent is an "
        "intelligent waste management application "
        "designed to classify waste and suggest "
        "appropriate disposal methods."
    )

    st.divider()

    st.subheader("🎯 Project Objective")

    st.write(
        "The main objective is to encourage proper "
        "waste segregation by identifying different "
        "types of waste and providing suitable "
        "disposal recommendations."
    )

    st.divider()

    st.subheader("🤖 AI Technique Used")

    st.write("**Rule-Based Artificial Intelligence**")

    st.write(
        "The agent uses predefined rules, item details, "
        "material information and safety conditions "
        "to make classification decisions."
    )

    st.divider()

    st.subheader("⚙️ Technologies Used")

    technologies = [
        "Python",
        "Streamlit",
        "Pandas",
        "Rule-Based AI",
        "Data Visualization"
    ]

    for technology in technologies:
        st.write("• " + technology)

    st.divider()

    st.subheader("🔄 Working Process")

    st.write("""
    1. User enters the waste item name.
    2. User selects the material and condition.
    3. The agent collects safety information.
    4. The AI agent analyses the information using rules.
    5. The agent identifies the waste category.
    6. The system displays disposal recommendations.
    7. The classification is stored in the dashboard.
    """)

    st.divider()

    st.subheader("📌 Project Information")

    st.write("**Project:** Smart Waste Segregation AI Agent")

    st.write("**Subject:** BTAM531 - Artificial Intelligence")

    st.write("**Assignment:** CIA-3")

    st.write("**AI Technique:** Rule-Based System")

    st.write("**Programming Language:** Python")

    st.divider()

    st.success(
        "Thank you for using Smart Waste Segregation AI Agent!"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<hr>

<div style="text-align:center; color:gray; padding:10px;">

♻️ Smart Waste Segregation AI Agent

<br>

BTAM531 | Artificial Intelligence | CIA-3

<br>

Intelligent Waste Classification and Disposal Recommendation System

</div>
""", unsafe_allow_html=True)
