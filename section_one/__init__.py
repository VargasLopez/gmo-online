from otree.api import *

c = cu

doc = ' Section One '

class C(BaseConstants):
    NAME_IN_URL = 'sectionone'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    TREATMENTS =['C', 'T1']

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    q1 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )

class Questions(Page):
    form_model = 'player'
    form_fields = ['q1']

page_sequence = [Questions]