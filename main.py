import streamlit as st

import src.control_rota as cr
import src.date_utils as dutils


def main():

    if 'rota_dict' not in st.session_state:
        st.session_state['rota_dict'] = None

    if 'rota_dates' not in st.session_state:
        st.session_state['rota_dates'] = None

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


    if st.session_state['rota_dict']:
        generate_button_disabled = False
    else:
        generate_button_disabled = True

    cols = st.columns([10, 1])

    with cols[0]:

        rota_dates = dutils.return_rota_dates(
            st.session_state['rota_dict']["start_date"],
            st.session_state['rota_dict']["end_date"],
            allowed_days=st.session_state['rota_dict']["allowed_days"]
        )

        st.button(
            label='Create empty rota', 
            shortcut="Cmd+Shift+E", 
            icon=":material/arrow_forward:",
            disabled=generate_button_disabled,
            on_click=cr.update_state,
            args=['rota_dates', rota_dates]
        )

        # if st.session_state['rota_dates']:


            

if __name__ == "__main__":
    main()
