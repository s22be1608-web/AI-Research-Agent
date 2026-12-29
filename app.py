import streamlit as st

from agent import research

st.set_page_config(page_title="Research Desk", page_icon="🔎", layout="centered")

st.markdown("""
<style>
.hero {background:#1f2a6b; border-radius:20px 20px 4px 4px; padding:2.4rem 2rem;
       border-bottom:8px solid #ffd84d; margin-bottom:1.5rem;}
.hero h1 {color:#fff; font-size:clamp(2rem,7vw,3.2rem); margin:0; padding:0;}
.hero p {color:#dfe3ff; margin:.6rem 0 0; font-size:1.05rem;}
</style>
<div class="hero"><h1>Research Desk</h1>
<p>Give me a topic. I’ll search the web and write you a sourced report.</p></div>
""", unsafe_allow_html=True)


def secret_key() -> str:
    try:
        return st.secrets.get("GEMINI_API_KEY", "")
    except FileNotFoundError:
        return ""


with st.sidebar:
    st.header("Settings")
    own_key = st.text_input("Your Gemini API key (optional)", type="password",
                            help="Use your own free key if the shared one is at its limit.")
    st.link_button("Get a free key", "https://aistudio.google.com/apikey")
    st.caption("On the free tier, Google may use your prompts to improve its products. "
               "Don’t enter private information.")

EXAMPLES = ["Solar energy in Pakistan", "AI in healthcare", "Future of remote work"]


def use_example():
    if st.session_state.example:
        st.session_state.topic = st.session_state.example


st.pills("Try an example", EXAMPLES, key="example", on_change=use_example)
topic = st.text_area("Research topic", key="topic", max_chars=300,
                     placeholder="How is climate change affecting farming in South Asia?")
depth = st.segmented_control("Report depth", ["Quick", "Standard", "Deep"],
                             default="Standard", help="Quick uses the least free quota.")

if st.button("Write my report", type="primary", width="stretch"):
    api_key = own_key.strip() or secret_key()
    if not topic.strip():
        st.warning("Type a research topic first.")
    elif not api_key:
        st.error("Add a Gemini API key in the sidebar, or in the app’s Secrets.")
    else:
        with st.status("Working on your report. This can take a few minutes.", expanded=True) as status:
            try:
                report, sources, model = research(topic.strip(), depth or "Standard",
                                                  api_key, notify=st.write)
                st.session_state.result = (report, sources, model)
                status.update(label="Report ready", state="complete", expanded=False)
            except Exception as error:
                st.session_state.pop("result", None)
                status.update(label="The report could not be written", state="error")
                st.error(str(error)[:500])

if "result" in st.session_state:
    report, sources, model = st.session_state.result
    links = "\n".join(f"- [{title}]({url})" for url, title in sources.items())
    report_tab, source_tab = st.tabs(["Report", f"Search results ({len(sources)})"])
    with report_tab:
        with st.container(border=True):
            st.markdown(report)
        st.caption(f"Written by {model}. AI can make mistakes, so check important facts.")
        st.download_button("Download report", f"{report}\n\n## Search results\n{links}",
                           file_name="research_report.md", on_click="ignore", width="stretch")
    with source_tab:
        st.markdown(links)
