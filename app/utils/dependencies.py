from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.database import get_db
from app.models.user import User
from app.config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

DbDep = Annotated[Session, Depends(get_db)]


def hash_password(password: str) -> str:
    # bcrypt has a 72-byte input limit.  Attempting to hash a longer password
    # results in a ValueError coming from passlib internals.  Enforce a max
    # length here so that we can provide a clear error message instead of
    # crashing during request handling.
    #
    # Note: we measure against the *byte* length when encoded as UTF-8, since
    # bcrypt operates on bytes.
    if len(password.encode("utf-8")) > 72:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be 72 bytes or fewer (trimmed internally).",
        )
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    # When verifying, hashed_password will always have been produced by our
    # own hashing routine, so it is guaranteed to have come from a an input
    # <=72 bytes.  However, if the caller supplies a password longer than that
    # we should fail gracefully rather than letting passlib blow up with the
    # same ValueError.
    if len(plain_password.encode("utf-8")) > 72:
        # simply return False; the login route treats a False result as
        # "invalid credentials".
        return False
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data:dict, expired_to:timedelta=timedelta(hours=1)):
    to_expired = data.copy()
    exp = datetime.utcnow() + expired_to
    to_expired.update({"exp":exp})
    return jwt.encode(to_expired, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: DbDep,
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid authentication credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email: str | None = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise credentials_exception

    return user


def get_active_user(current_user: Annotated[User, Depends(get_current_user)]) -> User:
    if not current_user.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user")
    return current_user

CurrentUserDep = Annotated[User, Depends(get_active_user)]

