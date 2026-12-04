"""_sample_natlinkstatus.py

Try the natlinkstatus.py output, and change load_on_begin_utterance property 

"""
#pylint:disable=W0401, W0614, C0115, C0116, W0613, W0603, E1101, W0201
import natlink
from natlinkcore.natlinkutils import *
from natlinkcore.natlinkstatus import NatlinkStatus
status = NatlinkStatus()

# prefer sendkeys method from dtactions:
try:
    from dtactions.sendkeys import sendkeys as playString
except ImportError:
    print('Cannot import sendkeys from dtactions')
    playString = natlink.playString



class ThisGrammar(GrammarBase):

    def initialize(self):
        """have global status instance and local localstatus instance...
        """
        self.gramSpec = """
            <mainRule> exported = sample natlinkstatus;
            <gotoDirectory> exported = open UserDirectory;
        """

        self.load(self.gramSpec)
        self.activateAll()
         
        
        

    def gotResults_mainRule(self,words,fullResults):
        print(f'\nSaw <mainRule> = {repr(words)}')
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
            print('to be implemented...')


thisGrammar = ThisGrammar()
thisGrammar.initialize()

def unload():
    global thisGrammar
    if thisGrammar:
        thisGrammar.unload()
    thisGrammar = None

