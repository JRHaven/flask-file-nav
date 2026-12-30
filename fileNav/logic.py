from flask import current_app
from .model import ServerConfig, RawConfigRead
from .configReader import ConfigReader
from .ReadException import ReadException
import pathlib, logging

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

def configs(filename: str) -> RawConfigRead:
    results = RawConfigRead()

    with ConfigReader(filename) as reader:
        mode = ""
        context = ""

        while(reader.seek()):
            line = reader.line()

            if(line.startswith("==")):
                context = ""
                readerSplit = line.split(' ')
                if(len(readerSplit) > 1):
                    mode = readerSplit[1].upper()
                else:
                    raise ReadException(f"New header found but couldn't find identifier {line}", 21)
            elif(mode == "SERVER-CONFIG"):
                if(':' in line):
                    lineSplit = line.split(':')
                    results.getSrvConfig()[lineSplit[0].lower()] = lineSplit[1]
            elif(mode == "NOINCLUDE"):
                results.getNoInclude().append(line)
            elif(mode == "IMPORTANT-PLACES"):
                results.getFeatured().append(line)
            elif(mode == "FILE-DESC"):
                if(line[0] == '-'):
                    context = line[1:].strip()
                elif(line[0] == ' ' and context == ""):
                    raise ReadException("Found file description but nothing to associated it with!", 22)
                elif(line[0] == ' '):
                    if(context in fileDesc):
                        results.getFileDesc()[context] += line.strip()
                    else:
                        results.getFileDesc()[context] = line.strip()
            elif(mode == "DIR-DESC"):
                if(line[0] == '-'):
                    context = line[1:].strip()
                elif(line[0] == ' ' and context == ""):
                    raise ReadException("Found directory description but nothing to associated it with!", 23)
                elif(line[0] == ' '):
                    if(context in dirDesc):
                        results.getDirDesc()[context] += line.strip()
                    else:
                        results.getDirDesc()[context] = line.strip()
    
    return results

def readConfig() -> ServerConfig:
    configFile = pathlib.Path(__file__).parent.parent / "data/navrc"

    # First, load all data in so that it can be checked later
    rawConfigs = configs(str(configFile.resolve()))

    # If more-config-path is set, find that
    moreRawConfigs = None
    if("more-config-path" in rawConfigs.getSrvConfig()
            and rawConfigs.getSrvConfig()["more-config-path"] != ""):
        moreConfigPath = pathlib.Path(rawConfigs.getSrvConfig()["more-config-path"])
        if(not moreConfigPath.is_absolute()):
            moreConfigPath = pathlib.Path.cwd() / moreConfigPath
        
        if(moreConfigPath.exists()):
            moreRawConfigs = configs(str(moreConfigPath.resolve()))
        else:
            logging.getLogger().warning("more-config-path was set but doesn't exist! Continuing with base configs.")
    

    # Check results for correct and necessary data
    #
    # Setup values. Then validate moreRawConfigs first if they exist.
    port = -1
    root = None
    hideDotfiles = True
    useSymlinks = True
    noinclude = []
    featured = []
    fileDesc = {}
    dirDesc = {}

    if(moreRawConfigs != None):
        configsDict = moreRawConfigs.getSrvConfigs()
        for item in moreRawConfigs.getSrvConfigs().keys():
            if(item == "port"):
                try:
                    configPort = int(configsDict[item])
                    if(configPort > 0 and configPort <= 0xFFFF):
                        port = configPort
                    else:
                        raise ReadException(f"Port must reference a valid port number (between 0 and {0xFFFF})", 24)
                except ValueError:
                    raise ReadException("Port must be an integer!", 25)
            if(item == "root"):
                configRoot = pathlib.Path(configsDict[item])
                if(not configRoot.is_absolute()):
                    configRoot = pathlib.Path.cwd() / configRoot
                
                if(configRoot.exists()):
                    root = configRoot
                else:
                    raise ReadException(f"Could not find path of root \"{configRoot}\"", 26)
            if(item == "hide-dotfiles"):
                hideDotfiles = configsDict[item] == "1"
            if(item == "show-symlinks"):
                useSymlinks = configsDict[item] == "1"
        
        # If root wasn't set in more configs, try to use the one from the main config
        if(root == None):
            if("root" in rawConfigs.getSrvConfigs()):
                configRoot = pathlib.Path(rawConfigs.getSrvConfigs()[item])
                if(not configRoot.is_absolute()):
                    configRoot = pathlib.Path.cwd() / configRoot
                
                if(configRoot.exists()):
                    root = configRoot
                else:
                    raise ReadException(f"Could not find path of root \"{configRoot}\"", 26)
            else:
                raise ReadException("Couldn't find root directory config in any config file", 20)
        
        noinclude = moreRawConfigs.getNoInclude()[:]
        featured = moreRawConfigs.getFeatured()[:]

        configsFileDesc = moreRawConfigs.getFileDesc()
        for file in moreRawConfigs.getFileDesc().keys():
            path = pathlib.Path(file)
            if(not path.is_absolute()):
                path = root / path
            
            if(path.is_file()):
                fileDesc[file] = moreRawConfigs[file]

        configsDirDesc = moreRawConfigs.getDirDesc()
        for dir in moreRawConfigs.getDirDesc().keys():
            path = pathlib.Path(dir)
            if(not path.is_absolute()):
                path = root / path
            
            if(path.is_dir()):
                dirDesc[dir] = moreRawConfigs[dir]
    
    # Validate and add any configs not in additional config file
    configsDict = rawConfigs.getSrvConfig()
    for item in rawConfigs.getSrvConfig().keys():
        if(item == "port" and port == -1):
            try:
                configPort = int(configsDict[item])
                if(configPort > 0 and configPort <= 0xFFFF):
                    port = configPort
                else:
                    raise ReadException(f"Port must reference a valid port number (between 0 and {0xFFFF})", 24)
            except ValueError:
                raise ReadException("Port must be an integer!", 25)
        if(item == "root" and root == None):
            configRoot = pathlib.Path(configsDict[item])
            if(not configRoot.is_absolute() and configRoot != pathlib.Path("~")):
                configRoot = pathlib.Path.cwd() / configRoot
            
            if(configRoot.resolve().exists()):
                root = configRoot
            else:
                raise ReadException(f"Could not find path of root \"{configRoot}\"", 26)
        if(item == "hide-dotfiles" and ((configsDict[item] == "1") != hideDotfiles)):
            hideDotfiles = configsDict[item] == "1"
        if(item == "show-symlinks" and ((configsDict[item] == "1") != useSymlinks)):
            useSymlinks = configsDict[item] == "1"
    
    # Ensure port and root were found
    if(port == -1 or root == ""):
        print(f"port: {port}, root {root}")
        raise ReadException("Could not find configs for port or root!", 20)
    
    # Make all paths absolute
    noinclude = []
    for noincludePath in rawConfigs.getNoInclude():
        if(len(noincludePath) > 0 and noincludePath[0] == '/'):
            noincludePath = noincludePath[1:]
        noinclude.append(root / pathlib.Path(noincludePath))
    
    featured = []
    for featuredPath in rawConfigs.getFeatured():
        featured.append(root / pathlib.Path(featuredPath))

    configsFileDesc = rawConfigs.getFileDesc()
    for file in rawConfigs.getFileDesc().keys():
        if(file in fileDesc):
            continue

        path = pathlib.Path(file)
        if(not path.is_absolute()):
            path = root / path
        
        if(path.is_file()):
            fileDesc[file] = rawConfigs[file]

    configsDirDesc = rawConfigs.getDirDesc()
    for dir in rawConfigs.getDirDesc().keys():
        if(dir in dirDesc):
            continue

        path = pathlib.Path(dir)
        if(not path.is_absolute()):
            path = root / path
        
        if(path.is_dir()):
            dirDesc[dir] = rawConfigs[dir]
    
    # Return final configs object
    return ServerConfig(port, root, noinclude, featured, fileDesc, dirDesc, hideDotfiles, useSymlinks)

def getPathsInPath(fullPath: pathlib.Path, featured: list) -> list:
    result = []
    for path in featured:
        if(featured.parent == fullPath):
            result.append(featured)
    
    return result

def includeFile(path: pathlib.Path):
    # Previous values and configs
    HIDE_DOTFILES = current_app.config["CONFIGS"].getHideDotfiles()
    USE_SYMLINKS = current_app.config["CONFIGS"].getUseSymlinks()
    noincludes = current_app.config["CONFIGS"].getNoInclude()
    NAME = path.name

    # Disallow checks
    symlinkPass = False
    dotPass = False
    noincludePass = False
    found = False

    # Check symlinks
    if(not USE_SYMLINKS):
        if(not path.is_symlink()):
            for parent in path.parents:
                if(parent.is_symlink()):
                    found = True
                    break
            
            symlinkPass = not found
            found = False
        else:
            symlinkPass = False
    else:
        symlinkPass = True

    # Check dotfiles
    if(HIDE_DOTFILES):
        if(not NAME[0] == '.'):
            for parent in path.parents:
                if(len(parent.name) > 0 and parent.name[0] == '.'):
                    found = True
                    break
            
            dotPass = not found
            found = False
        else:
            dotPass = False
    else:
        dotPass = True
    
    # Check for Noincludes. Handle wildcards first.
    if(path.is_file()):
        for noinclude in noincludes[:]:
            if('*' in noinclude.name):
                if(noinclude.name.split('.')[-1] == '*'):
                    replace = f"{'.'.join(noinclude.name.split('.')[:-1])}.{path.name.split('.')[-1]}"
                else:
                    replace = f"{'.'.join(path.name.split('.')[:-1])}.{noinclude.name.split('.')[-1]}"
                
                noincludes.append(noinclude.parent / pathlib.Path(replace))

    if(not path in noincludes):
        for noinclude in noincludes:
            if(path.is_dir(follow_symlinks=True) and noinclude.is_dir(follow_symlinks=True) and path.is_relative_to(noinclude)):
                found = True
                break
        
        noincludePass = not found
        found = False
    else:
        noincludePass = False

    return symlinkPass and dotPass and noincludePass