
import streamlit as st

from langchain_config import (
    llm_chain,
    get_summary
)

# Page configuration
st.set_page_config(
    page_title="Equity Research News Tool",
    page_icon="📰",
    layout="wide"
)

# Application heading
st.title("📰 Equity Research News Tool")

st.write(
    "Retrieve and summarize recent news using Groq AI."
)

st.markdown("---")

# Research query input
query = st.text_input(
    "Research Query",
    placeholder="Enter a company, industry, or market topic"
)

# Get News button
if st.button("🔍 Get News", type="primary"):

    if query.strip():

        try:

            # Retrieve articles
            with st.spinner("Retrieving news articles..."):

                summaries = get_summary(query)

            if summaries:

                # Generate AI summary
                with st.spinner("Generating news summary..."):

                    response = llm_chain.invoke({
                        "query": query,
                        "summaries": summaries
                    })

                # Display result
                st.success("Research completed!")

                st.subheader("📊 News Summary")

                st.markdown(response)

                # Display original article information
                with st.expander("📚 View Retrieved Articles"):

                    st.text(summaries)

            else:

                st.warning(
                    "No relevant news articles found."
                )

        except Exception as e:

             st.error("Application Error")

             st.exception(e)

             print("ERROR DETAILS:", repr(e))

    else:

        st.warning(
            "Please enter a research query."
        )

st.markdown("---")

st.caption(
    "Developed using Python, Streamlit, LangChain, "
    "Groq API and NewsAPI."
)
