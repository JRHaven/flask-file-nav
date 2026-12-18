# Object to read a configuration file

import pathlib
from ReadException import ReadException

class ConfigReader:
    __filename = pathlib.Path()
    __line = ""
    __reader = None

    def __init__(self, filename: str):
        self.__filename = pathlib.Path(filename)
        if(not self.__filename.exists()):
            raise ReadException("File not found!", 10)
        
    def __enter__(self):
        self.__reader = open(self.__filename.resolve(), "r")
        return self.__reader
    
    def __exit__(self):
        self.__reader.close()
    
    def line(self) -> str:
        return self.__line
    
    def seek(self) -> bool:
        line = self.__reader.readline()

        while(line != None and (line == "" or line[0] == '#')):
            line = self.__reader.readline()
        
        self.__line = line
        
        return line != None
    
