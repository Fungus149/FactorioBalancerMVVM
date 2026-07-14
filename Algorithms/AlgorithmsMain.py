import os

from Database.Repository import Repository
from Database.DatabaseBuilder import DatabaseBuilder

class Algorithms:
    def __init__(self, repo: Repository):
        self.repo: Repository = repo
        self.dbBuilder: DatabaseBuilder = DatabaseBuilder()
        self.productsNames: list[str] = []

    def LoadModData(self, modName: str, isForcedRefresh: bool) -> None:
        dbPath: str = f'Database/{modName}.db'
        csvDir: str = f'CSVData/{modName}'
        if not os.path.exists(csvDir):
            print(f'there is no file: {csvDir}')
            return
        if not os.path.exists(dbPath) or isForcedRefresh:
            self.dbBuilder.Build(csvDir,dbPath)
        self.repo.LoadDatabase(dbPath)
        
        self.productsNames = self.repo.GetAllItemNames()

    def GetItemByName(self, name) -> int:
        itemID = self.repo.GetItemByName(name)
        return itemID
    
    def GetFilteredNames(self, chars):
        return [product for product in self.productsNames if chars.lower() in product.lower()]
    




        