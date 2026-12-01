from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.db import 连接, 预置目录
from app.modules import 总线外设闩, 外设迁线闸

api = APIRouter()


def 行(r):
    return dict(r) if r is not None else None


@api.get("/健康")
def 健康():
    return {"ok": True, "服务": "总线闩"}


@api.get("/总览")
def 总览():
    c = 连接()
    try:
        return 总线外设闩.总览(c)
    finally:
        c.close()


@api.get("/空桩")
def 空桩列表():
    c = 连接()
    rows = [行(r) for r in c.execute("SELECT * FROM 空桩 ORDER BY 名").fetchall()]
    c.close()
    return rows


@api.get("/板卡册")
def 列板卡():
    c = 连接()
    rows = [行(r) for r in c.execute("SELECT * FROM 板卡册 ORDER BY 板号").fetchall()]
    c.close()
    return rows


@api.get("/总线台")
def 列总线():
    c = 连接()
    rows = [行(r) for r in c.execute("SELECT * FROM 总线台 ORDER BY 总线键").fetchall()]
    c.close()
    return rows


@api.get("/外设册")
def 列外设():
    c = 连接()
    rows = [行(r) for r in c.execute("SELECT * FROM 外设册 ORDER BY 外设号").fetchall()]
    c.close()
    return rows


@api.get("/租约簿")
def 列租约():
    c = 连接()
    rows = [行(r) for r in c.execute("SELECT * FROM 租约簿 ORDER BY 开时 DESC").fetchall()]
    c.close()
    return rows


@api.get("/会话廊")
def 列会话():
    c = 连接()
    rows = [行(r) for r in c.execute("SELECT * FROM 会话廊 ORDER BY 开时 DESC, 会话号").fetchall()]
    c.close()
    return rows


@api.get("/冲突账")
def 列冲突():
    c = 连接()
    rows = [行(r) for r in c.execute("SELECT * FROM 冲突账 ORDER BY 记时 DESC").fetchall()]
    c.close()
    return rows


class 开会话入(BaseModel):
    外设号: str
    幂等键: str = ""


@api.post("/会话廊/开")
def 开会话(body: 开会话入):
    c = 连接()
    try:
        return 总线外设闩.开会话(c, body.外设号, body.幂等键)
    except 总线外设闩.闩异常 as e:
        raise HTTPException(409, str(e)) from e
    finally:
        c.close()


class 关会话入(BaseModel):
    会话号: str


@api.post("/会话廊/关")
def 关会话(body: 关会话入):
    c = 连接()
    try:
        return 总线外设闩.关会话(c, body.会话号)
    except 总线外设闩.闩异常 as e:
        raise HTTPException(409, str(e)) from e
    finally:
        c.close()


@api.post("/演示/复位")
def 演示复位():
    c = 连接()
    try:
        return 总线外设闩.演示复位(c)
    finally:
        c.close()


@api.post("/演示/占线")
def 演示占线():
    c = 连接()
    try:
        return 总线外设闩.演示占线(c)
    except 总线外设闩.闩异常 as e:
        raise HTTPException(409, str(e)) from e
    finally:
        c.close()


@api.get("/总线验")
def 总线验():
    c = 连接()
    try:
        return 总线外设闩.核证(c)
    finally:
        c.close()


class 迁线入(BaseModel):
    外设号: str
    新总线键: str
    幂等键: str = ""
    断点: str = ""


@api.post("/外设迁线/迁")
def 迁线(body: 迁线入):
    c = 连接()
    try:
        return 外设迁线闸.迁线(c, body.外设号, body.新总线键, body.幂等键, body.断点)
    except 外设迁线闸.迁线异常 as e:
        raise HTTPException(409, str(e)) from e
    finally:
        c.close()


@api.post("/外设迁线/拉起")
def 半截拉起():
    c = 连接()
    try:
        return 外设迁线闸.拉起(c)
    finally:
        c.close()


class 剪证入(BaseModel):
    证据号: str


@api.post("/外设迁线/剪证")
def 剪证(body: 剪证入):
    c = 连接()
    try:
        return 外设迁线闸.剪证(c, body.证据号)
    except 外设迁线闸.迁线异常 as e:
        raise HTTPException(409, str(e)) from e
    finally:
        c.close()


@api.get("/迁线册")
def 列迁线证据():
    c = 连接()
    try:
        return 外设迁线闸.列证据(c)
    finally:
        c.close()


@api.get("/迁线核")
def 迁线核():
    c = 连接()
    try:
        return 外设迁线闸.迁线核(c)
    finally:
        c.close()


@api.post("/演示/迁线同票册")
def 演示同票册():
    c = 连接()
    try:
        return 外设迁线闸.装同票册(c, str(预置目录 / "迁线同票册.json"))
    except 外设迁线闸.迁线异常 as e:
        raise HTTPException(409, str(e)) from e
    finally:
        c.close()


@api.post("/演示/迁线缺口册")
def 演示缺口册():
    c = 连接()
    try:
        return 外设迁线闸.装缺口册(c, str(预置目录 / "迁线缺口册.json"))
    except 外设迁线闸.迁线异常 as e:
        raise HTTPException(409, str(e)) from e
    finally:
        c.close()
