import streamlit as st
from common import Tournament, Round, Match, Player, Competitor

global_player_list : list[Player] = []
global_tournament_list : list[Tournament] = [] 


def sidebar():
    with st.sidebar:
        st.title("Control Panel 📱")
        st.write("Beep Boop i'm a bot")
        with st.expander("🎮 Tournaments", expanded=False):
            col1, col2 = st.columns(2)
            with col1:
                st.button("➕New", use_container_width=True, key="new_tournament")
            with col2:
                st.button("💾Load", use_container_width= True, key="load_tournament")
        with st.expander("🅿️ Players", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.button("➕New", use_container_width=True, key="new_player")
            with col2:
                st.button("💾Load", use_container_width= True, key="load_player")
            for player in global_player_list:
                st.write(player.name)


def main_display():
    st.set_page_config(layout="wide")
    st.title("Tournament Manager v0.1")
    st.write("Welcome to the Tournament Manager application.")
    # Example usage of display elements
    player_aubrey = Competitor([Player("Aubrey")])
    player_solaris = Competitor([Player("Solaris")])
    team_alpha = Competitor([Player("Alice"), Player("Bob"), Player("Charlie"), Player("David")])
    team_alpha.name = "Team Alpha & The Best hasjashas" 
    new_match = Match()
    new_match.competitors = [player_solaris, team_alpha, team_alpha]
    new_match.winner = player_solaris
    round_1 = Round("Starters Round")
    round_1.add_match(new_match)
    round_1.render()
    sidebar()
