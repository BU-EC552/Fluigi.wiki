# Usage

## Command Line Usage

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
-u / --user : Username
-p / --pass : Password
-c / --cello : To use with Cello
```
The Java flag [-Xmx????m] will ensure that ???? Megabytes of RAM is allocated for the Java virtual machine. This might be necessary in scenarios where the computer might by default allocate a smaller chunk of memory.

## MINT Workflow

For a detailed reference on MINT, please check the [Wiki](https://github.com/CIDARLAB/mint/wiki/).

## Cello Workflow

![](/CIDARLAB/Fluigi/wiki/img/Usage/step1.png)

![](/CIDARLAB/Fluigi/wiki/img/Usage/step2.png)

![](/CIDARLAB/Fluigi/wiki/img/Usage/step3.png)

![](/CIDARLAB/Fluigi/wiki/img/Usage/step4.png)