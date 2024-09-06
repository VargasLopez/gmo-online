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
    prolific_id = models.StringField(default=str(" "))
    q1 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q2 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    framing = models.IntegerField()
    q3 = models.IntegerField(
        widget=widgets.RadioSelect,
        label='¿Qué acción reciente ha tomado México con respecto al maíz transgénico?',
        choices=[[1, 'Aumentar la producción de maíz transgénico'],
                 [2, 'Prohibir el maíz transgénico para el consumo humano'],
                 [3, 'Promover el maíz transgénico como parte de la gastronomía tradicional'],
                 [4, 'Ninguna acción con respecto al maíz transgénico']]
    )
    q4 = models.IntegerField(
        widget=widgets.RadioSelect,
        label='¿Cuál fue la principal preocupación discutida en el texto que leíste?',
        choices=[[1, 'Beneficios económicos del maíz transgénico'],
                 [2, 'Riesgos ambientales del maíz transgénico'],
                 [3, 'Preocupaciones culturales y ambientales relacionadas con el maíz transgénico'],
                 [4, 'Evidencia científica y debates sobre el maíz transgénico']]
    )
    q5 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q6 = models.IntegerField(
        max=100,
        min=0
    )
    q7 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q8 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q9 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q10 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q11 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q12 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )
    q13 = models.IntegerField(
        widget=widgets.RadioSelectHorizontal,
        choices=[1, 2, 3, 4, 5, 6, 7]
    )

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


class Screen1_Attitudes(Page):
    form_model = 'player'
    form_fields = ['q1', 'q2']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        assign_treatment(player)

class Screen2_Text(Page):
    form_model = 'player'

class Screen3_Test(Page):
    form_model = 'player'
    form_fields = ['q3', 'q4']

    @staticmethod
    def before_next_page(self, timeout_happened):
        self.prolific_id = self.participant.label

class Screen4_Main(Page):
    form_model = 'player'
    form_fields = ['q5']

class Screen5_Sec1(Page):
    form_model = 'player'
    form_fields = ['q6']

class Screen6_Sec2(Page):
    form_model = 'player'
    form_fields = ['q7', 'q8']

class Screen7_Risks(Page):
    form_model = 'player'
    form_fields = ['q9', 'q10']

class Screen8_FamInf(Page):
    form_model = 'player'
    form_fields = ['q11', 'q12']

class Screen9_Import(Page):
    form_model = 'player'
    form_fields = ['q13']

page_sequence = [Screen1_Attitudes,
                 Screen2_Text,
                 Screen3_Test,
                 Screen4_Main,
                 Screen5_Sec1,
                 Screen6_Sec2,
                 Screen7_Risks,
                 Screen8_FamInf,
                 Screen9_Import]