# Custom exception for config reads

class ReadException(Exception):
    def __init__(self, msg: str, code: int):
        self.msg = msg
        self.code = code
        super().__init__(self.msg)
    
    def __str__(self):
        return f"{self.msg} (code {self.code})"