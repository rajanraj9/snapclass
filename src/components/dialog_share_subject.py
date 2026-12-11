import streamlit as st
import segno
import io


@st.dialog("Share Class Link")
def share_subject_dialog(subject_name, subject_code):
    app_domain = "snapclass-main-aiml.streamlit.app"
    join_url = f"{app_domain}/?join-code={subject_code}"

    st.markdown("""
        <style>
            div[data-testid="stDialog"] [role="dialog"] {
                background-color: #ffffff !important;
                color: #111827 !important;
            }

            div[data-testid="stDialog"] [role="dialog"] * {
                color: #111827;
            }

            div[data-testid="stDialog"] [data-testid="stCodeBlock"],
            div[data-testid="stDialog"] [data-testid="stCodeBlock"] > div,
            div[data-testid="stDialog"] pre {
                background: #f3f4f6 !important;
                background-color: #f3f4f6 !important;
            }

            div[data-testid="stDialog"] pre,
            div[data-testid="stDialog"] pre code,
            div[data-testid="stDialog"] pre code span,
            div[data-testid="stDialog"] [data-testid="stCodeBlock"] * {
                color: #111827 !important;
                -webkit-text-fill-color: #111827 !important;
            }

        </style>
    """, unsafe_allow_html=True)

    st.header("Scan to Join")

    qr = segno.make(join_url)

    out = io.BytesIO()

    qr.save(out, kind='png', scale=10, border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Copy Link")
        for value in (join_url, subject_code):
            st.code(value, language=None)
        st.info('Copy this link to share on Whatsapp or Email')

    with col2:
        st.markdown("### Scan to Join")
        st.image(out.getvalue(), caption='QRCODE for class joining')
