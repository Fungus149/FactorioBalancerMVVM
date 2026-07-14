from Models.Objects import *
from collections import deque

from Database.Repository import Repository

class Algorithms:
    def __init__(self, repo: Repository) -> None:
        self.repo: Repository = repo
    
    def BuildTree(self,itemID: int) -> ProcessNode:
        node: ProcessNode = self.CreateNode(itemID)
        if not node.isRaw:
            path = self.FindDefaultRecipe(itemID)
            print(f'{path = }')
            print(f'{path.recipeID = }')
        else:
            print(f'{not node.isRaw = }')

        return node
    
    def CreateNode(self,itemID: int) -> ProcessNode:
        itemParams: tuple[str,bool,bool] = self.repo.GetItemParams(itemID)
        recipesIDs: list[int] = self.repo.GetRecipesOfItem(itemID) 
        recipesNames: list[str] = [self.repo.GetRecipesParams(id)[0] for id in recipesIDs]
        print(f'{itemParams = }')
        node: ProcessNode = ProcessNode(
            itemID,
            itemParams[0],
            itemParams[1],
            itemParams[2],
            recipesIDs,
            recipesNames
        ) 
        return node
    
    def FindDefaultRecipe(self,itemID: int) -> SearchNode:
        root: SearchNode = SearchNode(None, itemID)
        nodes: deque[SearchNode] = deque()
        nodes.extend([SearchNode(id, id) for id in self.repo.GetRecipesOfItem(itemID)])
        
        isReaddy: bool = False
        while not isReaddy:
            isReaddy = True
            node: SearchNode = nodes.popleft()
            for item in self.repo.GetIngredientsOfRecipe(node.recipeID):
                if not self.repo.GetItemParams(item)[1]:
                    node.children.extend([SearchNode(recipeID) for recipeID in self.repo.GetRecipesOfItem(item)])
                    isReaddy = False

        root.children =
        return root
        
        
        # nodes: list[SearchNode] = [SearchNode(id) for id in self.repo.GetRecipesOfItem(itemID)]
        # currentBranches: list[list[int]] = [self.repo.GetRecipesOfItem(itemID)]
        # futureBranch: list[int]
        
        # i: int = 0
        # while i<100:
        #     for branch, node in zip(currentBranches, nodes):
        #         isReaddy: bool = True
        #         futureBranch = []
        #         for recipe in branch:
        #             node.AppendBranch(SearchNode(recipe))
        #             for item in self.repo.GetIngredientsOfRecipe(recipe):
        #                 if not self.repo.GetItemParams(item)[1]:
        #                     futureBranch.extend(self.repo.GetRecipesOfItem(item))
        #                     isReaddy = False
        #         branch = futureBranch
        #         if isReaddy:
        #             return node
        #     i+=1
        # return SearchNode(0)




        # queue: deque[SearchNode] = deque()
        # visited: set[int] = set()
        # queue.append(
        #     SearchNode(itemID, None, None)
        # )

        # while queue:
        #     current: SearchNode = queue.popleft()
        #     if current.itemID in visited:
        #         continue

        #     visited.add(current.itemID)
        #     recipes: list[int] = self.repo.GetRecipesOfItem(current.itemID)
        #     if not recipes:
        #         continue

        #     for recipe in recipes:
        #         print(f'{recipe = }')
        #         ingredients: list[int] = self.repo.GetIngredientsOfRecipe(recipe)

        #         if not ingredients:
        #             return recipe

        #         for ingredient in ingredients:
        #             queue.append(
        #                 SearchNode(
        #                     ingredient,
        #                     recipe,
        #                     current
        #                 )
        #             )

        # return None

    def CheckChildren(self, parents: list[Node]):
        for parent in parents:
            for child in parent.children:
                child.children
    # def GetRecipeCost(self, recipeID):
    #     ingredients = self.repo.GetIngredientsOfRecipe(recipeID)

    #     return cost
    

    
    
