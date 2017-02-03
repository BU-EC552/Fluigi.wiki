# Usage

## Command Line Usage

To run the program, use:
```
java [-Xmx????m] -jar fluigi filename [-i parameterFile] [-o output directory]
              [-f output format] [-c|h|d]
```
The flags are as follows:

```
 -c,--cello          This enables Cello Mode of operation
 -d,--debug          This enables all the debug printing
 -f,--format <arg>   Specify output format (j - json, e - eps, s - svg)
                     (eg. esj, je, sj, etc.
 -h,--help           Show help information.
 -i,--init <arg>     Give the initialization (*.ini) file, 3D
                     initalization (*_3d.ini) file.
 -o,--out <arg>      Specify the output directory, Defaults to the output
                     folder
 -p,--pass <arg>     Give the password
 -u,--user <arg>     Give the username
 ```

The Java flag [-Xmx????m] will ensure that ???? Megabytes of RAM is allocated for the Java virtual machine. This might be necessary in scenarios where the computer might by default allocate a smaller chunk of memory.

## Error Codes

| ERROR CODE                  | Value |
|-----------------------------|-------|
| BAD_ARGS                    | 1000  |
| NO_ARGS                     | 990   |
| MISSING_ARG_VALUES          | 1100  |
| BAD_INPUT                   | 1200  |
| FILE_NOT_FOUND              | 1300  |
| PAR_NOT_INITIALIZED         | 1400  |
| PAR_FAILURE                 | 1500  |
| DEVICE_NOT_FOUND            | 1600  |
| MINT_PARSE_ERROR            | 1700  |
| LIBRARY_MANAGER_PARSE_ERROR | 1800  |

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

