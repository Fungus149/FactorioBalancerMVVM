import os
import sqlite3
import pandas as pd

class DatabaseBuilder:
    def Build(self, modPath: str, dbPath: str):
        if os.path.exists(dbPath):
            os.remove(dbPath)

        connection = sqlite3.connect(dbPath)
        cur:sqlite3.Cursor = connection.cursor()

        cur.execute(
            """
            CREATE TABLE Items(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                isFluid INTEGER NOT NULL,
                isRaw INTEGER NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE Recipes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                category TEXT,
                energy REAL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE RecipeIngredients(
                recipe_id INTEGER,
                item_id INTEGER,
                amount REAL,

                FOREIGN KEY(recipe_id) REFERENCES Recipes(id),
                FOREIGN KEY(item_id) REFERENCES Items(id)
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE RecipeProducts(
                recipe_id INTEGER,
                item_id INTEGER,
                average_amount REAL,
                probabilities REAL,

                FOREIGN KEY(recipe_id) REFERENCES Recipes(id),
                FOREIGN KEY(item_id) REFERENCES Items(id)
            )
            """
        )

        recipesData: pd.DataFrame = pd.read_csv(f'{modPath}/recipes.csv', keep_default_na=False)
        recipesData = recipesData[recipesData["products"].notna()]
        resourcesData: pd.DataFrame = pd.read_csv(f'{modPath}/resources.csv', keep_default_na=False)
        resourcesData = resourcesData[resourcesData["productName"].notna()]

        items: dict[str,tuple[bool,bool]] = {}
        for _, row in recipesData.iterrows():
            productNames: list[str] = row["products"].split(";")
            productTypes: list[str] = row["productsTypes"].split(";")
            ingredientNames: list[str] = row["ingredients"].split(";")
            ingredientTypes: list[str] = row["ingredientsTypes"].split(";")

            for name, type, ingredient in zip(productNames, productTypes, ingredientNames):
                if name == '':
                    continue
                if ingredient == '': 
                    items[name] = (type == "fluid", True)
                if name not in items.keys(): 
                    items[name] = (type == "fluid", ingredient == '')

            for name, type in zip(ingredientNames, ingredientTypes):
                if name == '':
                    continue
                if name not in items.keys(): 
                    items[name] = (type == "fluid", False)

        for _, row in resourcesData.iterrows():
            resourceName: str = row["productName"]
            resourceType: str = row["productType"]
            items[resourceName] = (resourceType == "fluid",True)

        for name, params in sorted(items.items()):
            cur.execute(
                """
                INSERT INTO Items(name,isFluid,isRaw)
                VALUES (?,?,?)
                """, 
                (name, int(params[0]),int(params[1]))
            )

        for _, row in recipesData.iterrows():
            cur.execute(
                """
                INSERT INTO Recipes(name,category,energy)
                VALUES (?,?,?)
                """, 
                (row["recipe"],row["category"],row["energy"])
            )

        for _, row in recipesData.iterrows():
            recipeID: int = cur.execute(
                """
                SELECT id
                FROM Recipes
                WHERE name = ?
                """, 
                (row["recipe"],)
            ).fetchone()[0]

            ingredients: list[str] = row["ingredients"].split(";")
            quantities: list[str] = row["ingredientsQuantities"].split(";")

            for ingredient, quantity in zip(ingredients, quantities):
                if ingredient != '':
                    itemID: int = cur.execute(
                        """
                        SELECT id
                        FROM Items
                        WHERE name = ?
                        """, 
                        (ingredient,)
                    ).fetchone()[0]

                    if quantity == '':
                        quantity = 0
                    else:
                        quantity = float(quantity)
                    cur.execute(
                        """
                        INSERT INTO RecipeIngredients
                        VALUES (?,?,?)
                        """, 
                        (recipeID, itemID, quantity)
                    )

        for _, row in recipesData.iterrows():
            recipeID: int = cur.execute(
                """
                SELECT id
                FROM Recipes
                WHERE name = ?
                """, 
                (row["recipe"],)
            ).fetchone()[0]

            products: list[str] = row["products"].split(";")
            averageAmounts: list[str] = row["productsAverageAmounts"].split(";")
            probabilities: list[str] = row["productsProbabilities"].split(";")

            for product, averageAmount, probability in zip(products, averageAmounts, probabilities):
                if product != '':    
                    itemID: int = cur.execute(
                        """
                        SELECT id
                        FROM Items
                        WHERE name = ?
                        """, 
                        (product,)
                    ).fetchone()[0]

                    if averageAmount == '':
                        averageAmount = 0
                    else:
                        averageAmount = float(averageAmount)

                    if probability == '':
                        probability = 0
                    else:
                        probability = float(probability)
                        
                    cur.execute(
                        """
                        INSERT INTO RecipeProducts
                        VALUES (?,?,?,?)
                        """, 
                        (recipeID, itemID, averageAmount, probability)
                    )

        connection.commit()
        connection.close()