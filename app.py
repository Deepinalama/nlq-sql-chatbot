import streamlit as st

from nlq_chatbot.database.connection import run_query
from nlq_chatbot.llm.client import generate_sql
from nlq_chatbot.security.sql_guard import is_safe_select

st.title("Database Chatbot")
st.write(
    "Type a question about your data below. The app will translate it to SQL, "
    "query the database, and display the results."
)

user_question = st.text_input(
    "What would you like to know?",
    placeholder="e.g., Show me all products in the Electronics category with stock less than 20",
)

if user_question:
    with st.spinner("Translating question to database code..."):
        try:
            generated_sql = generate_sql(user_question)

            st.markdown("Generated Query")
            st.code(generated_sql, language="sql")

            if not is_safe_select(generated_sql):
                st.error(
                    "This query was blocked because it isn't a safe, read-only SELECT statement. "
                    "Try rephrasing your question."
                )
            else:
                df_results = run_query(generated_sql)

                st.markdown("Query Results")
                if not df_results.empty:
                    st.dataframe(df_results, use_container_width=True)

                    numeric_cols = df_results.select_dtypes(include=["number"]).columns.tolist()
                    if len(numeric_cols) > 0 and len(df_results) > 1:
                        st.markdown("#### Visual Summary")
                        st.bar_chart(df_results[numeric_cols[0]])
                else:
                    st.info("The query executed successfully, but returned zero rows matching your criteria.")

        except Exception as error:
            st.error(f"An error occurred during execution: {error}")