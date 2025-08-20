import os


current_directory= os.path.join(os.getcwd(),os.path.dirname(__file__))


a_file = current_directory+"\savedata.txt"

save=[0]


def clear_data(file_name, line_num, text):
        lines = open(file_name, 'r').readlines()
        lines[line_num] = text
        out = open(file_name, 'w')
        out.writelines(lines)
        out.close()
index=2
word="1100000000"
wordlist=list(word)
wordlist[index]="1"
newword="".join(wordlist)
print(newword)