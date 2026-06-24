import pandas as pd

from Models.Data import ModData
from Models.Objects import Item

from Factories.FactoryMain import Factory
mainFactory:Factory = Factory()

class Algorithms:
    data:ModData = ModData(pd.DataFrame()," ")

    def ReadModData(self,modName) -> None:
        self.data = mainFactory.CreateDataframe(modName)

    def GetProductsNames(self) -> list[str]:
        productsList:list[str] = self.data.df["products"].str.replace("-"," ").str.split(';').explode(ignore_index=True).astype(str).tolist()
        productsList = list(set(productsList))
        return sorted(productsList)

    def FindItemByName(self, name:str) -> Item:
        name = name.replace(", ",";").replace(" ","-")
        return mainFactory.CreateItem(name,self.data.df)

        