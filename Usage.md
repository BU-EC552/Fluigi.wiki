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

![](/CIDARLAB/Fluigi/wiki/img/Usage/Mint_Flow.png)

For a detailed reference on MINT, please check the [Wiki](https://github.com/CIDARLAB/mint/wiki/).

### MINT Library Folder

The directory `/uflibrary` is the default library where Fluigi looks for MINT Deigns (`*.uf`, `*.json` files).

## Cello Workflow

### Step 1 – Design Circuit on Cello
![](/CIDARLAB/Fluigi/wiki/img/Usage/step1.png)

### Step 2 – Iterate/Optimize Design
![](/CIDARLAB/Fluigi/wiki/img/Usage/step2.png)

### Step 3 – Run Fluigi in Cello Mode using the jobID
![](/CIDARLAB/Fluigi/wiki/img/Usage/step3.png)

