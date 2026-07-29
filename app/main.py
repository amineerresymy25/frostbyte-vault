from fastapi import FastAPI
app = FastAPI(title='Frostbyte Vault')
@app.get('/healthz')
def healthz():
    return {'status': 'ok', 'project': 'Frostbyte Vault'}
@app.get('/api/v1/items')
def items():
    return {'data': [{'id': 1, 'name': 'Frostbyte Vault'}]}
