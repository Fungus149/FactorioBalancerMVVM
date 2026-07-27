from Models.Objects import *

from Database.Repository import Repository

class Algorithms:
    def __init__(self, repo: Repository) -> None:
        self.repo: Repository = repo

    def CheckProductsPerRecipe(self, recipeID: int, itemID: int) -> float:
        averageAmount: float 
        probability: float 
        averageAmount, probability = self.repo.GetProductParams(recipeID, itemID)
        return 1/(averageAmount*probability)
    
    def CalculateQuantity(self, ingredientNode: ProcessNode, desiredQuantity: float, recipeID: int) -> float:
        return desiredQuantity * self.repo.GetIngredientQuantity(recipeID, ingredientNode.itemID)
     
    def CalculateAssemblers(self, desiredQuantity: float, recipeParams: tuple[str, str, float]) -> int:
        print(f'{desiredQuantity} {recipeParams[0]}')
        assemblerAmount: float = desiredQuantity / 60 * recipeParams[2]
        ceil: int = round(assemblerAmount)
        if ceil < assemblerAmount:
            ceil += 1

        return ceil
    
    def CalculateBelts(self, quantity: float) -> int:
        beltsAmount: float = quantity / 15 / 60
        ceil:int = round(beltsAmount)
        if ceil < beltsAmount:
            ceil += 1

        return ceil

    def MakeRecipeText(self, recipeParams: tuple[str, str, float], quantity: float, assemblers: int, belts: int) -> str:
        return f"{quantity:.2f}/min\n{assemblers} {recipeParams[1]} machines\non {belts} belts"

    def GetRecipeParams(self, recipeID: int) -> tuple[str, str, float]:
        return self.repo.GetRecipeParams(recipeID)