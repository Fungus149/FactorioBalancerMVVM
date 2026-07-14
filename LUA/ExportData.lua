/c
local recipesFile="recipes.csv"; local resourcesFile="resources.csv";

helpers.write_file(
    recipesFile,
    "recipe,category,energy,ingredientsTypes,ingredients,ingredientsQuantities,productsTypes,products,productsAverageAmounts,productsProbabilities,productsExpectedAmounts\n",
    false
)
for name,recipe in pairs(prototypes.recipe) do
    local ingredientTypes={}
    local ingredientNames={}
    local ingredientAmounts={}
    for _,ing in pairs(recipe.ingredients or {}) do
        table.insert(ingredientTypes,ing.type or "item")
        local name = (ing.name or ""):gsub("-", " ")
        table.insert(ingredientNames, name)
        table.insert(ingredientAmounts,tostring(ing.amount or 1))
    end
    local productTypes={}
    local productNames={}
    local productAmounts={}
    local productProbabilities={}
    local productExpectedAmounts={}

    for _,prod in pairs(recipe.products or {}) do
        local probability = prod.probability or 1
        local amount
        if prod.amount then
            amount = prod.amount
        elseif prod.amount_min and prod.amount_max then
            amount = (prod.amount_min + prod.amount_max) / 2
        else
            amount = 1
        end
        table.insert(productTypes, prod.type or "item")
        local name = (prod.name or ""):gsub("-", " ")
        table.insert(productNames, name)
        table.insert(productAmounts, tostring(amount))
        table.insert(productProbabilities, tostring(probability))
        table.insert(productExpectedAmounts, tostring(amount * probability))
    end

    helpers.write_file(
        recipesFile,
        string.format(
            "\"%s\",\"%s\",%s,\"%s\",\"%s\",\"%s\",\"%s\",\"%s\",\"%s\",\"%s\",\"%s\"\n",
            (name or ""),
            recipe.category or "",
            recipe.energy or recipe.energy_required or "",
            table.concat(ingredientTypes,";"),
            table.concat(ingredientNames,";"),
            table.concat(ingredientAmounts,";"),
            table.concat(productTypes,";"),
            table.concat(productNames,";"),
            table.concat(productAmounts,";"),
            table.concat(productProbabilities,";"),
            table.concat(productExpectedAmounts,";")
        ),
        true
    )
end

helpers.write_file(resourcesFile,"resourceEntity,resourceCategory,productType,productName,amount\n",false)
for _,entity in pairs(prototypes.entity) do
    if entity.type=="resource" and entity.mineable_properties then
        if entity.mineable_properties.products then
            for _,prod in pairs(entity.mineable_properties.products) do
                helpers.write_file(
                    resourcesFile,
                    string.format(
                        "\"%s\",\"%s\",\"%s\",\"%s\",%s\n",
                        (entity.name or ""):gsub("-"," "),
                        entity.resource_category or "",
                        prod.type or "item",
                        (prod.name or ""):gsub("-"," "),
                        tostring(prod.amount or prod.amount_max or 1)
                    ),
                    true
                )
            end
        elseif entity.mineable_properties.result then
            helpers.write_file(
                resourcesFile,
                string.format(
                    "\"%s\",\"%s\",\"item\",\"%s\",1\n",
                    (entity.name or ""):gsub("-"," "),
                    entity.resource_category or "",
                    (entity.mineable_properties.result or ""):gsub("-"," ")
                ),
                true
            )
        end
    end
end
game.print("Exported recipes.csv and resources.csv")