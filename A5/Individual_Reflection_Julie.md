## Individual reflection – Julie Søfting Tovslid

**Group 16 · Indoor Climate · Analyst**

### My learning experience

**Starting level in the course framework:** [Insert the level from the course figure and briefly explain your choice.]

**Level at the end of the course:** [Insert the level from the course figure and give one example of what you can now do.]

At the start of the course, I was familiar with indoor climate criteria from an engineering perspective. I had less experience using Python to find and check the information behind those criteria in an IFC model. During the course, I learned how to link a row in a CSV file to the correct `IfcSpace`, store the values as room properties and verify that they were saved in the model.

A1 showed me why this matters. We could read the thermal comfort claim in the report, but the IFC did not contain the temperature information we needed to verify it. I would like to learn more about linking architectural and ventilation data across separate IFC models. Room area may come from the architectural model, while design airflow may be available in a ventilation model or a separate schedule.

### Developing the tutorial

Developing the tutorial made me pay closer attention to details I could easily skip when running the scripts myself. A user needs to know that the room number in the CSV must match `IfcSpace.Name`, which IFC file to save and how to check that the values landed on the intended room. [Add one sentence about what the peer feedback made you reconsider or explain differently.]

The course also helped me formulate a possible thesis question. *How can room-level IFC data support repeatable indoor climate checks when the required inputs come from different disciplines?*

I appreciated being able to choose a use case related to indoor climate. I would have benefited from more guidance on how to assess the available model data early on. For our project, Bonsai, IfcOpenShell and GitHub each served a clear purpose. I would keep those tools and make additional tools optional where the use case does not require them.

### My future use of OpenBIM

I would consider using OpenBIM in my thesis if the topic involves ventilation or building performance. For example, I could extract room areas and design occupancies from an IFC model to prepare inputs for a simulation or check how a design change affects the required airflow.

Over the next ten years, I can see myself using OpenBIM to review information exchanged between architects and building services engineers. A repeatable check could help me identify missing inputs or rooms that need closer review after a design update.

### Wrap-up – A1 to A5

A1 showed me what can happen when the information behind a design claim is missing from the model. In A2, we turned that problem into a narrower ventilation use case. A3 taught me how to explain the preparation and verification of room data, and A4 put those inputs to work in an automated check. Looking back in A5, the most important lesson for me is to make every input traceable to the correct room and source before drawing a conclusion from the result.
