from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator


class Entrada(BaseModel):

    model_config = ConfigDict(extra="forbid")

    id_paquete: str = Field(min_length=1)
    peso_kg: float = Field(gt=0, le=30, allow_inf_nan=False)
    distancia_km: float = Field(ge=0, le=200, allow_inf_nan=False)

    @field_validator("id_paquete", mode="before")
    @classmethod
    def limpiar_id(cls, valor):
        """Quita los espacios del principio y del final."""
        return valor.strip() if isinstance(valor, str) else valor


class Salida(BaseModel):
    
    model_config = ConfigDict(extra="forbid")

    id_paquete: str = Field(min_length=1)
    categoria: Literal["normal", "urgente"]
    confianza: float = Field(ge=0, le=1, allow_inf_nan=False)
