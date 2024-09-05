
from otree.api import *

c = cu

doc = 'Consent form'

class C(BaseConstants):
    NAME_IN_URL = 'consent'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass

class Player(BasePlayer):
    consent = models.BooleanField(choices=[[True, 'Estoy de acuerdo'], [False, "No estoy de acuerdo (Si seleccionas "
                                                                               "esta opción, la encuesta terminará)."]],
                                  label='Al seleccionar "Estoy de acuerdo", confirmas que has leído la información '
                                        'anterior, comprendes los términos de tu participación en este estudio y '
                                        'aceptas las condiciones de pago descritas.')
    is_mobile = models.BooleanField()
    prolific_id = models.StringField(default=str(" "))

class Informed_Consent(Page):
    form_model = 'player'
    form_fields = ['consent', 'is_mobile']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        participant = player.participant
        participant.consent = player.consent

    @staticmethod
    def before_next_page(self, timeout_happened):
        self.prolific_id = self.participant.label

    def error_message(player: Player, values):
        if values['is_mobile']:
            return "Lo sentimos, este estudio no permite el uso de teléfonos celulares."

class No_Consent(Page):
    @staticmethod
    def is_displayed(player: Player):
        return player.consent == 0

    @staticmethod
    def app_after_this_page(player: Player, upcoming_apps):
        if player.consent:
            return upcoming_apps[-1]

page_sequence = [Informed_Consent, No_Consent]