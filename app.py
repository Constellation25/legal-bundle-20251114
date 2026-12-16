from fastapi import FastAPI
app=FastAPI(title='legal-bundle-20251114')
@app.get('/api/health')
def h(): return {'status':'ok','node':'legal-bundle-20251114'}
