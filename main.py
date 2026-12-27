import os
from flask import Flask
app = Flask(name)
@app.route('/')
def home():
return     "Bot is online"
if name == 'main':
app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
