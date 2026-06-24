/c
local filename = "all_recipes.csv"

helpers.write_file(filename,
  "recipe,category,energy,ingredientsTypes,ingredients,ingredientsQuantities,productsTypes,products,productsQuantities\n",
  false)

for name, recipe in pairs(prototypes.recipe) do
  local ingredientsTypes = {}
  local ingredients = {}
  local ingredientsQuantities = {}
  for _, ing in pairs(recipe.ingredients or {}) do
    table.insert(ingredientsTypes, ing.type or "item")
    table.insert(ingredients, ing.name)
    table.insert(ingredientsQuantities, tostring(ing.amount or 1))
  end

  local productsTypes = {}
  local productsNames = {}
  local productsQuantities = {}

  for _, prod in pairs(recipe.products or {}) do
      table.insert(productsTypes, prod.type or "item")
      table.insert(productsNames, prod.name)
      table.insert(productsQuantities, tostring(prod.amount or prod.amount_max or 1))
  end
  
  helpers.write_file(
    filename,
    string.format(
        "\"%s\",\"%s\",%s,\"%s\",\"%s\",%s,\"%s\",\"%s\",%s\n",
        name,
        recipe.category or "",
        recipe.energy or recipe.energy_required or "",
        table.concat(ingredientsTypes, ";"),
        table.concat(ingredients, ";"),
        table.concat(ingredientsQuantities, ";"),
        table.concat(productsTypes, ";"),
        table.concat(productsNames, ";"),
        table.concat(productsQuantities, ";")
    ),
    true
)
end

game.print("Exported recipes to script-output/" .. filename)