# Design Methodology

## Step 1 - Layout flow layer
![Step 1](/CIDARLAB/Fluigi/wiki/img/Staged-Device-Generation/step1.PNG)

## Step 2 - Place valves on control layer
![Step 2](/CIDARLAB/Fluigi/wiki/img/Staged-Device-Generation/step2.PNG)

## Step 3 - Place control ports
![Step 3](/CIDARLAB/Fluigi/wiki/img/Staged-Device-Generation/step3.PNG)

## Step 4 - Route control layer
![Step 4](/CIDARLAB/Fluigi/wiki/img/Staged-Device-Generation/step4.PNG)

# Control Generation

## List of Actions:
- Load Cells
- Grow Cells
- Apply Signal
- Flush Output

## For each Action:
1. Find start and stop vertices in flow layer graph
2. Find shortest path between start and stop vertices
3. Open all valves on path
4. Close all valves not on path



##  Reference

[ Fluigi: Microfluidic device synthesis for synthetic biology, 2014. ](http://cidarlab.org/wp-content/uploads/2014/12/sb2_poster.pdf)

```
@Misc{Fluigi_huang_SBB_2014,
Title = {Fluigi: Microfluidic Device Synthesis for Synthetic Biology},
Author = {Huang, Haiyao and Densmore, Douglas},
HowPublished = {poster presented at Synthetic Biology: Boston},
Year = {2014},
Journal = {Synthetic Biology: Boston},
URL = {http://cidarlab.org/wp-content/uploads/2014/12/sb2_poster.pdf}
}
```