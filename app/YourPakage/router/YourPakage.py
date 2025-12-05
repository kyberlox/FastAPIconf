from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from ..model.database import get_db, create_tables

from ..model import YourPakage as YourPakageModel
from ..schema import YourPakage, YourPakageCreate, YourPakageUpdate

from typing import List



router = APIRouter(prefix="/YourPakage", tags=["YourPakage"])



@router.on_event("startup")
async def startup_event():
    await create_tables()

@router.post("/", response_model=YourPakage, status_code=201)
async def read_root(
    your_pakage_data: YourPakageCreate,
    db: AsyncSession = Depends(get_db),
):  
    db_your_pakage = YourPakageModel(**your_pakage_data.dict())
    await db.add(db_your_pakage)
    await db.commit()
    await db.refresh(db_your_pakage)
    return db_your_pakage


'''
Если get-метод для пользовательского интерфейса, то можно использовать этот код
'''
@router.get("/", response_model=List[YourPakage])
async def read_all(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(YourPakageModel).offset(skip).limit(limit)
    )
    return result.scalars().all()

"""
Если get-метод для внутренней логики, то можно использовать этот код
"""
@router.get("/", response_model=List[YourPakage])
async def read_all(db: AsyncSession = Depends(get_db)):
    return await db.all()

@router.get("/{your_pakage_id}", response_model=YourPakage)
async def read_your_pakage(your_pakage_id: int, db: AsyncSession = Depends(get_db)):
    db_your_pakage = await db.get(YourPakageModel, your_pakage_id)
    return db_your_pakage

@router.put("/{your_pakage_id}", response_model=YourPakage)
async def update_your_pakage(
    your_pakage_id: int,
    your_pakage_data: YourPakageUpdate,
    db: AsyncSession = Depends(get_db),
):
    db_your_pakage = await db.get(YourPakageModel, your_pakage_id)
    # db_your_pakage.name = your_pakage_data.name
    # db_your_pakage.value = your_pakage_data.value

    for key, value in your_pakage_data.dict().items():
        setattr(db_your_pakage, key, value)

    await db.commit()
    await db.refresh(db_your_pakage)
    return db_your_pakage

@router.delete("/{your_pakage_id}", response_model=YourPakage)
async def delete_your_pakage(your_pakage_id: int, db: AsyncSession = Depends(get_db)):
    db_your_pakage = await db.get(YourPakageModel, your_pakage_id)
    await db.delete(db_your_pakage)
    await db.commit()
    return db_your_pakage