from otree.api import *

c = cu

doc = 'Payment information'

class C(BaseConstants):
    NAME_IN_URL = 'payment_info'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    ENDOWMENT = 100

class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    commentmore = models.LongStringField(
        label='',
        blank=True,
    )

class Payment(Page):
    form_model = 'player'
    form_fields = ['commentmore']

    def is_displayed(player):
        participant = player.participant
        return participant.consent == True

class Prolific(Page):
    form_model = 'player'

    def is_displayed(player):
        participant = player.participant
        return participant.consent == True

    @staticmethod
    def js_vars(player):
        return dict(
            completionlink=
            player.subsession.session.config['completionlink']
        )
    pass

page_sequence = [Payment, Prolific]