from otree.api import *

c = cu

doc = ' Section Two '

class C(BaseConstants):
    NAME_IN_URL = 'sectiontwo'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    q13 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )

class Demographics(Page):
    form_model = 'player'
    form_fields = ['q13']

page_sequence = [Demographics]