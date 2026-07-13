import streamlit as st

import src.control_rota as cr
import src.date_utils as dutils


def main():

    st.header("Team Rota Planner")

    instructions = """
    Please use the options in the sidebar to control what the rota looks like.

    If you have any problems or would like to expand the scope of this app,
    please submit an Issue on GitHub.
    """

    st.markdown(instructions)

    with st.sidebar:

        rota_date_dict = cr.timings_go_box()

        st.write(rota_date_dict)


    if rota_date_dict:
        generate_button_disabled = False
    else:
        generate_button_disabled = True

    if st.button(
        label='Create empty rota', 
        shortcut="Cmd+Shift+E", 
        icon=":material/arrow_forward:",
        disabled=generate_button_disabled
    ):
        dutils.return_rota_dates(
            rota_date_dict["start_date"],
            rota_date_dict["end_date"],
            allowed_days=rota_date_dict["allowed_days"]
        )

if __name__ == "__main__":
    main()
