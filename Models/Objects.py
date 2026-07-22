class ProcessNode:
    def __init__(
            self,
            itemID: int, 
            itemName: str,
            isFluid: bool,
            isRaw: bool, 
            recipesIDs: list[int], 
            recipesNames: list[str], 
            defaultRecipeName: str = "raw",
            children: list[ProcessNode] | None = None,
        ) -> None:

        self.itemID: int = itemID
        self.itemName: str = itemName
        self.isFluid: bool = isFluid
        self.isRaw: bool = isRaw

        self.recipesIDs: list[int] = recipesIDs
        self.recipesNames: list[str] = recipesNames

        self.defaultRecipeName: str = defaultRecipeName

        self.x: int
        self.y: int
        
        if children is None:
            children = []
        self.children: list[ProcessNode] = children

        self.amountPerMinute: float

class SearchNode:
    def __init__(self, recipeID: int, productID: int, parent: SearchNode | None = None, itemsViewed: set[int] | None = None) -> None:
        self.recipeID: int = recipeID
        self.productID: int = productID
        self.parent: SearchNode | None = parent
        self.ingredients: list[int] = []
        if itemsViewed is None:
            itemsViewed = set()
        itemsTEMP = itemsViewed.copy()
        itemsTEMP.add(productID)
        self.itemsViewed: set[int] = itemsTEMP

    def __str__(self) -> str:
        return str(self.recipeID)
    
    # def Build(self, repo: Repository, raw: dict[int,int], branches: deque[SearchNode]) -> tuple[SearchNode, list[int], int]:
    #         for ingredientID in repo.GetIngredientsOfRecipe(self.recipeID):
    #             if (
    #                 not repo.GetItemParams(ingredientID)[2] 
    #                 and ingredientID not in raw 
    #                 and ingredientID not in self.itemsViewed
    #                 ):
    #                 self.ingredients.append(ingredientID)
    #                 for recipeID in repo.GetRecipesOfItem(ingredientID):
    #                     branches.append(SearchNode(recipeID, ingredientID, self, self.itemsViewed))
    #         return tuple([self, raw, branches])

# @dataclass
# class Recipe:
#     name: str
#     category: str
#     duration: int
#     ingredients: dict[str,int]
#     products: dict[str,int]
    
#     def __str__(self):
#         return self.name
    

