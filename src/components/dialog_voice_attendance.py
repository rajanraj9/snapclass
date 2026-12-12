
from datetime import datetime, timedelta, timezone
import streamlit as st
import pandas as pd
import numpy as np

from src.pipelines.voice_pipeline import process_bulk_audio
from src.database.config import supabase
from src.components.dialog_attendance_results import show_attendance_result


@st.dialog('Voice Attendance')
def voice_attendance_dialog(selected_subject_id):

    st.write(
        'Record audio of students saying I am present. '
        'Then AI will recognize the students.'
    )

    audio_data = st.audio_input("Record classroom audio")

    if st.button('Analyze Audio', width='stretch', type='primary'):

        if audio_data is None:
            st.warning("Please record your voice first!")
            return

        with st.spinner('Processing Audio data'):

            enrolled_res = (
                supabase.table('subject_students')
                .select("*, students(*)")
                .eq('subject_id', selected_subject_id)
                .execute()
            )

            enrolled_students = enrolled_res.data

            if not enrolled_students:
                st.warning('No students enrolled in this course')
                return

            candidates_dict = {
                s['students']['student_id']: np.asarray(
                    s['students']['voice_embedding'],
                    dtype=np.float32
                )
                for s in enrolled_students
                if s.get('students') and s['students'].get('voice_embedding')
            }

            if not candidates_dict:
                st.error('No enrolled students have voice profiles registered')
                return

            audio_bytes = audio_data.read()

            detected_scores = process_bulk_audio(
                audio_bytes,
                candidates_dict
            )

            results = []
            attendance_to_log = []

            india_timezone = timezone(timedelta(hours=5, minutes=30))
            current_timestamp = datetime.now(india_timezone).isoformat(timespec='seconds')

            for node in enrolled_students:

                student = node['students']

                score = detected_scores.get(
                    student['student_id'], 0.0
                )

                is_present = bool(score > 0)

                results.append({
                    "Name": student['name'],
                    "Id": student['student_id'],
                    "Source": score if is_present else "_",
                    "Status": "✅ Present" if is_present else "❌ Absent"
                })

                attendance_to_log.append({
                    'student_id': student['student_id'],
                    'subject_id': selected_subject_id,
                    'timestamp': current_timestamp,
                    'is_present': is_present
                })

            # FIX: Store DataFrame and logs as a tuple
            df_results = pd.DataFrame(results)

            st.session_state.voice_attendence_results = (
                df_results,
                attendance_to_log
            )

    # Display attendance results
    voice_results = st.session_state.get(
        'voice_attendence_results'
    )

    if voice_results is not None:

        df_results, logs = voice_results

        if not df_results.empty:
            st.divider()
            show_attendance_result(df_results, logs)
