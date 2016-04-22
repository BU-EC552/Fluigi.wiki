# Summary

As of v0.2.2 the `org.cidarlab.fluigi.fluigi.Fluigi ` has static methods that can be used to pass it the same parameters as used in the command line to execute the Fluigi funcitonality. Currently there are 2 methods that can be used to generate either from a Mint Device or a Verilog Description.

```
public void processMintDevice(String designfilepath, String parameterfilepath, String outputoption) throws IOException{}

public void processVerilogDevice(String designfilepath, String paramterfilepath, String outputoption) throws IOException {}

```
