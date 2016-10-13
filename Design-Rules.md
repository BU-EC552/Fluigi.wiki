# Motivation and Limitations

These new design rules are designed to make the Place and Route system agnostic to manufacturing processes. The primary limitations will be that these design rules will be specifically designed with Microfluidics in mind. 

----

| Design Rule                  | Description                                                                                                                                 | Default Value | TODO                                                                        |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|---------------|-----------------------------------------------------------------------------|
| INTER_CHANNEL_SPACING_FACTOR | This is the spacing between the different channels. In CNC milling, this has to be atleast 2 times the channel width for effective sealing. | 2             | Need to flush out the implementation for this to be manufacturing agnostic. |
|                              |                                                                                                                                             |               |                                                                             |



------


| Design Rule                  | Usage                           | TODO                                                                        |
|------------------------------|---------------------------------|-----------------------------------------------------------------------------|
| INTER_CHANNEL_SPACING_FACTOR | Channel::ElementOverrideMethods | Need to flush out the implementation for this to be manufacturing agnostic. |
|                              |                                 |                                                                             |

----