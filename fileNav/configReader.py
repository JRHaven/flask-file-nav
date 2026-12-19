# Object to read a configuration file

import pathlib
from .ReadException import ReadException

class ConfigReader:
    __filename = pathlib.Path()
    __line = ""
    __reader = None

    def __init__(self, filename: str):
        self.__filename = pathlib.Path(filename)
        if(not self.__filename.exists()):
            raise ReadException("File not found!", 10)
        
    def __enter__(self):
        self.__reader = open(str(self.__filename.resolve()), "r")
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        if self.__reader is not None:
            self.__reader.close()
        return False
    
    def line(self) -> str:
        return self.__line
    
    def seek(self) -> bool:
        line = self.__reader.readline()

        while(line != "" and (line.strip() == "" or line[0] == '#')):
            line = self.__reader.readline()
        
        self.__line = line.strip()
        
        return line != ""
    
