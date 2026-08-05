import streamlit as st
from groq import Groq


# 1. Page Configuration
st.set_page_config(
    page_title="Prompt Engineering Arena",
    page_icon="⚔️",
    layout="wide"
)


# 2. Sidebar Configuration & API Key Setup

st.sidebar.title("🔑 API Settings")
api_key = st.sidebar.text_input("Enter your Groq API Key:", type="password")

model_choice = st.sidebar.selectbox(
    "Select Model:",
    ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768"]
)

# 3. Header & UI Description

st.title("⚔️ Prompt Engineering Arena")
st.markdown("""
Compare how different **Prompt Engineering Techniques** shape AI behavior! 
Enter a topic below to see responses generated side-by-side using 5 unique persona techniques.
""")


# 4. User Inputs

topic = st.text_input("Enter a topic to explore:", placeholder="e.g., Quantum Computing, Photosynthesis, Inflation")
generate_button = st.button("Generate Responses", type="primary")

# 5. Prompting Techniques Dictionary

PROMPT_TECHNIQUES = {
    "🎓 Teacher": {
        "description": "Structured, educational explanation focused on core concepts and key takeaways.",
        "prompt": "You are an experienced educator. Explain '{topic}' clearly using dynamic examples, clear headings, bullet points, and a summary."
    },
    "🎈 Grade 5": {
        "description": "Simple, plain-language explanation using analogies appropriate for a 10-year-old.",
        "prompt": "Explain '{topic}' as if I am 10 years old. Use simple words, everyday analogies, and avoid technical jargon."
    },
    "🔬 Scientist": {
        "description": "Technical, precise, and academically rigorous explanation.",
        "prompt": "You are a research scientist. Explain '{topic}' with technical precision, referencing core mechanisms, principles, and formal concepts."
    },
    "📖 Storytelling": {
        "description": "Narrative-driven format following characters or a creative context.",
        "prompt": "Explain '{topic}' by telling an engaging creative story with characters or a narrative journey that illustrates how it works."
    },
    "🎙️ Interview (Q&A)": {
        "description": "Conversational Q&A format between an interviewer and an domain expert.",
        "prompt": "Explain '{topic}' as an interview script between a curious journalist and an expert, asking 3 key questions and providing insightful answers."
    }
}


# 6. Response Generation & Output Display

if generate_button:
    # Validation checks
    if not api_key.strip():
        st.warning("⚠️ Please enter a valid Groq API Key in the sidebar.")
    elif not topic.strip():
        st.warning("⚠️ Please enter a topic before generating responses.")
    else:
        # Initialize Groq Client
        client = Groq(api_key=api_key)

        st.divider()
        st.subheader(f"Results for: *{topic}*")

        # Tabs for clean visual comparison
        tabs = st.tabs(list(PROMPT_TECHNIQUES.keys()))

        for tab, (technique_name, details) in zip(tabs, PROMPT_TECHNIQUES.items()):
            with tab:
                st.caption(f"**Strategy:** {details['description']}")
                
                # Format the system/user prompt
                formatted_prompt = details["prompt"].format(topic=topic)
                
                with st.spinner(f"Generating {technique_name} response..."):
                    try:
                        response = client.chat.completions.create(
                            model=model_choice,
                            messages=[
                                {"role": "user", "content": formatted_prompt}
                            ],
                            temperature=0.7,
                            max_tokens=800
                        )
                        
                        # Output generated response
                        content = response.choices[0].message.content
                        st.markdown(content)
                        
                    except Exception as e:
                        st.error(f"Error generating response: {e}")


# Footer / Info Section

st.markdown("---")
st.markdown("💡 **Tip:** Notice how changing the system instruction alters tone, complexity, visual structure, and depth for the exact same underlying subject.")