import streamlit as st
import pandas as pd
from enum import Enum

class Resource:
    def __init__(self):
        pass

    def to_dict(self):
        return self.__dict__
    
    def load_from_dict(self, data: dict):
        for key, value in data.items():
            setattr(self, key, value)

class resourceType(Enum):
    PLAYER = 1
    TOURNAMENT = 2
    MATCH = 3

class GlobalData:
    def __init__(self):
        self.players : list[Player] = []
        self.tournaments : list[Tournament] = []
        self.matches : list[Match] = []

    def map_resource_type(self, rtype: resourceType) -> list[Resource]:
        match rtype:
            case resourceType.PLAYER:
                return self.players
            case resourceType.TOURNAMENT:
                return self.tournaments
            case resourceType.MATCH:
                return self.matches
            case _:
                raise ValueError("Invalid resource type")

    def get(self, rtype : resourceType, id : int) -> Resource | None:
        collection = self.map_resource_type(rtype)
        for item in collection:
            if item.name == self.name:
                return item
        return None

    def remove(self, rtype : resourceType, collection: list[Resource]) -> bool:
        resource = self.get(rtype, collection)
        if resource is not None:
            collection.remove(resource)
            return True
        return False


class Tournament(Resource):
    def __init__(self, name, max_players):
        self.name = name
        self.rounds : list[Round] = []

    def render(self):
        round_cols = st.columns(len(self.rounds), gap=None, vertical_alignment="top")
        for i, round in enumerate(self.rounds):
            with round_cols[i]:
                round.render()

class Round(Resource):
    def __init__(self, round_name):
        self.round_name : str = round_name
        self.matches : list[Match] = []

    def add_match(self, match):
        self.matches.append(match)

    def render(self):
        st.subheader(self.round_name)
        for match in self.matches:
            match.render()

class Match(Resource):
    def __init__(self):
        self.match_id : int = 1
        self.match_name : str = "DUEL 1 lets rock"
        self.number_of_competitors : int = 2
        self.competitors : list[Competitor] = []
        self.winner : Competitor = None
        self.link_winner_to_match : Match = None

    def set_winner(self, winner):
        if winner not in (self.competitor1, self.competitor2):
            raise ValueError("Winner must be one of the competitors in the match.")
        self.winner = winner

    @st.dialog(title="Current Match", width="large")
    def render_rival_screen(self):
        st.markdown(f"<h1 style='text-align: center; color:white'>{self.match_name.upper()}</h1>", unsafe_allow_html=True)
        competitor_columns = st.columns(len(self.competitors), gap="large", vertical_alignment="center")
        for i, competitor in enumerate(self.competitors):
            with competitor_columns[i]:
                competitor.large_render()
                if st.button("🏆", key=f"win_button_{i}", width="stretch"):
                    self.winner = competitor

    @st.dialog(title="Config Match", width="large")
    def render_config_screen(self):
        st.title(self.match_name)
        st.text(f"ID: {self.match_id}")


    def render(self):
        new_cont = st.container(width = 300, border=True)
        with new_cont:
            with st.container():
                col1, col2, col3 = st.columns((3,1,1), gap=None, vertical_alignment="center")
                with col1:
                    st.write(self.match_name)
                with col2:
                    if st.button("⚙️"):
                        self.render_config_screen()
                with col3:
                    if st.button("🏆"):
                        self.render_rival_screen()
            for competitor in self.competitors:
                if self.winner == None:
                    competitor.list_render()
                elif self.winner.name == competitor.name:
                    competitor.list_render(mode="winner")
                else:
                    competitor.list_render(mode="loser")

class Competitor(Resource):
    def __init__(self, players : list, name=""):
        self.name = players[0].name if len(players) == 1 else "Team " + " & ".join([p.name for p in players])
        self.players : list[Player] = players

    def large_render(self):
        if len(self.players) == 1:
            self.players[0].large_render_center()
        else:
            for player in self.players:
                player.large_render_horizontal(width= 500 // len(self.players))

    def list_render(self, mode="normal"):
        with st.container(border=True, width="stretch", vertical_alignment="center"):
            col1, col2 = st.columns([1,2], vertical_alignment="center", gap = None)
            with col1:
                match mode:
                    case "normal":
                        st.badge(self.name)
                    case "winner":
                        st.badge(self.name, color="green")
                    case "loser":
                        st.badge(self.name, color="red")
            with col2:
                image_columns = st.columns(len(self.players), vertical_alignment="center", gap = None, width=50 * len(self.players))
                for i, player in enumerate(self.players):
                    with image_columns[i]:
                        player.render_image(width=50)

class Player(Resource):
    def __init__(self, name):
        self.name : str = name
        self.image : str = "logos/" + name + ".png"
    
    def render_image(self, width="stretch"):
        try:
            st.image(self.image, width=width)
        except Exception as e:
            st.image("logos/error.png", width=width)
    
    def large_render_horizontal(self, width = "stretch"):
        with st.container(border=True, horizontal_alignment="center"):
            col1, col2 = st.columns(2, vertical_alignment="center", gap=None)
            with col1:
                self.render_image(width = width)
            with col2:
                st.markdown(f"<h1 style='text-align: center; color:white'>{self.name.upper()}</h1>", unsafe_allow_html=True)

    def large_render_center(self, width = "stretch"):
        with st.container(border=True, vertical_alignment="center"):
            self.render_image(width = width)
            st.markdown(f"<h1 style='text-align: center; color:white'>{self.name.upper()}</h1>", unsafe_allow_html=True)







