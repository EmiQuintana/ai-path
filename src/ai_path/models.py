from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)
    tags: list[str] = Field(default_factory=list)
    discount: float | None = Field(default=None, ge=0, le=1)


class ProductOut(Product):
    id: int