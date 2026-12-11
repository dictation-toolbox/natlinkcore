"""_first_grammar_userdirectory.py

This grammar is put in a fresh Natlink UserDirectory by the config program
(cli -n option).

It prints a message when starting Natlink after the configuration.
When more python (grammar) files are put in the UserDirectory, you can
delete this file. Possibly it is convenient to keep using it for the
command "Open UserDirectory"... 

"""
#pylint:disable=W0401, W0614, C0115, C0116, W0613, W0603, E1101, W0201
import os
import natlink
from natlinkcore.natlinkutils import *
from natlinkcore.natlinkstatus import NatlinkStatus
status = NatlinkStatus()
thisDir, thisFile = os.path.split(__file__)

class ThisGrammar(GrammarBase):

    def initialize(self):
        """have global status instance and local localstatus instance...
        """
        self.gramSpec = """
            <statusInfo> exported = (show | print) natlinkstatus;
            <gotoDirectory> exported = open UserDirectory;
        """

        self.load(self.gramSpec)
        self.activateAll()
        self.printMessage()
         
    def gotResults_statusInfo(self,words,fullResults):
        print(f'\nSaw <statusInfo> = {repr(words)}')
        print('\n=== The StatusString ===\n')
        globalStatusString = status.getNatlinkStatusString()
        print(globalStatusString)
        print('\n')
        
            
    def gotResults_gotoDirectory(self,words,fullResults):  
        """open the UserDirectory
        """
        userDir = status.getUserDirectory()
        if userDir:
            print(f'goto UserDirectory:\n\t{userDir}')
            os.startfile(userDir)
        else:
            print(f'{thisFile}: UserDirectory not found in natlinkstatus')
        
    
    def printMessage(self):
        """print to the Messages window, conditionally
        
        if only grammar file in directory or if more grammar files exist
        """
        userDir = status.getUserDirectory()
        # extra check:
        if userDir != thisDir:
            print(f'"{thisFile}"Inconsisten UserDirectory: from natlinkstatus: "{userDir}", but this grammar file is in "{thisDir}"')
        
        # see if I am the only file in userDir:
        content = os.listdir(userDir)
        if content:
            py_files = [f for f in content if f.endswith('.py')]
        else:
            py_files = []
        if len(py_files) <= 1:
            print(f'This is the grammar "{thisFile}"')
            print(f'It is in the "UserDirectory": "{userDir}"')
            print('Go to this directory with the speech command: "open UserDirectory"')
            print('You can also try the command: "show natlinkstatus" or "print natlinkstatus"')
        else:
            print(f'"{thisFile}": "open UserDirectory" with this command.')


thisGrammar = ThisGrammar()
thisGrammar.initialize()

def unload():
    global thisGrammar
    if thisGrammar:
        thisGrammar.unload()
    thisGrammar = None

