import streamlit as st
from html import escape
from src.database.db import create_attendance


def show_attendance_result(df, logs):
    st.markdown("""
        <style>
            div[data-testid="stDialog"] [role="dialog"] {
                background: #ffffff !important;
                background-color: #ffffff !important;
                color: #111827 !important;
                border-radius: 20px !important;
            }

            div[data-testid="stDialog"] [role="dialog"] * {
                color: #111827;
            }

            div[data-testid="stDialog"] [data-testid="stMarkdownContainer"] p {
                color: #4b5563 !important;
                font-size: 1.05rem;
            }

            .attendance-report-table {
                width: 100%;
                border-collapse: collapse;
                margin: 12px 0 18px;
                font-family: 'Outfit', sans-serif;
                border: 1px solid #dfe3ea;
                border-radius: 12px;
                overflow: hidden;
            }

            .attendance-report-table th {
                background: #f8fafc;
                color: #6b7280 !important;
                text-align: left;
                font-weight: 700;
                padding: 12px 16px;
                border-bottom: 1px solid #dfe3ea;
            }

            .attendance-report-table td {
                padding: 12px 16px;
                border-bottom: 1px solid #e5e7eb;
                background: #ffffff;
            }

            .attendance-report-table tr:last-child td {
                border-bottom: none;
            }

            .attendance-present,
            .attendance-absent {
                font-weight: 700;
            }

            .attendance-present {
                color: #16a34a !important;
            }

            .attendance-absent {
                color: #dc2626 !important;
            }

            div[data-testid="stDialog"] button[kind="secondary"] {
                background: #eb459e !important;
                color: #ffffff !important;
            }

            div[data-testid="stDialog"] button[kind="primary"] {
                background: #5865f2 !important;
                color: #ffffff !important;
            }

            div[data-testid="stDialog"] button[kind="secondary"] *,
            div[data-testid="stDialog"] button[kind="primary"] * {
                color: #ffffff !important;
            }

            .attendance-action-row {
                display: flex;
                justify-content: flex-end;
                gap: 8px;
                margin-top: -48px;
                margin-bottom: 14px;
            }

            div[data-testid="stDialog"] [data-testid="stDownloadButton"] button {
                background: #5865f2 !important;
                color: #ffffff !important;
                border-radius: 999px !important;
                padding: 8px 14px !important;
                min-width: 48px;
            }
        </style>
    """, unsafe_allow_html=True)

    st.write('Please review the detected attendance before confirming.')

    if 'attendance_report_search_open' not in st.session_state:
        st.session_state.attendance_report_search_open = False
    if 'attendance_report_view_mode' not in st.session_state:
        st.session_state.attendance_report_view_mode = 'cards'

    action_gap, view_col, download_col, search_col = st.columns([6, 1, 1, 1])

    with view_col:
        if st.button('', icon=':material/visibility:', key='attendance_view', width='stretch', type='primary'):
            st.session_state.attendance_report_view_mode = (
                'table'
                if st.session_state.attendance_report_view_mode == 'cards'
                else 'cards'
            )

    with download_col:
        st.download_button(
            '',
            data=df.to_csv(index=False).encode('utf-8'),
            file_name='attendance_report.csv',
            mime='text/csv',
            icon=':material/download:',
            key='attendance_download',
            width='stretch'
        )

    with search_col:
        if st.button('', icon=':material/search:', key='attendance_search', width='stretch', type='primary'):
            st.session_state.attendance_report_search_open = (
                not st.session_state.attendance_report_search_open
            )

    search_query = ""
    if st.session_state.attendance_report_search_open:
        search_query = st.text_input(
            'Search attendance',
            placeholder='Name, ID, source, or status',
            key='attendance_report_search'
        )

    if search_query:
        query = search_query.strip().lower()
        visible_df = df[
            df.apply(
                lambda row: any(query in str(value).lower() for value in row),
                axis=1
            )
        ]
    else:
        visible_df = df

    if st.session_state.attendance_report_view_mode == 'table':
        st.dataframe(visible_df, hide_index=True, width='stretch')
    else:
        table_rows = []
        for _, row in visible_df.iterrows():
            name = escape(str(row.get("Name", "")))
            student_id = escape(str(row.get("Id", "")))
            source_value = str(row.get("Source", "_"))
            source = escape("—" if source_value == "_" else source_value)
            status = str(row.get("Status", ""))
            is_present = "Present" in status
            status_class = "attendance-present" if is_present else "attendance-absent"
            status_text = "Present" if is_present else "Absent"
            status_icon = "&#10003;" if is_present else "&#10005;"

            table_rows.append(
                f"<tr>"
                f"<td>{name}</td>"
                f"<td>{student_id}</td>"
                f"<td>{source}</td>"
                f"<td><span class=\"{status_class}\">{status_icon} {status_text}</span></td>"
                f"</tr>"
            )

        st.markdown(
            "<table class=\"attendance-report-table\">"
            "<thead><tr><th>Name</th><th>ID</th><th>Source</th><th>Status</th></tr></thead>"
            f"<tbody>{''.join(table_rows)}</tbody>"
            "</table>",
            unsafe_allow_html=True
        )

    col1, col2 = st.columns(2)

    with col1:
        if st.button('Discard', width='stretch'):
            st.session_state.voice_attendence_results = None
            st.session_state.attendance_images = []
            st.rerun()

    with col2:
        if st.button('Confirm & Save', width='stretch', type='primary'):
            try:
                create_attendance(logs)
                st.toast("Attendance taken")
                st.session_state.attendance_images = []
                st.session_state.voice_attendence_results = None
                st.rerun()
            except Exception as e:
                st.error(f'Sync failed: {e} ')  


@st.dialog("Attendance Report")
def attendance_result_dialog(df, logs):
    show_attendance_result(df, logs)


  
                    

          

   