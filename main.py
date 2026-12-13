import datetime as dt
import pandas as pd

import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

import src.control_rota as cr
import src.date_utils as dutils
import src.data_table_help as dth
import src.individual_availability as iav


def main():

    if 'rota_dict' not in st.session_state:
        st.session_state['rota_dict'] = None

    if 'rota_dates' not in st.session_state:
        st.session_state['rota_dates'] = None

    # if 'dates_table' not in st.session_state:
    #     st.session_state['dates_table'] = None

    if 'people_table' not in st.session_state:
            st.session_state['people_table'] = None   

    if 'results_table' not in st.session_state:
        st.session_state['results_table'] = None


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

        st.button(
            label="Start again!",
            icon=":material/clear_all:",
            on_click=cr.clear_all_states
        )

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

            st.write(st.session_state['rota_dates'])

            with st.form("confirmed dates"):

                final_dates = dth.date_toggle(st.session_state['rota_dates'])

                dates_confirmed = st.form_submit_button("Confirm dates")

            if dates_confirmed:

                st.session_state['rota_dates'] = final_dates
                st.write(st.session_state['rota_dates'])

                st.toast('Go to the "2. Add people" tab!')
                st.toast("Rota dates saved!")

                time_submitted_rota_dates = dt.datetime.now().strftime("%H:%M")
                st.write(f"Rota dates submitted (at {time_submitted_rota_dates})")
                st.write("Go to next tab...")

                submitted_dates = [d.strftime("%Y-%m-%d") for d in rota_dates]
                st.write(', '.join(submitted_dates))

            # # update / confirm dates
            # date_button_colour="primary"
            # clicked = st.button(
            #     label='Confirm dates',
            #     shortcut='Cmd+Shift+S',
            #     icon=':material/update:',
            #     on_click=cr.update_state,
            #     args=["rota_dates", dates_to_submit],
            # )

            # if clicked:
            #     

                
    with people_tab:

        if st.session_state['rota_dict'] is None:
            st.markdown(
                """
                :material/arrow_back: 
                To continue, open sidebar and submit the dates that you want to cover.
                """)

        else:

            st.markdown(
                """

                Enter more appropriate names for your team and select which
                days of the week they can cover.

                :wastebasket: **Delete** rows with dates that do not need covering,
                such as bank holidays and Team Away days. To do so, hover over
                the column to the left of the dates that you would like to 
                delete, tick the boxes that you wish to delete, and press the 
                bin symbol that appears next to the eye symbol at the top-right
                of the table.

                :heavy_plus_sign: **Add** rows by clicking on a row and then
                selecting + icon that appears next to the eye. An empty row will
                appear, edit, and add the date in the format dd/mm/yyyy.
                """
            )

            people_df = dth.add_empty_table_for_people_details(
                st.session_state['rota_dict']['allowed_days']
            )

            availability_df = st.data_editor(
                people_df,
                num_rows="dynamic"
            )

            clicked_people = st.button(
                label='Confirm people',
                shortcut='Cmd+Shift+S',
                icon=':material/update:',
                on_click=cr.update_state,
                args=["people_table", availability_df],
            )

            if clicked_people:
                st.toast('Go to the final tab: 3. Results!')
                st.toast('Human availablity updated')

                time_submitted_people_info = dt.datetime.now().strftime("%H:%M")
                st.write(f"Availability submitted (at {time_submitted_people_info})")
                st.write("Go to next tab...")

                st.dataframe(st.session_state['people_table'])

    with results_tab:

        missing_condition = (
            st.session_state['people_table'] is None
            or st.session_state['rota_dates'] is None
        )

        if missing_condition:

            st.markdown(
                """
                This tab is where your results will be once you have filled out 
                the other tabs.
                """
            )

        else:

            nrows = st.session_state['people_table'].shape[0]

            people_needed = st.number_input(
                label="People to assign each day",
                min_value=1, max_value=nrows-1,
                step=1
            )

            create_rota_button = st.button(
                label='Create rota!',
                shortcut='Cmd+Shift+S',
                icon=':material/shuffle:'
            )

            if create_rota_button:

                with st.spinner("Loading results..."):

                    assigning_dict = iav.dates_with_availability(
                        st.session_state['rota_dates'],
                        iav.df_to_person_list(st.session_state['people_table'])
                    )

                    df_rota = iav.assign_randomly(assigning_dict, people_needed)

                    cols = st.columns(2)

                    with cols[0]:

                        st.write("Proposed rota")

                        st.dataframe(df_rota)

                    with cols[1]:

                        st.write("Who appears most?")


                        if people_needed == 1:
                            results_plot = px.histogram(df_rota, x="Person")
                        else:
                            all_assignments = []
                            for i in range(people_needed):
                                ipeople = list(df_rota[f"Person {i+1}"])
                                all_assignments.extend(ipeople)
                            results_plot = px.histogram(all_assignments)

                        st.plotly_chart(results_plot)

                st.markdown(
                    """
                    Sadly, I haven't done anything fancy to distribute assignments
                    equally.
                    Therefore, for now, your best bet is to keep pressing 
                    'Create rota' until you get something approximately equal,
                    export CSV, then amend until you're happy!
                    """
                )

if __name__ == "__main__":
    main()