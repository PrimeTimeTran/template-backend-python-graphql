import os
from fastapi import APIRouter
from src.core.config import get_env

router = APIRouter(prefix="/system")


@router.get("")
def system():
    return {"system": "OK"}


@router.get("/env-vars")
def env():
    keys = ["host", "port", "dbname", "user", "password", "loi"]
    return {k: get_env(k) for k in keys}


@router.get("/env")
def env():
    return dict(os.environ)
