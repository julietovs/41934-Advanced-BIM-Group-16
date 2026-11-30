## Individual reflection – [Amalie Midbøe Pallesen]

**Group 16 · Indoor Climate**

### My learning experience

**Starting level in the course framework:** 
I started at a **Modeller level** in the course framework. I had little to no experience in OpenBIM. I knew from before how to build and edit models in software as Revit, and I knew how do identify different components and work inside templates or with instructions from others.

**Level at the end of the course:** 
I would now at the end of the course, say that I am a **BIM manager**. I now know what to look after in the process around the models and not just the models themselves. I can define what information is needed, setting standards and classification, and check quality with using coding as a tool in Blender/Bonsai. I learned that in IFC the rooms are IfcSpace entities, and their data is stored in property sets that are linked to them through relationships. To read or write a value, a script has to follow that chain: space, relationship, property set, single value. Working with this made it clear that the structure matters as much as the data itself.

A specific example is our import and export scripts for design temperature, occupancy and supply airflow. The import matches each row of a CSV file to an IfcSpace by its name and writes the values to a property set called Custom_RoomClimateData. This showed me how fragile the matching is: if a room number differs by one character, the room is not found. We therefore made the script report every unmatched room and every missing or invalid value, and skip those values instead of guessing them. When we wrote the export script, we saw that the same kind of value can be stored under many different property names, so we gave it lists of names to search, with the custom property set as a fallback. I also learned that the model open in Bonsai and the file on disk are not the same thing. Imported data only appeared in the export after the new IFC file was opened in Bonsai.

I would still like to learn how to use the standard property sets from buildingSMART for spaces, and to read areas from quantity sets, instead of a custom property set. Our custom set only works with our own scripts, while standard property names can be read by any OpenBIM tool without extra code. I would also like to learn more about writing IDS files, so that the requirements for the room data are defined first and checked automatically, instead of being found by running our script. Together, these would make the data easier to share between disciplines and less dependent on one person's tool.

### Developing the tutorial

For the A3 tutorial, we divided the work between the GitHub markdown and the Bonsai/Blender script that searches the IfcSpace entities and their property sets. The tutorial addressed a learning need we had ourselves: how to find room data un an IFC mode, and how to read it and write it back. My main focus was the code. Writing it taught me how important accuracy is: the script only finds a value if it matches the names of the property sets and properties that actually exist in the model. I also had to learn my way around Blender and Bonsai, to see how the room data is stored and to know what the script should look for in our use case, so that I could prepare the data for it.

At first, my groupmate and I misunderstood what the tutorial should focus on. We concentrated on the purpose of the tool and the output it produces, and spent too little time on how the tool itself works. One of our peers commented that we should explain the code and the tool in more depth. This made us reconsider how much we had assumed the audience already knew. In response, we revised the markdown together and added step-by-step descriptions of the script, as well as comments in the code itself. For a next time, I would start by explaining the basis of the tool and how to use it, before moving on to the output.

### Did the course help you identify or refine a question you might investigate in a thesis? ### 
Yes. Since ventilation design is my field, I became interested in how ventilation data from a Revit model can be passed on to other disciplines through OpenBIM, without being lost or misread along the way. Working with room data in our own scripts showed me how much depends on how the data is stored: the same value, such as supply airflow, can sit under different property names, in custom property sets, or be missing entirely. A question I could investigate is: _How can ventilation design data from a Revit model be exported to IFC in a structured and checkable way, so that other disciplines, such as architects, energy analysts and building physics specialists, can use it directly?_ Then it would also be important to include a proper markdown with explanations for the other users. The question could be tested by exporting a Revit model with ventilation systems to IFC, checking which airflow, room and system data actually arrives, and using IDS to define what the receiving disciplines need. What remains unclear to me is how much of Revit's ventilation data survives the IFC export, how it should be mapped to standard property sets instead of custom ones, and how to define the information requirements so that they are useful to several disciplines at once.

### Would you have preferred fewer use-case choices? Was the number of tools appropriate? ###
No, I would not have preferred fewer choices. There were many good examples to take inspiration from, and the range made it easy to find a use case that matched our own field of indoor climate. At the same time, there were many options for other fields, so the choice did not feel limited to one type of student. Seeing examples from other disciplines also helped me understand how the same IFC concepts can be used for very different purposes.

The number of tools was appropriate. I would keep the ventilation rate example (2513) and the MEP type example (2518), because they show how room and system data is read from IFC and how inconsistently it can be classified, which matters for my field. I would keep Bonsai/Blender with Python and IfcOpenShell, since scripting gave us the most control over the room data, and IDS, since it made the requirements for the data clear and checkable. If I had to leave something out, it would be one of the structural capacity calculators, for example the beam load capacity example (2529), because the structural examples overlap quite a bit in what they teach. I would instead add a short introduction to exporting from Revit to IFC, because many of us work in Revit and the quality of the exported data affects everything that follows.


### My future use of OpenBIM

If I were to write about analyzing ventilation design data from a Revit model to other disciplines, I could consider using OpenBIM for my thesis. However, I'm not sure if that will be my focus area, as I am leaning more towards an analytical thesis project with technical specifications for HVAC systems. 

However, I know that OpenBIM will come in handy for the next ten years as a HVAC engineer, because I will work with architects, construction engineers, energy analysts etc who use different software. One task where it could help is checking a design before it is handed over. A script or IDS file could confirm that every room has its design supply airflow and/or other data, so that potential missing data is found early and not during coordination.

### Wrap-up – A1 to A5

In **A1**, I saw an given IFC model as something i could rely on for information. Checking our claim showed me that a model can be wrong or incomplete, and that the cause can be the design, the modelling or the tool. I also saw how much data the model holds beyond what you can see in the 3D view. 

In **A2**, I moved from checking a fact to defining a use case. We were checking whether the design supply airflow in offices and meeting rooms in Buidling #2601 meets a criterion. Drawing the BPMN diagram made me think about which information the check depends on, where it sits in IFC, and who needs the result. 

In **A3**, I learned how room data is actually stored. IFCSpace entities with property sets linked by relationships. Writing the Bonsai Script taught me that it only finds a value if it matches the property names in the model. The TA's comment that we should explain the code in more depth showed me that we had focused on what the tool produces and not how it works.

In **A4**, these parts came together in a tool that extracts the indoor climate data as airflow, temperature and occupancy. Writing the IDS showed me that the requirements for the data can be defined first and check automatically, which is better than dicovering problems when the script runs. 

In **A5**, looking back, I see that the biggest change was from thinking about the output, to taking a step back and think about the data and the people that are going to use it. 

One lessong for my next project would be that before I build anything, I will define what data I need, where it should be stored, how to check that it is there, and then explain clearly before showing the results. 


