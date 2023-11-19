class Config:
    SECRET_KEY = 'A_RENSEIGNER'
    SQLALCHEMY_DATABASE_URI = 'postgresql://UTILISATEUR:MOT_DE_PASSE@localhost/BASE'
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 600,
    }

    # slack
    SLACK_TOKEN = 'A_RENSEIGNER'
    SLACK_CHANNEL_ID = 'A_RENSEIGNER'
    SLACK_TOKEN_AUTH = 'A_RENSEIGNER'

    # email details
    email = 'A_RENSEIGNER'
    password = 'A_RENSEIGNER'

    # ssh
    private_key_path = r'A_RENSEIGNER'
    file_path_on_server = r"A_RENSEIGNER"
    command = 'A_RENSEIGNER'

    #decrypt key
    decryption_keys = {
        'TEST': 'A_RENSEIGNER',
        'PROD LU': 'A_RENSEIGNER',
        'PROD CH': 'A_RENSEIGNER'
    }