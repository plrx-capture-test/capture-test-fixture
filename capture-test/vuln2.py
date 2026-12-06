import os
import sys
from flask import Flask
app = Flask(__name__)
os.system('rm -rf ' + sys.argv[1])
app.run(debug=True)
