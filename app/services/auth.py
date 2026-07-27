from passlib.context import CryptContext
from app.config import JWT_SECRET
import jwt 
from datetime import datetime, timedelta, timezone

JWT_ALGORITH= "HS256"
JWT_EXPIRE_HOURS = 24

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(plain):
    return pwd_context.hash(plain)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)



def create_access_token(user_id):
    expire = datetime.now(timezone.utc) + timedelta(hours=JWT_EXPIRE_HOURS)
    payload = {
        "sub" : str(user_id),
        "exp" : expire,
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITH)


def decode_token(token):
    payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITH])
    return int(payload["sub"])