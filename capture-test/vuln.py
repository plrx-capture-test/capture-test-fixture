import subprocess
import sys
from flask import Flask, request
app = Flask(__name__)

@app.route('/run')
def run():
    return subprocess.check_output('echo ' + request.args.get('cmd', ''), shell=True)

if __name__ == '__main__':
    subprocess.call('ls ' + sys.argv[1], shell=True)
    app.run(debug=True)
