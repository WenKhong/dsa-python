class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        storage = []
        operators = ["+", "-", "*", "/"]
        for token in tokens:
            if token in operators:
                x = storage.pop()
                y = storage.pop()
    
                if token == "+":
                    result = y + x
                elif token == "-":
                    result = y - x
                elif token == "*":
                    result = y*x
                else:
                    result = int(y/x)

                storage.append(result)

            else:
                storage.append(int(token))

        return storage[0] 
        