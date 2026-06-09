import streamlit as st
from agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain
)

st.set_page_config(page_title="AI Research Assistant")

st.title("Multi-Agent Research Assistant")

topic = st.text_input(
    "Enter Research Topic",
    placeholder="Artificial General Intelligence"
)

if st.button("Generate Report"):

    if topic:

        with st.spinner("Searching..."):
            search_agent = build_search_agent()

            search_result = search_agent.invoke({
                "messages":[
                    ("user",f"Find information about {topic}")
                ]
            })

        st.success("Search Complete")

        with st.expander("Search Results"):
            st.write(
                search_result["messages"][-1].content
            )

        with st.spinner("Reading Sources..."):
            reader_agent = build_reader_agent()

            reader_result = reader_agent.invoke({
                "messages":[
                    ("user",
                     search_result["messages"][-1].content)
                ]
            })

        st.success("Content Extracted")

        with st.expander("Reader Output"):
            st.write(
                reader_result["messages"][-1].content
            )

        with st.spinner("Writing Report..."):

            report = writer_chain.invoke({
                "topic": topic,
                "research":
                reader_result["messages"][-1].content
            })

        st.subheader("Final Report")
        st.markdown(report)

        with st.spinner("Reviewing Report..."):

            feedback = critic_chain.invoke({
                "report": report
            })

        st.subheader("Critic Feedback")
        st.markdown(feedback)

    else:
        st.warning("Enter a topic")