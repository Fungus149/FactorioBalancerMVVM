import sqlite3

class Repository:
    def __init__(self) -> None:
        self.connection: sqlite3.Connection

    def LoadDatabase(self, dbPath: str) -> None:
        self.connection = sqlite3.connect(dbPath, check_same_thread=False)

    def GetItemByName(self, name: str) -> int:
        cur = self.connection.cursor()
        itemID: int = cur.execute(
                """
                SELECT id
                FROM Items
                WHERE name = ?
                """, 
                (name,)
            ).fetchone()[0]
        return itemID

    def GetRecipeByName(self, name: str) -> int:
            cur = self.connection.cursor()
            recipeID: int = cur.execute(
                    """
                    SELECT id
                    FROM Recipes
                    WHERE name = ?
                    """, 
                    (name,)
                ).fetchone()[0]
            return recipeID
    
    def GetRecipeByID(self, id: int) -> str:
        cur = self.connection.cursor()
        recipeName: str = cur.execute(
                """
                SELECT name
                FROM Recipes
                WHERE id = ?
                """, 
                (id,)
            ).fetchone()[0]
        return recipeName
    
    def GetItemByID(self, id: int) -> str:
        cur = self.connection.cursor()
        itemName: str = cur.execute(
                """
                SELECT name
                FROM Items
                WHERE id = ?
                """, 
                (id,)
            ).fetchone()[0]
        return itemName

    def GetRecipesOfItem(self, itemID: int) -> list[int]:
        cur = self.connection.cursor()
        recipesIDs: list[tuple[int]] = cur.execute(
                """
                SELECT recipe_id
                FROM RecipeProducts
                WHERE item_id = ?
                """, 
                (itemID,)
            ).fetchall()
        return [id[0] for id in recipesIDs]

    def GetIngredientsOfRecipe(self, recipeID: int) -> list[int]:
        cur = self.connection.cursor()
        ingredientsIDs: list[tuple[int]] = cur.execute(
                """
                SELECT item_id
                FROM RecipeIngredients
                WHERE recipe_id = ?
                """, 
                (recipeID,)
            ).fetchall()
        return [id[0] for id in ingredientsIDs]

    def GetProductsOfRecipe(self, recipeID: int) -> list[int]:
        cur = self.connection.cursor()
        productsIDs: list[tuple[int]] = cur.execute(
                """
                SELECT item_id
                FROM RecipeProducts
                WHERE recipe_id = ?
                """, 
                (recipeID,)
            ).fetchall()
        return [id[0] for id in productsIDs]

    def GetAllItemNames(self) -> list[str]:
        cur = self.connection.cursor()
        itemsNames: list[tuple[str]] = cur.execute(
                """
                SELECT name
                FROM Items
                """
            ).fetchall()
        return [name[0] for name in itemsNames]
    
    def GetItemParams(self, itemID: int) -> tuple[str,bool,bool]:
        cur = self.connection.cursor()
        itemParams: tuple[str,bool,bool] = cur.execute(
                """
                SELECT name, isFluid, isRaw
                FROM Items
                WHERE id = ?
                """,
                (itemID,)
            ).fetchone()
        return itemParams
    
    def GetRecipeParams(self, recipeID: int) -> tuple[str,str,float]:
        cur = self.connection.cursor()
        recipeParams: tuple[str,str,float] = cur.execute(
                """
                SELECT name, category, energy
                FROM Recipes
                WHERE id = ?
                """,
                (recipeID,)
            ).fetchone()
        return recipeParams

    def GetProductParams(self, recipeID: int, itemID: int) -> tuple[float,float]:
        cur = self.connection.cursor()
        productParams: tuple[float,float] = cur.execute(
                """
                SELECT average_amount, probabilities
                FROM RecipeProducts
                WHERE recipe_id = ? AND item_id = ?
                """,
                (recipeID, itemID,)
            ).fetchone()
        return productParams

    def GetIngredientQuantity(self, recipeID: int, itemID: int) -> float:
        cur = self.connection.cursor()
        quantity: float = cur.execute(
                """
                SELECT amount
                FROM RecipeIngredients
                WHERE recipe_id = ? AND item_id = ?
                """,
                (recipeID, itemID,)
            ).fetchone()[0]
        return quantity

    # def GetIngredientsParams(self, recipeID: int) -> tuple[str,str,float]:
    #     cur = self.connection.cursor()
    #     recipeParams: tuple[str,str,float] = cur.execute(
    #             """
    #             SELECT name, category, energy
    #             FROM Recipes
    #             WHERE id = ?
    #             """,
    #             (recipeID,)
    #         ).fetchone()
    #     return recipeParams

    