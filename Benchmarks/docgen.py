#This section contains the benchmarks and the generated outputs for the current stable version of Fluigi. 
#Example usage python docgen.py foldername
import os
import glob
import sys

def newline(outputfile):
    outputfile.write("\n")

#First argument is the folder to read
folder = sys.argv[1]
#Second argument is img file type svg/eps
imgfiletype = sys.argv[2]
#Third argument is the number of devices to print the design code in the documentation (This is used for the generic grid designs)
preview = int(sys.argv[3])

outputfile = open("../"+folder+"_Benchmarks.md","w+")
outputfile.write("This section contains the benchmarks and the generated outputs for the current stable version of Fluigi. \n")

os.chdir(folder)

outputfile.write("##Intialization Files: \n") 
for file in glob.glob("*.ini"):
    outputfile.write("[ **"+ file + "** ](/CIDARLAB/Fluigi/wiki/Benchmarks/"+folder+"/"+file+") \n")
    newline(outputfile)

for file in glob.glob("*.py"):
    outputfile.write("##Generation Script: \n [ **"+ file + "** ](/CIDARLAB/Fluigi/wiki/Benchmarks/"+folder+"/"+file+") \n")
    outputfile.write("``` \n")
    outputfile.write(open(file).read() + "\n")
    outputfile.write("``` \n")


for file in glob.glob("*.uf"):
    
    outputfile.write("##Design File: \n [ **"+ file + "** ](/CIDARLAB/Fluigi/wiki/Benchmarks/"+folder+"/"+file+") \n")
    if preview > 0:
        outputfile.write("``` \n")
        outputfile.write(open(file).read() + "\n")
        outputfile.write("``` \n")
        preview = preview - 1
    outputfile.write("##Output Design \n")
    outputfile.write("<img src=\"/CIDARLAB/Fluigi/wiki/Benchmarks/"+folder+"/"+file.replace(".uf", "_device."+imgfiletype+".png")+"\" width=\"500\">  \n")
    

outputfile.close()
