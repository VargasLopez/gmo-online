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

def creating_session(subsession: Subsession):
    players = subsession.get_players()
    session =subsession.session
    session.vars['treatments'] = {t: 0 for t in C.TREATMENTS}

    for p in players:
        participant = p.participant

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    q1 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q2 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    framing = models.IntegerField()


def assign_treatment(player: Player):
    import random
    svars = player.session.vars
    num_min_assignment = min(svars['treatments'].values())
    treatments = [t for t, v in svars['treatments'].items() if v == num_min_assignment]
    treatment = random.choice(treatments)

    if treatment == 'C':
        player.framing = 0  # Assign integer 0 for control group
    else:
        player.framing = 1  # Assign integer 1 for treatment group

    player.participant.framing = player.framing
    svars['treatments'][treatment] += 1


class Questions(Page):
    form_model = 'player'
    form_fields = ['q1', 'q2']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        assign_treatment(player)

class Text(Page):
    form_model = 'player'

page_sequence = [Questions, Text]