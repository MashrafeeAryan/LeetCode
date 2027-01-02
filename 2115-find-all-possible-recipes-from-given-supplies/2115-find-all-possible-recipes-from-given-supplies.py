class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        """


        """
        ingredients_dict = defaultdict(list)
        indigree = defaultdict(int)

        for idx in range(len(recipes)):
            for ingredient in ingredients[idx]:
                ingredients_dict[ingredient].append(recipes[idx])
                indigree[recipes[idx]]+=1
        
        queue = deque(supplies)
        result = []
        while queue:
            food  = queue.popleft()

            for recipe in ingredients_dict[food]:
                indigree[recipe]-=1
                if indigree[recipe] == 0:
                    result.append(recipe)
                    queue.append(recipe)
        return result