from dataclasses import dataclass

@dataclass
class Item:
    name: str
    isFluid: bool
    Recipies: list[Recipe]

    def __str__(self):
        return self.name

@dataclass
class Recipe:
    name: str
    category: str
    duration: int
    ingredients: dict[Item,int]
    products: dict[Item,int]
    
    def __str__(self):
        return self.name

