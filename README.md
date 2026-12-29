# Ticket Router

From the workspace root, enter the project and start the FastAPI development
server. `uv run` automatically installs the dependencies declared by this
project:

```powershell
Set-Location ticket-router
uv run fastapi dev main.py
```

The API is available at `http://127.0.0.1:8000`; interactive docs are at
`http://127.0.0.1:8000/docs`.