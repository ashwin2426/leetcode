from collections import defaultdict, deque


class Solution:
    def findAllRecipes(
        self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]
    ) -> list[str]:
        graph: dict[str, list[str]] = defaultdict(list)
        in_degree: dict[str, int] = {}

        for recipe, reqs in zip(recipes, ingredients):
            in_degree[recipe] = len(reqs)
            for item in reqs:
                # Once `item` becomes available, we can decrement `recipe`'s remaining needs
                graph[item].append(recipe)

        queue: deque[str] = deque(supplies)
        recipe_set = set(recipes)
        created_recipes: list[str] = []

        while queue:
            current = queue.popleft()
            if current in recipe_set:
                created_recipes.append(current)

            for dependent_recipe in graph[current]:
                in_degree[dependent_recipe] -= 1
                if in_degree[dependent_recipe] == 0:
                    queue.append(dependent_recipe)

        return created_recipes