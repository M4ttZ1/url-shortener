from flask import Flask, request, redirect
import random
import string

app = Flask(__name__)

# This is your "notebook" - just a dictionary for now
db = {}

# POST endpoint - creates a short URL
@app.route('/shorten', methods=['POST'])
def shorten():
    long_url = request.json['url']          # grab the URL the user sent
    code = ''.join(random.choices(string.ascii_lowercase, k=6))  # generate abc123
    db[code] = long_url                     # save it in the notebook
    return {'short_code': code}             # send the code back

# GET endpoint - redirects to the original URL
@app.route('/<code>')
def redirect_to_url(code):
    if code not in db:
        return {'error': 'Short code not found'}, 404
    long_url = db[code]
    return redirect(long_url)            # send the user there

if __name__ == '__main__':
    app.run()