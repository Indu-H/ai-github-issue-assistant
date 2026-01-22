import streamlit as st
import requests

st.set_page_config(page_title="AI-Powered GitHub Issue Assistant")

st.title("AI-Powered GitHub Issue Assistant")

st.write("Enter a public GitHub repository URL and an issue number.")

repo_url = st.text_input("GitHub Repository URL")
issue_number = st.text_input("Issue Number")

if st.button("Analyze Issue"):
    if not repo_url or not issue_number:
        st.error("Please enter both repository URL and issue number.")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:5000/analyze",
                json={
                    "repo_url": repo_url.strip(),
                    "issue_number": issue_number.strip()
                },
                timeout=30
            )

            data = response.json()

            if "result" in data:
                st.subheader("Analysis Result")
                st.json(data["result"])
            else:
                st.error("Unexpected response from backend.")

        except requests.exceptions.JSONDecodeError:
            st.error("Backend did not return valid JSON. Check Flask terminal.")

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running. Start it using: python app.py")

        except Exception as e:
            st.error(str(e))
