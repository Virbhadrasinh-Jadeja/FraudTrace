import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx
import io
from pathlib import Path

from analyzer import analyze_transactions
from evidence import collect_evidence, verify_evidence

st.set_page_config(
    page_title="FraudTrace",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}
[data-testid="stSidebar"] {
    background-color: #111827;
}
[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ FraudTrace")
st.caption("Financial Cybercrime Investigation System")

st.sidebar.header("Case Management")

case_id = st.sidebar.text_input(
    "Case ID", "CF-2026-001"
)

investigator = st.sidebar.text_input(
    "Investigator", "Virbhadrasinh Jadeja"
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Transaction Evidence",
    type=["csv"]
)

if uploaded_file is not None:
    raw_data = uploaded_file.getvalue()
    filename = uploaded_file.name
else:
    path = Path(__file__).parent / "data" / "transactions.csv"
    raw_data = path.read_bytes()
    filename = path.name

evidence = collect_evidence(raw_data, filename)

try:
    df = pd.read_csv(io.BytesIO(raw_data))

    required = {
        "transaction_id", "timestamp", "sender",
        "receiver", "amount", "method", "location"
    }

    if not required.issubset(df.columns):
        st.error("Invalid transaction CSV format.")
        st.stop()

    df["amount"] = pd.to_numeric(df["amount"], errors="raise")

    if df.empty or df["amount"].isna().any() or (df["amount"] <= 0).any():
        st.error("Transaction amounts must be positive.")
        st.stop()

    df = analyze_transactions(df)

except Exception as error:
    st.error(f"Unable to analyze evidence: {error}")
    st.stop()

flagged = df[df["risk_level"] != "LOW"]

st.info("Investigation workspace | Educational simulation")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Transactions", len(df))
c2.metric("Transaction Volume", f"₹{df['amount'].sum():,.0f}")
c3.metric("Flagged Transactions", len(flagged))
c4.metric("High Risk", len(df[df["risk_level"] == "HIGH"]))

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Money Flow",
    "Timeline",
    "Digital Evidence",
    "Case Report"
])

with tab1:
    st.subheader("Transaction Investigation")

    risk_filter = st.multiselect(
        "Filter Risk Level",
        ["LOW", "MEDIUM", "HIGH"],
        default=["LOW", "MEDIUM", "HIGH"]
    )

    st.dataframe(
        df[df["risk_level"].isin(risk_filter)],
        use_container_width=True,
        hide_index=True
    )

    fig = px.pie(
        df,
        names="risk_level",
        title="Transaction Risk Distribution",
        color="risk_level",
        color_discrete_map={
            "LOW": "#22C55E",
            "MEDIUM": "#F59E0B",
            "HIGH": "#EF4444"
        },
        hole=0.5
    )

    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Money Transfer Network")

    graph = nx.DiGraph()

    grouped = df.groupby(
        ["sender", "receiver"], as_index=False
    )["amount"].sum()

    for _, row in grouped.iterrows():
        graph.add_edge(
            row["sender"],
            row["receiver"],
            amount=row["amount"]
        )

    pos = nx.spring_layout(graph, seed=42)
    fig = go.Figure()

    for sender, receiver, details in graph.edges(data=True):
        x0, y0 = pos[sender]
        x1, y1 = pos[receiver]

        fig.add_annotation(
            x=x1, y=y1,
            ax=x0, ay=y0,
            xref="x", yref="y",
            axref="x", ayref="y",
            showarrow=True,
            arrowhead=3,
            arrowwidth=2,
            arrowcolor="#64748B",
            standoff=12
        )

        fig.add_annotation(
            x=(x0+x1)/2,
            y=(y0+y1)/2,
            text=f"₹{details['amount']:,.0f}",
            showarrow=False,
            font=dict(size=10)
        )

    fig.add_trace(go.Scatter(
        x=[pos[n][0] for n in graph.nodes()],
        y=[pos[n][1] for n in graph.nodes()],
        text=list(graph.nodes()),
        mode="markers+text",
        textposition="top center",
        marker=dict(size=24, color="#38BDF8")
    ))

    fig.update_layout(
        template="plotly_dark",
        height=600,
        showlegend=False,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False)
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Account Analysis")

    incoming = df.groupby("receiver")["amount"].sum()
    outgoing = df.groupby("sender")["amount"].sum()

    accounts = pd.concat(
        [incoming.rename("Incoming"),
         outgoing.rename("Outgoing")],
        axis=1
    ).fillna(0)

    accounts.index.name = "Account"

    st.dataframe(accounts, use_container_width=True)

with tab3:
    st.subheader("Transaction Timeline")

    fig = px.scatter(
        df,
        x="timestamp",
        y="amount",
        color="risk_level",
        hover_data=["transaction_id", "sender", "receiver"],
        title="Chronological Transaction Analysis",
        color_discrete_map={
            "LOW": "#22C55E",
            "MEDIUM": "#F59E0B",
            "HIGH": "#EF4444"
        }
    )

    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df, use_container_width=True)

with tab4:
    st.subheader("Digital Evidence Management")

    st.write("Evidence File:", evidence["filename"])
    st.write("File Size:", evidence["file_size"], "bytes")
    st.write("Algorithm:", evidence["algorithm"])
    st.write("Collection Time (UTC):", evidence["timestamp"])

    st.code(evidence["hash"])

    original_hash = st.text_input(
        "Enter previously recorded SHA-256 hash"
    )

    if st.button("Verify Evidence"):
        if not original_hash.strip():
            st.warning("Enter a reference hash first.")
        elif verify_evidence(raw_data, original_hash.strip().lower()):
            st.success("Integrity Verified: Hashes Match")
        else:
            st.error("Integrity Warning: Hashes Do Not Match")

with tab5:
    st.subheader("Investigation Report")

    report = f"""
FRAUDTRACE INVESTIGATION REPORT
================================

Case ID: {case_id}
Investigator: {investigator}
Evidence: {filename}

Total Transactions: {len(df)}
Transaction Volume: INR {df['amount'].sum():,.2f}
Flagged Transactions: {len(flagged)}
High Risk Transactions: {len(df[df['risk_level'] == 'HIGH'])}

Evidence SHA-256:
{evidence['hash']}

INVESTIGATION FINDINGS
---------------------
{flagged[['transaction_id', 'sender', 'receiver',
'amount', 'risk_level', 'risk_reason']].to_string(index=False)}

LIMITATIONS
-----------
Educational simulation using rule-based detection.
Risk indicators require further investigation.
Flagged transactions are not proof of fraud.
"""

    st.text_area("Generated Report", report, height=450)

    st.download_button(
        "Download Investigation Report",
        report,
        file_name=f"{case_id}_report.txt",
        mime="text/plain"
    )

st.sidebar.divider()
st.sidebar.caption("FraudTrace v1.0")
st.sidebar.caption("Developed by Virbhadrasinh Jadeja")