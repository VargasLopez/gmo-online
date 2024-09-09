SESSION_CONFIG_DEFAULTS = dict(real_world_currency_per_point=1, participation_fee=1.3)
SESSION_CONFIGS = [
    dict(name='gmo',
         num_demo_participants=50,
         app_sequence=['consent', 'section_one', 'section_two', 'payment_info'],
         completionlink='https://app.prolific.com/submissions/complete?cc=C1DMI39G',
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
ADMIN_PASSWORD = "howdidyouknowthepassswordjajaja21514"

SECRET_KEY = 'saewgwe9032402498tvjs'

# if an app is included in SESSION_CONFIGS, you don't need to list it here
INSTALLED_APPS = ['otree']