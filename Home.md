Welcome to the Fluigi wiki!


# Fluigi

##Building
Open the project in Netbeans to compile and build fluigi. The default Java platform is set to 'JDK_1.8'. Its a known issue that in computers where the Java platform is named differently eg. 'JDK 1.8', Netbean will throw an error. To resolve the problem just use the Netbeans resolve issues wizard and add a new JDK platform with the name 'JDK_1.8'. 

##Usage
To run the program, use:
```
java [-Xmx????m] -jar fluigi filename [-i parameterFile] [-o outputformat] [-v|h]
```
The flags are as follows:

```
-i / --input : Input parameter file
-o / --output: output format
-v / --hdl : Verilog input
-h / --help : Prints out usage
```
The Java flag [-Xmx????m] will ensure that ???? Megabytes of RAM is allocated for the Java virtual machine. This might be necessary in scenarios where the computer might by default allocate a smaller chunk of memory.

