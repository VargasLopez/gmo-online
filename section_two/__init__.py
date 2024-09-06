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
    q14 = models.IntegerField(label='¿Qué edad tienes?',
                              max=100,
                              min=18,
                              error_messages={
                                  'required': 'Por favor, ingresa tu edad.'
                              })
    q15 = models.IntegerField(choices=[[0, 'Mujer'],
                                       [1, 'Hombre'],
                                       [2, 'No binario'],
                                       [3, 'Prefiero no responder']],
                              label='¿Cómo te identificas?',
                              widget=widgets.RadioSelect)
    q16 = models.IntegerField(choices=[[1, 'Primaria'],
                                       [2, 'Secundaria'],
                                       [3, 'Preparatoria o bachillerato'],
                                       [4, 'Licenciatura'],
                                       [5, 'Maestría'],
                                       [6, 'Doctorado']],
                              label='¿Cuál es el nivel más alto de estudios que has completado o el título más '
                                    'alto que has recibido?',
                              widget=widgets.RadioSelect)
    q17 = models.IntegerField(choices=[[1, 'No empleado(a) y no busco trabajo'],
                                       [2, 'No empleado(a) y busco trabajo'],
                                       [3, 'Empleado(a) de medio tiempo'],
                                       [4, 'Empleado(a) a tiempo completo'],
                                       [5, 'Jubilado(a)']],
                              label='¿Cuál de las siguientes categorías describe mejor tu situación laboral?',
                              widget=widgets.RadioSelect)
    q18 = models.IntegerField(choices=[[1, 'Casado(a)'],
                                       [2, 'Viudo(a)'],
                                       [3, 'Divorciado(a)'],
                                       [4, 'Separado(a)'],
                                       [5, 'Soltero(a)']],
                              label='¿Cuál es tu estado civil actual?',
                              widget=widgets.RadioSelect)
    q19 = models.IntegerField(choices=[[0, 'Ninguno'],
                                       [1, '1'],
                                       [2, '2'],
                                       [3, '3'],
                                       [4, '4'],
                                       [5, 'Más de 4']],
                              label='¿Cuántos menores de edad tienes bajo tu tutela y que viven en tu hogar?')
    q20 = models.StringField(choices=['Claudia Sheinbaum Pardo', 'Xóchitl Gálvez Ruiz', 'Jorge Álvarez Máynez',
                                      'Otro candidato(a)', 'No voté'],
                             label='¿Por cuál candidato(a) votaste en las más recientes elecciones '
                                   'presidenciales de 2024?')
    q21 = models.StringField(choices=['Aguascalientes', 'Baja California', 'Baja California Sur', 'Campeche', 'Chiapas',
                                      'Chihuahua', 'Ciudad de México', 'Coahuila de Zaragoza', 'Colima', 'Durango',
                                      'Estado de México', 'Guanajuato', 'Guerrero', 'Hidalgo', 'Jalisco',
                                      'Michoacán de Ocampo', 'Morelos', 'Nayarit', 'Nuevo León', 'Oaxaca', 'Puebla',
                                      'Querétaro', 'Quintana Roo', 'San Luis Potosí', 'Sinaloa', 'Sonora', 'Tabasco',
                                      'Tamaulipas', 'Tlaxcala', 'Veracruz de Ignacio de la Llave', 'Yucatán',
                                      'Zacatecas'],
                             label='¿En qué estado de México vives?')
    q22 = models.StringField(choices=['Urbano', 'Rural'],
                             label='¿Tu vivienda se encuentra en un entorno urbano o rural?')

class Demographics(Page):
    form_model = 'player'
    form_fields = ['q14', 'q15', 'q16', 'q17', 'q18', 'q19', 'q20', 'q21', 'q22']

page_sequence = [Demographics]