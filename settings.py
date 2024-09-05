from os import environ

SESSION_CONFIG_DEFAULTS = dict(real_world_currency_per_point=1, participation_fee=1.3)
SESSION_CONFIGS = [
    dict(name='gmo',
         num_demo_participants=15,
         app_sequence=['consent', 'section_one', 'section_two', 'payment_info'],
         completionlink='https://www.google.com/',
         ),
]
LANGUAGE_CODE = 'es' #Spanish
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = True
DEMO_PAGE_INTRO_HTML = ''
PARTICIPANT_FIELDS = ['consent', 'framing']
SESSION_FIELDS = []
ROOMS = [
    dict(
        name='luh_gmo',
        display_name='Umweltverhalten Lab'
    )
]

ADMIN_USERNAME = 'umweltverhalten'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = environ.get('howdidy1675ouguess3this343isthenotreal75343passwrd2316')

SECRET_KEY = 'thismightwork12553andmightnotwork47652'

# if an app is included in SESSION_CONFIGS, you don't need to list it here
INSTALLED_APPS = ['otree']