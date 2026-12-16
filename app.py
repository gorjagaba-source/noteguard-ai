import streamlit as st

st.set_page_config(
    page_title="NoteGuard AI",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f5f8fb;
}
h1, h2, h3 {
    color: #173b50;
}
.stButton > button {
    background-color: #087f83;
    color: white;
    border-radius: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ NoteGuard AI")
st.subheader("Clinical Documentation Intelligence")

st.write(
    "Identify clinical omissions, hallucinations "
    "and safety-critical documentation errors."
)

st.caption(
    "Educational prototype | Clinician-led AI evaluation"
)

st.divider()

sample_transcript = (
    "Patient reports fever and cough for three days. "
    "Patient has type 2 diabetes and a penicillin allergy. "
    "Patient denies breathlessness."
)

sample_note = (
    "Patient presents with fever and cough for three days. "
    "Breathlessness present. "
    "No significant medical history. "
    "No known drug allergies."
)

if st.button("Load Sample Clinical Case"):
    st.session_state["transcript"] = sample_transcript
    st.session_state["note"] = sample_note

col1, col2 = st.columns(2)

with col1:
    transcript = st.text_area(
        "Original Consultation Transcript",
        height=250,
        key="transcript",
        placeholder="Enter consultation transcript..."
    )

with col2:
    note = st.text_area(
        "AI-Generated Clinical Note",
        height=250,
        key="note",
        placeholder="Enter generated clinical note..."
    )

st.divider()

if st.button("Run Clinical Audit"):

    if not transcript.strip() or not note.strip():
        st.warning("Please enter both documents.")

    elif (
        transcript == sample_transcript
        and note == sample_note
    ):
        st.header("Clinical Audit Report")
        st.info("Demonstration results for the sample case.")

        a, b, c = st.columns(3)

        a.metric("Errors Detected", 3)
        b.metric("Critical Flags", 1)
        c.metric("Review Required", "Yes")

        st.error("HIGH — Incorrect Allergy Documentation")

        st.write(
            "The patient reported a penicillin allergy, "
            "but the generated note states no known allergies."
        )

        st.success(
            "Suggested correction: Penicillin allergy present."
        )

        st.warning("Missing Medical History")

        st.write(
            "Type 2 diabetes was omitted from the clinical note."
        )

        st.success(
            "Suggested correction: History of type 2 diabetes."
        )

        st.warning("Incorrect Symptom Documentation")

        st.write(
            "The patient denied breathlessness, "
            "but the generated note records its presence."
        )

        st.success(
            "Suggested correction: Patient denies breathlessness."
        )

    else:
        st.info(
            "Live AI analysis will be available after "
            "the AI model is connected."
        )

st.divider()

st.caption(
    "NoteGuard AI is an educational prototype. "
    "Use fictional data only. "
    "Not validated for clinical use. "
    "All findings require clinician review.")
