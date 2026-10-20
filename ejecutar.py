"""Atajo para arrancar el servidor desde PyCharm (clic derecho > Run 'ejecutar').

Equivale a: uvicorn app.main:app --reload
"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
