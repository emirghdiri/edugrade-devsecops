import os

# Correctif : la cle est lue dans l environnement, jamais ecrite dans le code.
API_KEY = os.environ.get("API_KEY")
