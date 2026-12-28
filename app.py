import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

from utils import get_video_id,get_transcript

# Load environment variables
load_dotenv()

# Configure the supported Google Gen AI client.
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def summarize_text(transcript):

    prompt = f"""
        You are an expert teacher and mentor.

        I will provide a YouTube video (or its transcript). Your task is to thoroughly explain everything taught in the video in a beginner-friendly way.

        Requirements:

        Watch/read and analyze the entire content before explaining.
        Explain every concept in simple and easy-to-understand language as if teaching a complete beginner.
        Do not skip any topic, even if it seems obvious or basic.
        If the video contains code:
        Explain every line of code.
        Explain why it is written.
        Explain inputs, outputs, variables, functions, classes, libraries, and APIs used.
        Explain alternative approaches when relevant.
        If the video contains mathematical formulas:
        Explain the formula.
        Explain each symbol.
        Show how the formula works with examples.
        If the video contains algorithms:
        Explain the intuition first.
        Then explain the step-by-step process.
        Include time and space complexity if applicable.
        If the video contains AI/ML/LLM concepts:
        Explain the theory.
        Explain the practical implementation.
        Explain real-world applications.
        Whenever a technical term appears, define it in simple words before using it.
        Use examples, analogies, and real-world scenarios wherever possible.
        Create diagrams using ASCII art when helpful.
        Identify any assumptions made by the instructor and explain them.
        Fill in missing background knowledge that the instructor assumes viewers already know.
        Organize the explanation into sections with clear headings.
        At the end of each section, provide:
        Key Takeaways
        Common Mistakes
        Interview Questions (if relevant)
        After covering the entire video, provide:
        A complete summary
        Important concepts checklist
        Prerequisites required
        Recommended next topics to learn
        If the video is long, explain it chapter-by-chapter in the order it appears.
        Never summarize too aggressively. Cover all important details from the video.
        If any statement in the video is incorrect or outdated, point it out and provide the correct explanation.
        If the transcript is unclear or missing information, infer the most likely meaning and clearly mention that it is an inference.
        The goal is that after reading your explanation, someone should not need to watch the original video to understand the material.
    Transcript:
    {transcript}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text


# ---------------- Streamlit UI ----------------

st.set_page_config(
    page_title="YouTube Study Notes",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --ink: #17231f; --muted: #687770; --green: #237b5b; --line: #e5ebe7; }
    .stApp { background: #f7f9f7; color: var(--ink); }
    [data-testid="stHeader"] { background: transparent; }
    .block-container { max-width: 1060px; padding-top: 2.4rem; padding-bottom: 4rem; }
    h1, h2, h3 { font-family: 'Manrope', sans-serif; color: var(--ink); letter-spacing: -0.035em; }
    p, label, input, button { font-family: 'DM Sans', sans-serif; }
    .eyebrow { color: var(--green); font-size: .76rem; font-weight: 700; letter-spacing: .13em; text-transform: uppercase; margin-bottom: .55rem; }
    .hero-title { font: 800 clamp(2.35rem, 5vw, 3.45rem)/1.08 'Manrope', sans-serif; letter-spacing: -.06em; color: var(--ink); margin: 0; }
    .hero-copy { max-width: 620px; margin-top: .9rem; color: var(--muted); font-size: 1.08rem; line-height: 1.65; }
    [data-testid="stForm"] { background: #fff; border: 1px solid var(--line); border-radius: 18px; padding: 1.45rem 1.55rem; box-shadow: 0 8px 28px rgba(31, 57, 45, .035); }
    .stTextInput > label { font-weight: 600; color: var(--ink); }
    .stTextInput input { border-radius: 10px; border-color: #dce5df; min-height: 46px; }
    .stButton > button { border-radius: 10px; min-height: 46px; font-weight: 700; padding: 0 1.25rem; }
    .hint { color: var(--muted); font-size: .88rem; padding-top: .1rem; }
    .result-heading { font: 700 1.5rem 'Manrope', sans-serif; letter-spacing: -.035em; margin: .15rem 0 .7rem; }
    [data-testid="stExpander"] { border: 1px solid var(--line); border-radius: 12px; background: white; }
    @media (max-width: 640px) { .block-container { padding: 1.4rem 1rem 3rem; } [data-testid="stForm"] { padding: 1.1rem; } }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="eyebrow">Your personal video study companion</div><h1 class="hero-title">Learn more from every video.</h1><p class="hero-copy">Turn a YouTube lesson into clear, detailed notes you can revisit at your own pace.</p>', unsafe_allow_html=True)
st.write("")

with st.container():
    with st.form("summarize_video", clear_on_submit=False):
        url = st.text_input(
            "YouTube video link",
            placeholder="https://www.youtube.com/watch?v=…",
            help="Paste a public YouTube video URL. The video needs captions or a transcript.",
        )
        left, right = st.columns([1, 2], vertical_alignment="center")
        with left:
            submitted = st.form_submit_button("Create study notes", type="primary", use_container_width=True)
        with right:
            st.markdown('<div class="hint">Detailed explanations, key takeaways, and a transcript you can reference.</div>', unsafe_allow_html=True)

if submitted:
    if not url.strip():
        st.warning("Add a YouTube link to get started.")
    else:
        try:
            video_id = get_video_id(url.strip())
            if not video_id:
                st.error("That link doesn’t look like a YouTube video. Try a youtube.com/watch or youtu.be link.")
            else:
                with st.status("Getting your study notes ready…", expanded=True) as status:
                    st.write("Finding the video transcript")
                    transcript = get_transcript(video_id)
                    st.write("Building a detailed, beginner-friendly explanation")
                    summary = summarize_text(transcript)
                    status.update(label="Your study notes are ready", state="complete", expanded=False)
                st.session_state["video_result"] = {
                    "video_id": video_id,
                    "transcript": transcript,
                    "summary": summary,
                }
        except Exception as e:
            st.error(f"We couldn’t create notes for this video: {e}")
            st.info("Check that the video has captions available, then try again.")

result = st.session_state.get("video_result")
if result:
    st.write("")
    st.markdown('<div class="result-heading">Your study notes</div>', unsafe_allow_html=True)
    preview, content = st.columns([.85, 1.7], gap="large")
    with preview:
        st.video(f"https://www.youtube.com/watch?v={result['video_id']}")
        st.caption("Source video")
        with st.expander("Read transcript"):
            st.write(result["transcript"])
    with content:
        st.markdown(result["summary"])
