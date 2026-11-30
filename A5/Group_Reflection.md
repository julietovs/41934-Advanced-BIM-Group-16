# A5 Reflect – Group 16

**Focus area:** Indoor Climate  
**Role:** Analyst  
**Case study:** Building #2601

Our [A2 use case](../A2/README.md) defined a room-by-room ventilation check for Building #2601. The [A3 tutorial](../A3/README.md) shows how to import room-level indoor climate data into IFC and verify that the values were saved. The [A4 tool](../A4/README.md) uses room data to compare the design supply airflow with the airflow criterion selected in A2.

## Group reflection on the course

### Our development during the course

At the beginning of the course, we would place ourselves closest to the **Modeller** level. We were familiar with working with building models and had limited experience extracting, editing and verifying IFC data.

By the end of the course, we would place ourselves at the **early BIM Manager level** in the figure. We developed OpenBIM Analyst skills by using Python and IfcOpenShell to work with room-level indoor climate data. We also defined which information the ventilation analysis needed, mapped how it moved from a CSV file into the IFC model using BPMN, and documented how another user could verify the import. This gave us practical experience managing the flow and quality of information within a defined OpenBIM workflow.

### What we still need to learn

We would like to become more confident in writing and debugging Python scripts for IFC models. In our tutorial, we matched each CSV record to an `IfcSpace` using the room number. A next step would be to test the workflow on other IFC models and learn how to handle room identifiers that are missing, duplicated, or inconsistent between files. We would also like to explore how IDS can help us check whether a model contains the properties needed for a particular analysis.

### How we might use OpenBIM in the future

We could use OpenBIM to review the information available in an IFC model before starting a ventilation or building performance analysis. For example, we could extract room-level data such as design occupancy and supply airflow, then identify which values need to be confirmed before using them as simulation inputs.

### Our process of developing the tutorial

Developing the tutorial helped us identify a question that could be relevant to a future thesis: *How reliably can room-level information from an IFC model be reused as input for building performance simulation?* Writing the tutorial made us think about what happens at each step, especially how the data is matched to the correct room and how the user can verify the import. A thesis could investigate which inputs can be transferred reliably across different IFC models and where manual checks are still needed.

At the beginning of the course, we found it difficult to choose a use case because we had limited experience with OpenBIM and were unsure what we could realistically implement. At the same time, we appreciated being able to work with ventilation and indoor climate. We started with a room-by-room airflow check and narrowed the scope when we realised that getting the required data into the IFC model was a substantial task in itself. Working through that decision helped us become more confident in defining a problem and breaking it down into steps we could implement.

We would keep Bonsai, IfcOpenShell, and GitHub as core tools because we used them throughout A3 and A4. For the Analyst track, we would make Speckle optional and spend more time practising with IfcOpenShell, especially debugging scripts and testing them on a second IFC model.


## Group reflection on the assignments

### Feedback on our A3 tutorial

Our peers found the CSV import that adds the room data to the model useful from A3, and also the summary from the export where one can see which rooms that are missing input data. As one peer put it during show and tell, the main point they wanted improved was the explanation of the code. They suggested that we explain the details of the scripts more in depth, instead of moving quickly to how we would use the output. In our presentation we focused on the result, a CSV overview of temperature, occupancy and supply airflow per room, and spent less time on how the scripts find and match that data in the IFC model. This made the tool harder to follow for people who had not seen the code before.

#### How the group responded

We agreed with the feedback, since the tool is only useful to others if they can understand and adjust it. In response, we wrote a walkthrough that goes through both scripts part by part, in the same way as the example 8c, which we found inspiration from. It explains how the import matches each CSV row to an IfcSpace, why invalid values are skipped and reported instead of guessed, and how the export searches the rooms' own property sets before falling back to Custom_RoomClimateData. We also rewrote the export script in the simple, step-by-step style of Example 8c and added short comments, so the code itself is easier to read. Next time, we would start the presentation with a short live walkthrough of one room, from its CSV row to its property set in the model, before showing the final output. That way the audience sees how the data is found before they see what it can be used for.

### Did the A4 tool address our use case?

Yes, within the scope we defined. Our use case was to check whether the design supply airflow for offices and meeting rooms in Building #2601 meets the selected airflow criterion. The A4 tool calculates the required airflow for each selected room from its floor area and design occupancy, compares it with the design supply airflow, and reports whether the room passes or fails. Rooms with missing or invalid inputs are flagged separately instead of being given a guessed value, so a missing value is never mistaken for a passing room.

We tested the calculation and reporting on a synthetic IFC model, where we could check each result by hand. The tool therefore shows that the check works, but its usefulness on the real building depends on how complete the room data in that model is.
[If you have since run the tool on the Building #2601 model, add one concrete result and mention any limitations in the available room data.]

### Advanced Building Design stage

We consider the tool most useful in **Stage C – Detailed Design**. By this stage, the floor area, design occupancy and proposed supply airflow can be compared for each room. Designers can use the results to investigate shortfalls or missing inputs while the ventilation design can still be revised. The tool is less useful in earlier stages, because the room data does not yet exist, and in later stages, because changes are then more costly.
