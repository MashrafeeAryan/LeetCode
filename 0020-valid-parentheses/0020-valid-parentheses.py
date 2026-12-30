class Solution:
    def isValid(self, s: str) -> bool:
        """
        U: we need to return true or false for every input

        P:
        1. loop through s and add opening bracket to stack.
        2. have a dict with closing brackets as keys and open bracksest as values
        3. for bracket in s:
            #check opening bracket
            if it is we append to stack
            if not:
                we pop the last or most recent openingbracket from stack and match to the closing bracket usng dict 
                continue if true or returnf alse
        """

        recent_brackets = []
        brackets_dict = {")":"(", "}": "{", "]": "["}

        for ch in s:
            if ch in "({[":
                recent_brackets.append(ch)
            else:
                if not recent_brackets:
                    return False
                opening_bracket = recent_brackets.pop()
                if opening_bracket != brackets_dict[ch]:
                    return False
        if recent_brackets:
            return False
        else:
            return True