import pathlib

class ServerConfig:
    def __init__(self,
                 port: int = -1,
                 root: pathlib.Path = pathlib.Path(),
                 noinclude: list = None,
                 featured: list = None,
                 fileDesc: dict = None,
                 dirDesc: dict = None,
                 hideDotfiles: bool = True,
                 useSymlinks: bool = True):

        self.__port = port
        self.__root = root
        self.__noinclude = noinclude if noinclude is not None else []
        self.__featured = featured if featured is not None else []
        self.__fileDesc = fileDesc if fileDesc is not None else {}
        self.__dirDesc = dirDesc if dirDesc is not None else {}
        self.__hideDotfiles = hideDotfiles
        self.__useSymlinks = useSymlinks

    # Getters
    def getPort(self) -> int:
        return self.__port

    def getRoot(self) -> pathlib.Path:
        return self.__root

    def getNoInclude(self) -> list:
        return self.__noinclude

    def getFeatured(self) -> list:
        return self.__featured

    def getFileDesc(self) -> dict:
        return self.__fileDesc

    def getDirDesc(self) -> dict:
        return self.__dirDesc

    def getHideDotfiles(self) -> bool:
        return self.__hideDotfiles

    def getUseSymlinks(self) -> bool:
        return self.__useSymlinks

    def __str__(self) -> str:
        return (
            f"ServerConfig("
            f"port={self.__port}, "
            f"root={self.__root}, "
            f"noinclude={self.__noinclude}, "
            f"featured={self.__featured}, "
            f"fileDesc={self.__fileDesc}, "
            f"dirDesc={self.__dirDesc}, "
            f"hideDotfiles={self.__hideDotfiles}, "
            f"useSymlinks={self.__useSymlinks})"
        )

class RawConfigRead:
    def __init__(self,
                 srvConfig: dict = None,
                 noinclude: list = None,
                 featured: list = None,
                 fileDesc: dict = None,
                 dirDesc: dict = None):

        self.__srvConfig = srvConfig if srvConfig is not None else {}
        self.__noinclude = noinclude if noinclude is not None else []
        self.__featured = featured if featured is not None else []
        self.__fileDesc = fileDesc if fileDesc is not None else {}
        self.__dirDesc = dirDesc if dirDesc is not None else {}

    # Getters
    def getSrvConfig(self) -> dict:
        return self.__srvConfig

    def getNoInclude(self) -> list:
        return self.__noinclude

    def getFeatured(self) -> list:
        return self.__featured

    def getFileDesc(self) -> dict:
        return self.__fileDesc

    def getDirDesc(self) -> dict:
        return self.__dirDesc

    def __str__(self) -> str:
        return (
            f"ServerConfig("
            f"srvConfig={self.__srvConfig}, "
            f"noinclude={self.__noinclude}, "
            f"featured={self.__featured}, "
            f"fileDesc={self.__fileDesc}, "
            f"dirDesc={self.__dirDesc})"
        )