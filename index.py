from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <html>
    <head><title>TEST VERCEL</title></head>
    <body style="background: #1a1a2e; color: white; text-align: center; padding: 50px;">
        <h1>🎉 ÇA MARCHE ENFIN !</h1>
        <h2>Algoria LLM Center - Version Test</h2>
        <p>Si vous voyez cette page, Vercel fonctionne !</p>
        <a href="/test" style="color: yellow;">Test une autre page</a>
    </body>
    </html>
    '''

@app.route('/test')
def test():
    return '''
    <html>
    <body style="background: green; color: white; text-align: center; padding: 50px;">
        <h1>✅ PAGE TEST OK</h1>
        <p>Les routes fonctionnent !</p>
        <a href="/" style="color: yellow;">Retour accueil</a>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)