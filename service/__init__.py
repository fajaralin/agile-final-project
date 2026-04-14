from flask import Flask
from flask_cors import CORS
from flask_talisman import Talisman

app = Flask(__name__)

# Task 22: Configure Talisman security headers
talisman = Talisman(app)

# Task 24: Configure CORS policies
CORS(app)

from service import routes, models
