import os
import re
from lxml import html
import random


with open("thompson.htm", "r", encoding="utf-8") as f:
    contents =  f.read();
    tree = html.fromstring(contents);

body = tree.find("body");

DICTIONARY = {
    'A': [],
    'B': [],
    'C': [],
    'D': [],
    'E': [],
    'F': [],
    'G': [],
    'H': [],
    #'I': [],
    'J': [],
    'K': [],
    'L': [],
    'M': [],
    'N': [],
    #'O': [],
    'P': [],
    'Q': [],
    'R': [],
    'S': [],
    'T': [],
    'U': [],
    'V': [],
    'W': [],
    'Z': []
}

def handleNodeContents(span):
    if span is not None:
        text = span.text_content().strip();
        clean = re.sub(r"\n", " ", text) ;
        if len(clean) > 0:
            if "--" in clean[:10]:
                return True;
            if clean[:20].count(".") < 2:
                return True;
            if clean[0] in DICTIONARY.keys():
                DICTIONARY[clean[0]].append( clean);
        return True;
    else:
        return False;
    
for child in body.find("div"):
    if handleNodeContents(child):
        pass
    else:
        handleNodeContents(child.find("span"));
    

        
                #

#print(DICTIONARY);



for key in DICTIONARY.keys():
    size = len(DICTIONARY[key]);
    print(key, size);
    print(DICTIONARY[key][random.randint(0, size-1)])
    print('\n');



              
