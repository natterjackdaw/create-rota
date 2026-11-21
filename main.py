import streamlit as st
import time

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
        next_step_disabled=True       

    if 'step' not in st.session_state:
        st.session_state['step'] = None
        back_disabled=True
        next_step_disabled=True

    top_cols = st.columns(2)

    with top_cols[0]:
        st.header("Team Rota Planner")
    with top_cols[1]:
        st.button(
            label="Start again!",
            icon=":material/clear_all:",
            on_click=cr.clear_all_states
        )

    instructions = """
    Please use the options in the sidebar to control what the rota looks like.
    Don't worry if you need to remove bank holidays or add additional dates - 
    you can do this later - just enter the general rota pattern.

    If you have any problems or would like to expand the scope of this app,
    please submit an Issue on GitHub.
    """

    st.markdown(instructions)

    with st.sidebar:

        cr.timings_go_box()

        # st.write(st.session_state['rota_dict'])

    tab_titles = [
        "1. Confirm dates",
        "2. Add people",
        "3. Results"
    ]

    date_tab, people_tab, results_tab = st.tabs(
        tab_titles, key="step"
    )

    with date_tab:

        tab_num = 0
        st.text(tab_num)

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

            if st.session_state['results_table'] == empty_table:
                next_step_disabled=True

            st.markdown(
                """
                :wastebasket: **Delete** rows with dates that do not need covering,
                such as bank holidays and Team Away days. To do so, hover over
                the column to the left of the dates that you would like to 
                delete, tick the boxes that you wish to delete, and press the 
                bin symbol that appears next to the eye symbol at the top-right
                of the table.

                :heavy_plus_sign: **Add** rows by clicking on a row and then
                selecting + icon that appears next to the eye. An empty row will
                appear, edit, and add the date in the format dd/mm/yyyy.

                When you are happy with the dates, press `Confirm dates`
                below the table.
                """
            )

            edited_empty_table = st.data_editor(
                st.session_state['results_table'],
                num_rows="dynamic",
                column_config={
                    "Date": st.column_config.DateColumn(
                        format='dddd DD MMMM YY'
                    )
                }
            )

            # update / confirm dates
            date_button_colour="primary"
            clicked = st.button(
                label='Confirm dates',
                shortcut='Cmd+Shift+S',
                icon=':material/update:',
                on_click=cr.update_state,
                args=["results_table", edited_empty_table],
            )

            if clicked:
                st.toast("Dates saved!")
                

    with people_tab:

        tab_num = 1

        st.text(tab_num)


    with results_tab:

        with st.spinner("Loading results..."):
            time.sleep(1)
            st.text('placeholder')

        tab_num = 2
        back_disabled = False
        next_step_disabled=True
        st.text(tab_num)


    # change step/stage
    with st.container(horizontal=True):

        if st.session_state['step'] in (None, tab_titles[0]):
            back_disabled = True
            tab_num = 0
            next_step_disabled=False

        if date_tab.open:
            tab_num = 0
            back_disabled = True
            next_step_disabled=False
        if people_tab.open:
            tab_num = 1
            back_disabled = False
            next_step_disabled=False
        if results_tab.open:
           tab_num = 2
           back_disabled = False
           next_step_disabled=True

        st.button(
            label='Back',
            icon=':material/arrow_back:',
            on_click=cr.switch_tab,
            args=(tab_titles[tab_num - 1],),
            type="tertiary",
            disabled=back_disabled
        )

        st.button(
            label='Next step',
            shortcut='Shift+Enter',
            icon=':material/arrow_forward:',
            on_click=cr.switch_tab,
            args=(tab_titles[tab_num + 1],),
            disabled=next_step_disabled
        )

if __name__ == "__main__":
    main()
