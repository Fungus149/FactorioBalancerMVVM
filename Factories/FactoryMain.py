import pandas as pd

from Models.Data import ModData
from Models.Objects import Item
from Models.Objects import Recipe

class Factory:

    def CreateItem(self,itemName,df) -> Item:
        recipesNames:list[str] = []
        isFluid:bool | None = None

        for products,productsTypes in zip(df["products"],df["productsTypes"]):
            for product,productType in zip(products.split(';'),productsTypes.split(';')):
                if (product == itemName):
                    recipesNames.append(product)
                    if (isFluid == None):
                        isFluid = (productType == "fluid")
        
        recipes = []
        for recipe in recipesNames:
            recipes.append(self.CreateRecipe(recipe,df))

        if (isFluid == None):
            print(f'there is no item called: {itemName}, in the data frame!')
            return Item(itemName,False,[])
        
        return Item(itemName,bool(isFluid),recipes)


    def CreateRecipe(self,recipeName,df) -> Recipe:
        recipeData = df[df["recipe"]==recipeName].values.tolist()
        category:str = recipeData[0][1]
        duration:int = recipeData[0][2]
        ingredients:list[str] = 
        products:list[str] =

        return Recipe(recipeName,category,duration)
    
    
    def CreateDataframe(self,modName) -> ModData:

        df: pd.DataFrame = pd.read_csv("./Models/"+ modName + ".csv")
        df = df[df["products"].notna()]
        return ModData(df,modName)
    
