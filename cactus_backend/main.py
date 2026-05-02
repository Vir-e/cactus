from fastapi import FastAPI, HTTPException, status
from servicios.usuarios_service import UsuariosService
from fastapi.middleware.cors import CORSMiddleware

from security.auth_handler import create_access_token


app = FastAPI()



app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "*",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/api/auth/login")
async def login(credentials: dict):
    # 1. Buscar usuario en la DB (cactus_db)
    # user = db.query(User).filter(User.email == credentials['username']).first()
    
    # Simulación de validación para la prueba:
    if credentials['username'] == "admin" and credentials['password'] == "1234":
        token = create_access_token(data={"sub": "admin"})
        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {"name": "Admin Cactus", "role": "editor"}
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciales incorrectas"
    )



@app.get("/api/usuarios")
def read_all_usuarios():
    usuarios_service = UsuariosService()
    print("--------------------------------------usuarios_service: ", usuarios_service)
    return usuarios_service.get_all_usuarios_service()

@app.get("/db")
def read_db():
    return {"db": "Connected"}



