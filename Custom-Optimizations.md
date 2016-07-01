# Identification of Special Nodes

## About

Based on the observation made in [Issue #43](https://github.com/CIDARLAB/Fluigi/issues/43). A custom optimization routine is performed on the entire design graph to identify nodes where the nodes have atleast channels with valves connected to them. All the nodes that have this kind of a configuration will be identified and will be given DEFAULT_SPACING Component Spacing in comparison to other nodes in the design. Hopefully this will give these nodes enough spacing during the design.

## Implementation

This will be incorporated into the Fluigi Parser. The on-exit device listener will conduct this routine.

# Adjusting outermost nodes

## About

Based on all the generated outputs, it seems obvious that the outermost components must be moved to the edges of the design area.

## Implementation

This will be incorporated into the Place and route after the place stage. Probably after compaction.