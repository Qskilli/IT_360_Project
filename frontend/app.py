# ==========================================
# IMPORTS
# ==========================================
# Streamlit is used to build the web interface.
# The database module retrieves stored laws, and
# the AI client analyzes case descriptions.
import streamlit as st

from src.database import get_all_laws
from src.ai_client import analyze_case, AIError


# ==========================================
# PAGE CONFIGURATION
# ==========================================
# Configures the browser tab title, icon,
# and overall page layout.
st.set_page_config(
    page_title="Digital Forensics Law Detector",
    page_icon="⚖️",
    layout="wide"
)


# ==========================================
# CUSTOM STYLING
# ==========================================
# Applies custom CSS to improve the appearance
# of the application by changing the background,
# text area styling, and button appearance.
st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #1f2937;
}

/* Text area styling */
textarea {
    background-color: #111827 !important;
    color: white !important;
    border: 1px solid white !important;
}

/* Text area focus effect */
textarea:focus {
    border: 2px solid white !important;
    box-shadow: 0 0 0 1px white !important;
    outline: none !important;
}

/* Analyze button styling */
[data-testid="stButton"] button {
    border: 1px solid white !important;
    border-radius: 8px !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# APPLICATION HEADER
# ==========================================
# Displays the title and a short description
# explaining the purpose of the application.
st.title("Digital Forensics Law Detector ⚖️")

st.write(
    "Analyze a case description and identify potentially relevant laws."
)


# ==========================================
# USER INPUT SECTION
# ==========================================
# Creates a text area where investigators can
# enter a digital forensics case description.
case_description = st.text_area(
    "Case Description",
    height=250,
    placeholder="Describe the investigation..."
)

# Stores the AI analysis result.
result = None


# ==========================================
# CASE ANALYSIS PROCESS
# ==========================================
# Runs when the user clicks the Analyze Case
# button. Input validation is performed before
# sending the case to the AI model.
if st.button("Analyze Case"):

    # Prevent empty submissions
    if not case_description.strip():
        st.error(
            "Please enter a case description before analyzing."
        )

    # Require at least 20 words for meaningful analysis
    elif len(case_description.split()) < 20:
        st.error(
            "Please enter a more detailed case description (minimum 20 words)."
        )

    else:
        try:

            # Load all laws from the database
            laws = get_all_laws()

            # Send the case description and laws
            # to the AI model for analysis
            result = analyze_case(
                case_description,
                laws
            )

            # Confirm successful database loading
            st.success(
                f"Laws Loaded successfully. ({len(laws)} laws loaded)"
            )

        # Handle AI-specific errors
        except AIError as error:
            st.error(str(error))

        # Handle unexpected system errors
        except Exception as error:
            st.error(f"Unexpected error: {error}")


# ==========================================
# EXTRACTED FACTS SECTION
# ==========================================
# Displays key facts identified by the AI,
# including crime type, technology involved,
# and potential evidence sources.
st.divider()

st.subheader("Extracted Facts")

if result:

    facts = result.get("facts", {})

    # If the AI cannot identify a digital
    # forensics-related case, display a warning.
    if facts.get("crime_type") == "Unknown":

        st.warning(
            "This case does not appear to be related to digital forensics, cybercrime, or digital evidence."
        )

    else:

        st.write(
            f"Crime Type: {facts.get('crime_type', 'Unknown')}"
        )

        st.write(
            f"Technology: {facts.get('technology', 'Unknown')}"
        )

        st.write(
            f"Evidence Type: {facts.get('evidence_type', 'Unknown')}"
        )

else:
    st.write("Click Analyze Case to view results.")


# ==========================================
# APPLICABLE LAWS SECTION
# ==========================================
# Displays the laws selected by the AI and
# explains why each law may apply to the case.
st.divider()

st.subheader("Applicable Laws")

if result and result.get("laws"):

    for law in result["laws"]:

        st.write(
            f"**{law.get('title', 'Unknown Law')}**"
        )

        st.write(
            law.get("reason", "")
        )

else:
    st.write("-")


# ==========================================
# EVIDENCE CONSIDERATIONS SECTION
# ==========================================
# Lists potential digital evidence that
# investigators should preserve or review
# during the investigation.
st.divider()

st.subheader("Evidence Considerations")

if result and result.get("evidence_considerations"):

    for consideration in result["evidence_considerations"]:
        st.write(f"• {consideration}")

else:
    st.write("-")