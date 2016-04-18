# Create a Device from a Mint File

```

//Setup the design tree 
        Path absolutefilepath = Paths.get(inputPathName).toAbsolutePath();
        File inputfile = absolutefilepath.toFile();

        //Extract the name of the device
        String dName = LibraryManager.extractNetlistDeviceName(inputfile);

        //Setup the logger
        Logger log = new Logger(dName);

        //Setup the uflibrary devices
        libraryManager = new LibraryManager(log);

        //Setup the Design Tree for the PAR Sequences
        designTree = new DesignTree(absolutefilepath, dName, log);
        designTree.generateDesignTree();
        designTree.fixDrawOffsets();

```

# Place and Route the Device

```

        org.cidarlab.fluigi.log.Logger log = new org.cidarlab.fluigi.log.Logger("PAR_" + device.getName());
        boolean routable = false;

        try {
            //Execute the Place and Route Algorithm
            routable = PlaceAndRoute.par(device, log, it);
        } catch (Exception ex) {
            java.util.logging.Logger.getLogger(Fluigi.class.getName()).log(Level.SEVERE, null, ex);
        }

```


