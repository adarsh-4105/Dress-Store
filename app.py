
from flask import Flask, render_template, url_for, jsonify, request
from uuid import uuid4
app = Flask(__name__)
tokens = {}
@app.route('/')
def index():
    return render_template('product.html')
@app.route('/create_share', methods=['POST'])
def create_share():
    token = str(uuid4())
    tokens[token] = {'received': False, 'location': None}
    share_url = url_for('share', token=token, _external=True)
    return jsonify({'url': share_url})
@app.route('/share/<token>')
def share(token):
    if token not in tokens:
        return "Invalid token", 404
    return render_template('share.html', token=token)
@app.route('/submit_location/<token>', methods=['POST'])
def submit_location(token):
    if token not in tokens:
        return "Invalid token", 404
    d = request.json or {}
    lat = d.get('lat'); lon = d.get('lon')
    if lat is None or lon is None:
        return "Missing location", 400
    tokens[token]['received'] = True
    tokens[token]['location'] = {'lat': lat, 'lon': lon}
    return jsonify({'status':'ok'})
@app.route('/check/<token>')
def check(token):
    if token not in tokens:
        return jsonify({'error':'invalid token'}), 404
    return jsonify(tokens[token])
if __name__ == '__main__':
    app.run(debug=True)
