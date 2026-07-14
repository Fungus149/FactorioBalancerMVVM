class ProcessNode:
    vale: str
    branches: list[str]

    def __init__(self, value, branches = []):
        self.value = value
        self.branches = branches
    
    def Append(self, text:str):
        self.branches.append(text)
