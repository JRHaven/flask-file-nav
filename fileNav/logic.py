import pathlib

def initConfig() -> bool:
    THIS_DIR = pathlib.Path(__file__).parent
    skelFile = THIS_DIR.parent / "data/.navrc-skel"
    configFile = THIS_DIR.parent / "data/navrc"

    if(skelFile.exists()):
        with open(skelFile.resolve(), "r") as skel:
            with open(configFile.resolve(), "w") as write:
                write.write(skel.read())
        
        return True
    else:
        OUT = '''
        == PREAMBLE ==
        The skeleton file was deleted! You should retrieve one from raw.githubusercontent.com/JRHaven/flask-file-nav/refs/heads/main/data/navrc

        This is still a usable config file. Use the guide at GitHub (like the skeleton) if you need help configuring.
        '''

        with open(configFile.resolve(), "w") as write:
            write.write(OUT)
        return False