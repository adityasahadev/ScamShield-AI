
import streamlit as st
from detector import analyse_message

# Page configuration
st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide"
)

# Application heading
st.title("🛡️ ScamShield AI")

st.subheader(
    "Your Personal Digital Safety Assistant"
)

st.write(
    "Protect yourself from SMS and WhatsApp scams "
    "before losing money or personal information."
)

st.info(
    "Paste a suspicious message below. "
    "Gemini AI will analyse its potential risks."
)

# Message input
message = st.text_area(
    "Enter your suspicious message:",
    height=180,
    placeholder="Paste your SMS or WhatsApp message here..."
)

# Analyse button
if st.button(
    "🔍 Analyse Message",
    use_container_width=True
):

    if not message.strip():

        st.warning("Please enter a message.")

    elif len(message) > 5000:

        st.warning("Message is too long.")

    else:

        try:
            # Retrieve Gemini API key
            api_key = st.secrets["GEMINI_API_KEY"]

            # Call Gemini analysis function
            with st.spinner(
                "🧠 Gemini AI is analysing your message..."
            ):

                result = analyse_message(
                    message,
                    api_key
                )

            # Display AI results
            st.divider()

            st.success("Analysis completed!")

            st.header("🛡️ ScamShield AI Report")

            st.markdown(result)

            st.caption(
                "AI-generated assessment. "
                "Always verify suspicious messages independently."
            )

        except KeyError:

            st.error(
                "Gemini API key missing. "
                "Check your secrets.toml file."
            )

        except Exception as error:

            st.error(
                f"AI analysis failed: {error}"
            )

st.divider()

st.caption(
    "ScamShield AI | AI-powered Digital Safety"
)
