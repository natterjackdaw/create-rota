import streamlit as st

import src.control_rota as cr
import src.date_utils as dutils
import src.data_table_help as dth


def main():

    if 'rota_dict' not in st.session_state:
        st.session_state['rota_dict'] = None

    if 'rota_dates' not in st.session_state:
        st.session_state['rota_dates'] = None

    if 'results_table' not in st.session_state:
        st.session_state['results_table'] = None

    st.header("Team Rota Planner")

    instructions = """
    Please use the options in the sidebar to control what the rota looks like.

    If you have any problems or would like to expand the scope of this app,
    please submit an Issue on GitHub.
    """

    st.markdown(instructions)

    with st.sidebar:

        cr.timings_go_box()

        # st.write(st.session_state['rota_dict'])


    tabs = st.tabs([
        "1. Confirm dates",
        "2. Add people",
        "3. Results"
    ])

    with tabs[0]:

        if st.session_state['rota_dict'] is None:
            st.markdown(
                """
                :material/arrow_back: 
                To continue, open sidebar and submit the dates that you want to cover.
                """)
        
        else:

            rota_dates = dutils.return_rota_dates(
                st.session_state['rota_dict']['start_date'],
                st.session_state['rota_dict']['end_date'],
                st.session_state['rota_dict']['allowed_days']
            )

            st.button(
                label='Create empty rota', 
                shortcut="Cmd+Shift+E", 
                icon=":material/arrow_forward:",
                on_click=cr.update_state,
                args=['rota_dates', rota_dates]
            )

        if st.session_state['rota_dates']:

            empty_table = dth.create_empty_table_from_dates(
                st.session_state['rota_dates']
            )

            st.session_state['results_table'] = empty_table

            st.markdown(
                """
                **Delete** rows with dates that do not need covering,
                such as bank holidays and Team Away days.

                **Add** any additional dates, if you plan to do some bonus
                days that need covering.

                When you are happy with the dates, press `Confirm dates`
                below the table - .
                """
            )

            edited_empty_table = st.data_editor(
                st.session_state['results_table'],
                num_rows="dynamic",
                disabled=['Name', 'Date'],
                column_config={
                    "Date": st.column_config.DateColumn(
                        format='dddd DD MMMM YY'
                    )
                }
            )

            st.button(
                label='Confirm dates',
                shortcut='Cmd+Shift+S',
                icon=':material/update:',
                on_click=cr.update_state,
                args=["results_table", edited_empty_table]
            )

            

if __name__ == "__main__":
    main()
