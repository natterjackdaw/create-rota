import streamlit as st

import src.control_rota as cr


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


if __name__ == "__main__":
    main()
