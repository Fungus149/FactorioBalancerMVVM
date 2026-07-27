from Models.Objects import *
from collections import deque

from Database.Repository import Repository

class Algorithms:
    def __init__(self, repo: Repository) -> None:
        self.repo: Repository = repo
        self.rawRecipeDataCashe: dict[int,int | None] = {}
        self.itemRawCashe: dict[int, bool] = {}
        self.ingredientsCache: dict[int, tuple] = {}
        self.recipesCache: dict[int, tuple] = {}
        
    def GrowProcessNode(self,parent: ProcessNode, traversed: set | None = None) -> None:
        if traversed is None:
            traversed = set()
        if parent.itemID in self.rawRecipeDataCashe:
            recipeID: int | None = self.rawRecipeDataCashe[parent.itemID]
            if recipeID is not None and recipeID not in traversed:
                parent.defaultRecipeName = self.repo.GetRecipeByID(recipeID)
                traversed.add(recipeID)
                # print(f'{[self.repo.GetRecipeByID(id) for id in traversed]}')
                for ingredientID in self.ingredientsCache[recipeID]:
                    child: ProcessNode = self.CreateNode(ingredientID)
                    self.GrowProcessNode(child, traversed)
                    parent.children.append(child)

    def CreateNode(self,itemID: int) -> ProcessNode:
        itemParams: tuple[str,bool,bool] = self.repo.GetItemParams(itemID)
        recipesIDs: list[int] = self.repo.GetRecipesOfItem(itemID) 
        recipesNames: list[str] = [self.repo.GetRecipeParams(id)[0] for id in recipesIDs]
        node: ProcessNode = ProcessNode(
            itemID,
            itemParams[0],
            itemParams[1],
            itemParams[2],
            recipesIDs,
            recipesNames
        ) 
        return node
    
    def FindDefaultRecipe(self,itemID: int, forcedRecipe: int | None = None) -> dict[int,int | None]:
        #  V9
        branches: deque[SearchNode] = deque()        
        if forcedRecipe == None:
            branches.extend([SearchNode(id, itemID) for id in self.repo.GetRecipesOfItem(itemID)])
        elif forcedRecipe == 0:
            self.rawRecipeDataCashe[itemID] = None
            return self.rawRecipeDataCashe
        else:
            branches.append(SearchNode(forcedRecipe,itemID))
            self.rawRecipeDataCashe[itemID] = forcedRecipe


        while True:
            recipeNode: SearchNode = branches.popleft()

            if self.CheckIfAlreaddyRaw(recipeNode):
                continue
            
            ingredientsOfRecipe: tuple[int, ...] = self.CheckIngredientsCache(recipeNode.recipeID)
            for ingredientID in ingredientsOfRecipe:
                isRawItem = self.CheckItemRawCashe(ingredientID)
                if  (
                    not isRawItem 
                    and ingredientID not in self.rawRecipeDataCashe 
                    and ingredientID not in recipeNode.itemsViewed
                ):
                    recipeNode.ingredients.append(ingredientID)
                    recipesOfItem: tuple[int, ...] = self.CheckRecipesCache(ingredientID)
                    for recipeID in recipesOfItem:
                        branches.append(SearchNode(recipeID, ingredientID, recipeNode, recipeNode.itemsViewed))

            while not recipeNode.ingredients:
                self.rawRecipeDataCashe[recipeNode.productID] = recipeNode.recipeID
                if recipeNode.parent == None or len(recipeNode.itemsViewed) > 10:
                    return self.rawRecipeDataCashe
                
                recipeNode.parent.ingredients = [
                    ingredient
                    for ingredient in recipeNode.parent.ingredients
                    if ingredient != recipeNode.productID
                    and ingredient not in self.rawRecipeDataCashe
                ]
                recipeNode = recipeNode.parent

    def UpdateRawRecipeDataCashe(self, productID: int) -> None:
        if id not in self.rawRecipeDataCashe:
            self.rawRecipeDataCashe.update(self.FindDefaultRecipe(productID))

    def CheckRawRecipeDataCashe(self, productID: int) -> int | None:
        if id not in self.rawRecipeDataCashe:
            self.rawRecipeDataCashe.update(self.FindDefaultRecipe(productID))
        return self.rawRecipeDataCashe[productID]

    def CheckItemRawCashe(self, id:int) -> bool:
        if id not in self.itemRawCashe:
            self.itemRawCashe[id] = self.repo.GetItemParams(id)[2]
        return self.itemRawCashe[id]
            
    def CheckIngredientsCache(self, id:int) ->  tuple[int, ...]:
        if id not in self.ingredientsCache:
            self.ingredientsCache[id] = tuple(self.repo.GetIngredientsOfRecipe(id))
        return self.ingredientsCache[id]
    
    def CheckRecipesCache(self, id:int) ->  tuple[int, ...]:
        if id not in self.recipesCache:
            self.recipesCache[id] = tuple(self.repo.GetRecipesOfItem(id))
        return self.recipesCache[id]
    
    def CheckIfAlreaddyRaw(self, recipeNode: SearchNode) -> bool:
        if recipeNode.parent != None:
            if recipeNode.productID not in recipeNode.parent.ingredients:
                return True
            if recipeNode.parent.parent != None:
                if recipeNode.parent.productID not in recipeNode.parent.parent.ingredients:
                    return True
        return False

    def GetRawRecipe(self, productID: int) -> int | None:
        if productID not in self.rawRecipeDataCashe:
            return None
        return self.rawRecipeDataCashe[productID]

    def FindRecipeByName(self, recipeName: str) -> int:
        if recipeName == "raw":
            forcedRecipeID = 0
        else:
            forcedRecipeID = self.repo.GetRecipeByName(recipeName)
        return forcedRecipeID

    def DebugFindDefaultRecipe(self,itemID: int, forcedRecipe: int | None = None) -> dict[int,int]: # Debuging version
        #  V9
        raw: dict[int,int] = {}
        print(f'Searching for {self.repo.GetItemByID(itemID)}')
        branches: deque[SearchNode] = deque()
        if forcedRecipe == None:
            branches.extend([SearchNode(id, itemID) for id in self.repo.GetRecipesOfItem(itemID)])
        elif forcedRecipe == 0:
            pass
        else:
            branches.append(SearchNode(forcedRecipe,itemID))

        while True:
            print(len(branches))
            recipeNode: SearchNode = branches.popleft()
            print(f'itemsViewed = {[self.repo.GetItemByID(id) for id in recipeNode.itemsViewed]}')

            if self.CheckIfAlreaddyRaw(recipeNode):
                print(f'{self.repo.GetRecipeByID(recipeNode.recipeID)} has alreaddy been set as Raw')
                continue

            for ingredientID in self.repo.GetIngredientsOfRecipe(recipeNode.recipeID):
                if (
                    not self.repo.GetItemParams(ingredientID)[2] 
                    and ingredientID not in raw 
                    and ingredientID not in recipeNode.itemsViewed
                    ):
                    recipeNode.ingredients.append(ingredientID)
                    # print(f'Recipes of {self.repo.GetItemByID(ingredientID)}:')
                    for recipeID in self.repo.GetRecipesOfItem(ingredientID):
                        # print(f'-{self.repo.GetRecipeByID(recipeID)}')
                        branches.append(SearchNode(recipeID, ingredientID, recipeNode, recipeNode.itemsViewed))
            
            if recipeNode.parent != None:
                print(f'{self.repo.GetRecipeByID(recipeNode.parent.recipeID)} -> {self.repo.GetRecipeByID(recipeNode.recipeID)}')
            else:
                print(f'{self.repo.GetRecipeByID(recipeNode.recipeID)} ingredients: ')
            for id in recipeNode.ingredients:
                print(f'- {self.repo.GetItemByID(id)}')

            while not recipeNode.ingredients:
                raw[recipeNode.productID] = recipeNode.recipeID
                if recipeNode.parent == None or len(recipeNode.itemsViewed) > 10:
                    return raw
                
                print(f'set raw {self.repo.GetItemByID(recipeNode.productID)} for {self.repo.GetRecipeByID(recipeNode.parent.recipeID)}')
                
                recipeNode.parent.ingredients = [
                    ingredient
                    for ingredient in recipeNode.parent.ingredients
                    if ingredient != recipeNode.productID
                    and ingredient not in raw
                ]
                recipeNode = recipeNode.parent
            
            print(f'{[self.repo.GetItemByID(id) for id in raw]}')
            input()