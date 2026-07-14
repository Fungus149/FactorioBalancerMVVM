
class ProcessNode:
    def __init__(
            self,
            itemID: int, 
            itemName: str,
            isFluid: bool,
            isRaw: bool, 
            recipesIDs: list[int], 
            recipesNames: list[str], 
            children: list[ProcessNode] = []
        ) -> None:

        self.itemID: int = itemID
        self.itemName: str = itemName
        self.isFluid: bool = isFluid
        self.isRaw: bool = isRaw

        self.recipesIDs: list[int] = recipesIDs
        self.recipesNames: list[str] = recipesNames

        self.children: list[ProcessNode] = children

        self.amountPerMinute: float

    def AppendBranch(self, child: ProcessNode) -> None:
        self.children.append(child)

class SearchNode:
    def __init__(self,rootRecipe: int | None, recipeID: int, child: list[SearchNode] = []) -> None:
        self.rootRecipe: int | None= rootRecipe
        self.recipeID: int = recipeID
        self.children: list[SearchNode] = child

    def AppendBranch(self, child: SearchNode) -> None:
        self.children.append(child)


# @dataclass
# class Recipe:
#     name: str
#     category: str
#     duration: int
#     ingredients: dict[str,int]
#     products: dict[str,int]
    
#     def __str__(self):
#         return self.name
    

