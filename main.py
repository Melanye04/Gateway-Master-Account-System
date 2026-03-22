import email
import os
from typing import List
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, select
from pydantic import BaseModel, EmailStr
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("ENCRYPTION_KEY", Fernet.generate_key().decode())
cipher_suite = Fernet(SECRET_KEY.encode())

DATABASE_URL = "postgresql+asyncpg://meu_usuario:minha_senha_123@localhost:5432/subcontas_db"

engine = create_async_engine(DATABASE_URL, echo=False) 

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession
)
Base = declarative_base()

class SubAccount(Base):
    __tablename__ = "subaccounts"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    provider_id = Column(Integer)
    encrypted_api_key = Column(String) 

class SubAccountCreate(BaseModel):
    email: EmailStr
    provider_id: int

async def get_db():
    async with AsyncSessionLocal() as session:  
        yield session

app = FastAPI(title="Gateway Master Account System")

@app.on_event("startup")
async def startup():
    """Ao iniciar, o cérebro cria o corpo (tabelas) no Docker"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)  

# ENDPOINTS 
@app.post("/subaccounts/bulk", status_code=201)
async def create_multiple_accounts(
    accounts: List[SubAccountCreate], 
    db: AsyncSession = Depends(get_db)
):
    try:
        new_records = []
        for item in accounts:
            email_limpo = item.email.lower().strip()
            api_token_simulado = f"sk_test_{item.email}"
            
            # Criptografia
            encrypted = cipher_suite.encrypt(api_token_simulado.encode()).decode()
            
            new_records.append(
            SubAccount(
                email= item.email,  
                provider_id= item.provider_id, 
                encrypted_api_key=encrypted 
                )
            )
        
        db.add_all(new_records)
        await db.commit()
        return {"message": "Sucesso!"}
    
    except Exception as e:
        await db.rollback()
        print(f"ERRO CRÍTICO NO POST: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/subaccounts/check-security/{email}")
async def check_security(email: str, db: AsyncSession = Depends(get_db)):
    """Endpoint para provar que os dados estão criptografados no banco"""
    query = select(SubAccount).where(SubAccount.email == email)
    result = await db.execute(query)
    account = result.scalar_one_or_none()
    
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    decrypted = cipher_suite.decrypt(account.encrypted_api_key.encode()).decode()
    
    return {
        "email": account.email,
        "valor_no_banco_postgres": account.encrypted_api_key,
        "valor_real_descriptografado": decrypted
    }