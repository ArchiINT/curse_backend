from typing import TypeVar, Generic
from abc import ABC, abstractmethod

TEntity = TypeVar('TEntity')
TId = TypeVar('TId')
TUpdateDTO = TypeVar('TUpdateDTO')
TCreateDTO = TypeVar('TCreateDTO')


class AbstractRepository(Generic[TEntity, TId, TUpdateDTO, TCreateDTO], ABC):
    
    @abstractmethod
    def create(self, dto: TCreateDTO) -> TEntity:
        raise NotImplementedError
        
    @abstractmethod
    def get(self, entity_id: TId) -> TEntity:
        raise NotImplementedError
        
    @abstractmethod
    def list(self, *, limit: int = 100, offset: int = 0) -> list[TEntity]:
        raise NotImplementedError
        
    @abstractmethod
    def update(self, entity_id: TId, dto: TUpdateDTO) -> TEntity:
        raise NotImplementedError

    @abstractmethod
    def delete(self, entity_id: TId):
        raise NotImplementedError
