import re
import streamlit as st

st.set_page_config(
    page_title="Oracle DBA Copilot",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded",
)

ORACLE_ERRORS = {
    "ORA-00942": {
        "title": "Table or view does not exist",
        "category": "Object access",
        "meaning": "The specified table or view does not exist, or the current user cannot access it.",
        "causes": [
            "The table or view name is misspelled.",
            "The object belongs to another schema.",
            "The object does not exist in the connected database.",
            "The current user may not have the required privileges.",
        ],
        "checks": [
            "Check the spelling of the table or view name.",
            "Confirm the correct schema is being referenced.",
            "Ask an authorised DBA to verify that the object exists.",
            "Ask an authorised DBA to check the current user's privileges.",
        ],
        "example": "SELECT * FROM HR.EMPLOYEES;",
        "note": "The example is illustrative. Confirm the schema and object name in your own environment.",
    },
    "ORA-00001": {
        "title": "Unique constraint violated",
        "category": "Data integrity",
        "meaning": "An INSERT or UPDATE attempted to create a value that duplicates a value protected by a unique constraint.",
        "causes": [
            "A value already exists in a column that must be unique.",
            "A combination of values already exists under a composite unique constraint.",
            "The application submitted the same record more than once.",
        ],
        "checks": [
            "Identify the constraint name shown in the full error message.",
            "Check for an existing row with the conflicting value.",
            "Review all columns covered by the unique constraint.",
            "Do not disable or drop a constraint without an approved change.",
        ],
        "example": "SELECT employee_id FROM employees WHERE employee_id = 100;",
        "note": "Use the actual table, column and conflicting value from your error context.",
    },
    "ORA-01017": {
        "title": "Invalid username or password",
        "category": "Authentication",
        "meaning": "Oracle rejected the supplied authentication details.",
        "causes": [
            "The username is incorrect.",
            "The password is incorrect.",
            "The application is using credentials for the wrong environment or account.",
        ],
        "checks": [
            "Verify the username carefully.",
            "Use your organisation's approved password verification or reset process.",
            "Confirm that the application targets the intended database.",
            "Never paste passwords, wallet contents or connection secrets into a chat or source file.",
        ],
        "example": "Check the configured username and target service without exposing the password.",
        "note": "Do not share credentials when asking for help.",
    },
    "ORA-12154": {
        "title": "Could not resolve connect identifier",
        "category": "Connectivity / naming",
        "meaning": "Oracle Net could not resolve the connect identifier supplied for the database connection.",
        "causes": [
            "The connect identifier or service alias is misspelled.",
            "The Oracle Net naming configuration is missing or incorrect.",
            "The application is using a different configuration location than expected.",
        ],
        "checks": [
            "Check the connect identifier for spelling errors.",
            "Ask an authorised DBA to verify the Oracle Net naming configuration.",
            "Confirm which configuration location the application is using.",
            "Follow your organisation's approved connection troubleshooting process.",
        ],
        "example": "Connect identifier: MYDB_SERVICE",
        "note": "This is a placeholder alias, not a real database connection string.",
    },
}

def normalise_code(value: str) -> str:
    return value.strip().upper()

def valid_code(value: str) -> bool:
    return bool(re.fullmatch(r"ORA-\d{5}", normalise_code(value)))

def render_error(code: str):
    item = ORACLE_ERRORS[code]
    st.subheader(f"{code} — {item['title']}")
    st.caption(f"Category: {item['category']}")
    st.markdown("**What it means**")
    st.write(item["meaning"])
    left, right = st.columns(2)
    with left:
        st.markdown("**Possible causes**")
        for cause in item["causes"]:
            st.markdown(f"- {cause}")
    with right:
        st.markdown("**Suggested checks**")
        for check in item["checks"]:
            st.markdown(f"- {check}")
    with st.expander("Illustrative example / extra note"):
        st.code(item["example"])
        st.info(item["note"])

st.title("🛠️ Oracle DBA Copilot")
st.caption("A beginner-friendly Oracle troubleshooting knowledge assistant")

with st.sidebar:
    st.header("Navigation")
    page = st.radio(
        "Choose a section",
        ["Dashboard", "Error Explainer", "Error Library", "SQL Safety Checker", "About"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Version 1.0 · Sample knowledge base")
    st.warning("No Oracle database connection or AI model is enabled in this version.")

if page == "Dashboard":
    st.header("Dashboard")
    st.write("Explore common Oracle errors and learn a safe troubleshooting workflow.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Sample errors", len(ORACLE_ERRORS))
    c2.metric("Tools", "4")
    c3.metric("Database connection", "Not connected")
    st.subheader("Available sample errors")
    for code, item in ORACLE_ERRORS.items():
        with st.container(border=True):
            st.markdown(f"**{code} — {item['title']}**")
            st.caption(item["category"])
            st.write(item["meaning"])
    st.info("Start with Error Explainer and enter an error code such as ORA-00942.")

elif page == "Error Explainer":
    st.header("Oracle Error Explainer")
    code_input = st.text_input("Enter an Oracle error code", placeholder="Example: ORA-00942")
    if st.button("Explain error", type="primary"):
        code = normalise_code(code_input)
        if not valid_code(code):
            st.error("Invalid format. Use ORA- followed by five digits, for example ORA-00942.")
        elif code not in ORACLE_ERRORS:
            st.warning(f"{code} is not included in this starter knowledge base. That does not mean it is an invalid Oracle error.")
            st.caption("This version contains only the sample errors listed in Error Library.")
        else:
            render_error(code)
    st.divider()
    st.caption("Tip: Copy only the ORA error code. Do not paste passwords, personal data or confidential production logs.")

elif page == "Error Library":
    st.header("Sample Error Library")
    search = st.text_input("Filter by code, title, category or meaning", placeholder="Try authentication or ORA-00001")
    filtered = []
    for code, item in ORACLE_ERRORS.items():
        searchable = " ".join([code, item["title"], item["category"], item["meaning"]]).lower()
        if search.lower() in searchable:
            filtered.append((code, item))
    st.write(f"{len(filtered)} of {len(ORACLE_ERRORS)} sample records")
    if not filtered:
        st.info("No matching sample records.")
    for code, item in filtered:
        with st.expander(f"{code} — {item['title']}"):
            st.markdown(f"**Category:** {item['category']}")
            st.write(item["meaning"])
            st.markdown("**Causes**")
            for cause in item["causes"]:
                st.markdown(f"- {cause}")
            st.markdown("**Suggested checks**")
            for check in item["checks"]:
                st.markdown(f"- {check}")

elif page == "SQL Safety Checker":
    st.header("SQL Safety Checker")
    st.write("Paste a SQL statement to check for potentially risky keywords. This is a simple educational filter, not a full SQL parser or security guarantee.")
    sql = st.text_area("SQL statement", placeholder="SELECT * FROM employees;", height=160)
    if st.button("Check SQL"):
        if not sql.strip():
            st.warning("Enter a SQL statement first.")
        else:
            # Remove simple comments before checking. This is intentionally conservative,
            # but not a complete SQL parser and must not be used as a security boundary.
            cleaned = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
            cleaned = re.sub(r"--[^\n]*", " ", cleaned)
            tokens = re.findall(r"[A-Za-z_]+", cleaned.upper())
            risky = {"INSERT", "UPDATE", "DELETE", "MERGE", "DROP", "ALTER", "TRUNCATE", "CREATE", "GRANT", "REVOKE", "EXEC", "EXECUTE"}
            found = sorted(set(tokens) & risky)
            if found:
                st.error("Potentially modifying or administrative SQL keywords detected: " + ", ".join(found))
                st.write("Do not run this statement based only on this result. Review it with an authorised DBA and follow change approval procedures.")
            else:
                st.success("No keywords from this simple risk list were detected.")
                st.write("This does NOT prove the statement is safe or read-only. Review views, functions, procedures, privileges and database-specific behaviour before execution.")
            st.caption("This checker does not execute SQL, connect to Oracle, parse all SQL syntax or guarantee safety.")

elif page == "About":
    st.header("About this application")
    st.markdown("""
**Oracle DBA Copilot — Starter Version**

This application is a small portfolio and learning project. It currently provides:
- A built-in sample knowledge base containing four Oracle error records.
- Search and explanation of those sample errors.
- A basic educational SQL keyword checker.

**Current limitations**
- It does not connect to an Oracle database.
- It does not call an LLM or provide model-generated answers.
- It does not retrieve live Oracle documentation.
- It does not execute SQL or change database objects.
- Its sample explanations are not a complete Oracle reference.

**Planned development**
1. Add a larger, verified Oracle error knowledge base.
2. Add official Oracle documentation search with citations.
3. Add a local or hosted language model integration, subject to model licence and hosting limits.
4. Add retrieval-augmented generation (RAG) and evaluation.
5. Add read-only database connectivity only after secure configuration and explicit safeguards.
""")
    st.success("This version runs without API keys and has no third-party Python dependencies.")
